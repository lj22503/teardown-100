# -*- coding: utf-8 -*-
"""每日拆解流水线 · Marvis 专用入口

Marvis 不需要理解流程，只需要按顺序跑这四条命令，看输出。

  python _tools/daily.py next                      # 今天该做哪篇（严格顺序锁）
  python _tools/daily.py collect 003 --site https://capacities.io --pricing https://capacities.io/pricing
  python _tools/daily.py build 003                 # 渲染中英报告 + 刷进度墙
  python _tools/daily.py commit 003                # git add/commit/push
  python _tools/daily.py skip 008 --reason "用户已弃用该产品"   # 登记主动跳过（不写报告）

每条命令最后一行固定输出 RESULT={...}，Marvis 只需照抄这一行。
任何一步失败，命令会以 exit code 1 结束并打印 ERROR=，Marvis 必须停下，不许继续下一步。
"""
import argparse, json, os, re, subprocess, sys, shutil

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(ROOT, "_tools")
PY = sys.executable


def run(cmd, cwd=None):
    p = subprocess.run(cmd, cwd=cwd or ROOT, capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    return p.returncode, (p.stdout or "") + (p.stderr or "")


def emit(obj):
    print("RESULT=" + json.dumps(obj, ensure_ascii=False))


def fail(msg):
    print("ERROR=" + msg)
    emit({"ok": False, "error": msg})
    sys.exit(1)


def queue_row(no):
    import csv
    with open(os.path.join(ROOT, "_data", "queue.csv"), encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            if str(r.get("no", "")).strip() and int(r["no"]) == int(no):
                return r
    return None


def dir_of(no, slug):
    return os.path.join(ROOT, "%03d-%s" % (int(no), slug))


# ---------- next ----------
def cmd_next(_):
    rc, out = run([PY, os.path.join(TOOLS, "next_task.py"), "--json"])
    if rc != 0:
        fail("选题器跑不通：" + out[-300:])
    try:
        data = json.loads(out.strip().splitlines()[-1])
    except Exception:
        fail("选题器输出不是 JSON：" + out[-300:])
    done = bool(__import__("glob").glob(os.path.join(ROOT, data.get("dir", "_"), "teardown-zh*.html"))) if data.get("dir") else True
    emit({"ok": True, "step": "next", "state": data.get("state"),
          "no": data.get("no"), "name": data.get("name"), "slug": data.get("slug"),
          "dir": data.get("dir"), "message": data.get("message"),
          "has_report": done})


# ---------- collect ----------
def cmd_collect(args):
    row = queue_row(args.no)
    if not row:
        fail("队列里没有第 %s 号" % args.no)
    d = dir_of(args.no, row["slug"])
    os.makedirs(d, exist_ok=True)
    tmp = os.path.join(ROOT, "_tools", "run", "auto-%s" % row["slug"])
    os.makedirs(tmp, exist_ok=True)

    lib = os.path.join(ROOT, "_tools")
    mapping = {
        "collect-product.mjs": ("/", "product"),
        "collect-ph-reviews.mjs": ("/reviews", "ph"),
        "collect-g2-reviews.mjs": ("/reviews", "g2"),
    }
    urls = ["https://www.producthunt.com/products/" + row["slug"]]
    if args.site:
        urls.append(args.site)
    if args.pricing:
        urls.append(args.pricing)

    # 每步产物名，已存在就跳过（断点续跑）
    done_file = {
        "collect-product.mjs": lambda: "_raw.md" if os.path.exists(os.path.join(d, "_raw.md")) else (row["slug"] + ".md"),
        "collect-ph-reviews.mjs": lambda: row["slug"] + "-评论.md",
        "collect-g2-reviews.mjs": lambda: row["slug"] + "-G2评论.md",
    }

    for src, (_, tag) in mapping.items():
        p = os.path.join(lib, src)
        if not os.path.exists(p):
            fail("缺采集器 %s，先补" % src)
        exist = os.path.join(d, done_file[src]())
        if os.path.exists(exist) and os.path.getsize(exist) > 200:
            print("SKIP %s（已有 %s）" % (src, os.path.basename(exist)))
            continue
        print("RUN  %s …" % src)
        s = open(p, encoding="utf-8").read()
        s = re.sub(r'taskSpace\([^)]*\)', 'taskSpace("marvis-daily")', s)
        s = re.sub(r'const SLUG = "[^"]*";', 'const SLUG = "%s";' % row["slug"], s)
        s = re.sub(r'const NAME = "[^"]*";', 'const NAME = "%s";' % row["name"].replace('"', ""), s)
        s = re.sub(r'const OUT = "[^"]*";', 'const OUT = "%s";' % d.replace("\\", "/"), s)
        if tag == "product":
            s = re.sub(r'const URLS = \[[\s\S]*?\];',
                       "const URLS = [\n" + "".join('  "%s",\n' % u for u in urls) + "];", s)
        dst = os.path.join(tmp, src)
        open(dst, "w", encoding="utf-8").write(s)
        uri = "file:///" + dst.replace("\\", "/").replace(" ", "%20")
        rc, out = run(["ego-browser", "nodejs", "-e", 'await import("%s")' % uri])
        if rc != 0 or "WROTE" not in out:
            fail("采集失败（%s）：%s" % (src, (out[:500] + " … " + out[-300:])))

    # 统一命名：<slug>.md 改成 _raw.md，选题器只认 _raw.md
    slug_md = os.path.join(d, row["slug"] + ".md")
    raw_md = os.path.join(d, "_raw.md")
    if os.path.exists(slug_md) and not os.path.exists(raw_md):
        os.replace(slug_md, raw_md)

    # 防呆：撞上 Cloudflare 验证页时不许当成正文
    raw = os.path.join(d, "_raw.md")
    if os.path.exists(raw):
        _t = open(raw, encoding="utf-8", errors="replace").read()
        _marks = ["正在进行安全验证", "Just a moment", "Checking your browser", "Verify you are human"]
        _hit = [k for k in _marks if k in _t]
        if _hit:
            if len(_t) < 3000:
                fail("采集撞上人机验证（%s），_raw 只有 %d 字节且全是挑战页。重跑或改用官网 URL" % (_hit[0], len(_t)))
            else:
                print("WARN 部分页面撞上人机验证（%s），_raw 已含其他真实页面，注意别引用被拦的那页" % _hit[0])

    got = sorted(os.listdir(d))
    if not any("评论" in x for x in got):
        fail("评论文件没生成，目录里只有：" + ", ".join(got))
    emit({"ok": True, "step": "collect", "dir": os.path.basename(d), "files": got})


# ---------- exp（检查并搬运实测） ----------
VAULT = r"D:\ObsidianVault\03-Resources\product sense\01-拆解"


def find_experience(no, slug, name):
    """在两个位置找实测：_实测表\\<no>-<slug>.md，或 01-拆解 下含产品名的真实体验.md"""
    cands = []
    p1 = os.path.join(VAULT, "%03d-%s.md" % (int(no), slug))
    if os.path.exists(p1):
        cands.append(p1)
    if os.path.isdir(VAULT):
        for f in os.listdir(VAULT):
            if f.endswith(".md") and (name.split()[0].lower() in f.lower()) and ("真实体验" in f or "实测" in f):
                cands.append(os.path.join(VAULT, f))
    best = None
    for p in cands:
        try:
            txt = open(p, encoding="utf-8").read()
        except Exception:
            continue
        # 判定是否真的填过：数"相邻两个空格子"的数量。模板有 12 处，填完的通常 0-2 处
        blanks = len(re.findall(r"\|\s*\|\s*\|", txt))
        filled = blanks <= 4
        size = len(txt)
        if size > 1500 and filled:
            if best is None or size > os.path.getsize(best):
                best = p
    return best


def cmd_exp(args):
    row = queue_row(args.no)
    if not row:
        fail("队列里没有第 %s 号" % args.no)
    d = dir_of(args.no, row["slug"])
    os.makedirs(d, exist_ok=True)
    src = find_experience(args.no, row["slug"], row["name"])
    if not src:
        emit({"ok": False, "step": "exp", "found": False,
              "message": "没找到 %s 的实测。请到 Obsidian 的 01-拆解\\%03d-%s.md 里填 20 分钟实测" % (row["name"], int(args.no), row["slug"])})
        sys.exit(2)
    dst = os.path.join(d, "实测.md")
    shutil.copyfile(src, dst)
    emit({"ok": True, "step": "exp", "found": True, "source": src, "copied_to": os.path.basename(dst), "bytes": os.path.getsize(dst)})


# ---------- build ----------
def cmd_skip(args):
    """把某一篇登记为主动跳过（写 _data/skipped.csv），选题器不再催它。"""
    import csv
    import time
    row = queue_row(args.no)
    if not row:
        fail("队列里没有第 %s 号" % args.no)
    no = int(args.no)
    d = dir_of(no, row["slug"])
    if os.path.exists(os.path.join(d, "teardown-zh.html")) and not args.force:
        fail("第 %d 篇 %s 已经出过报告，不该跳过；真要跳过请加 --force" % (no, row["name"]))
    path = os.path.join(ROOT, "_data", "skipped.csv")
    rows = []
    if os.path.exists(path):
        with open(path, encoding="utf-8-sig") as f:
            rows = [r for r in csv.DictReader(f) if str(r.get("no", "")).strip()]
    rows = [r for r in rows if int(r["no"]) != no]
    reason = args.reason or os.environ.get("MARVIS_SKIP_REASON") or "用户决定跳过"
    rows.append({"no": no, "slug": row["slug"], "name": row["name"],
                 "reason": reason, "date": time.strftime("%Y-%m-%d")})
    rows.sort(key=lambda r: int(r["no"]))
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["no", "slug", "name", "reason", "date"])
        w.writeheader()
        w.writerows(rows)
    emit({"ok": True, "step": "skip", "no": no, "name": row["name"],
          "reason": reason, "skipped_total": len(rows)})


def cmd_build(args):
    row = queue_row(args.no)
    if not row:
        fail("队列里没有第 %s 号" % args.no)
    d = dir_of(args.no, row["slug"])
    if not os.path.exists(os.path.join(d, "content.json")):
        fail("缺 content.json。写卡与文案要按 PIPELINE.md 第 5 步完成后再 build")
    rc, out = run([PY, os.path.join(TOOLS, "build_teardown.py"), os.path.basename(d)])
    if rc != 0 or "残留占位符=0" not in out:
        fail("渲染失败：%s" % out[-400:])
    rc2, out2 = run([PY, os.path.join(TOOLS, "build_wall.py")])
    if rc2 != 0:
        fail("进度墙刷新失败：%s" % out2[-300:])
    emit({"ok": True, "step": "build", "dir": os.path.basename(d),
          "html": [x for x in os.listdir(d) if x.endswith(".html")]})


# ---------- commit ----------
def cmd_commit(args):
    row = queue_row(args.no)
    name = row["name"] if row else args.no
    # 先剥掉公众号 AIGC 声明，避免污染仓库卡片
    run([PY, os.path.join(TOOLS, "sanitize.py")])
    rc, out = run(["git", "add", "-A"])
    if rc != 0:
        fail("git add 失败：" + out[-300:])
    msg = "第 %s 篇 %s：报告与素材" % (args.no, name)
    rc, out = run(["git", "-c", "core.quotepath=false", "commit", "-m", msg])
    if rc != 0 and "nothing to commit" not in out:
        fail("git commit 失败：" + out[-300:])
    rc, out = run(["git", "push"])
    if rc != 0:
        fail("git push 失败（检查网络或凭证）：" + out[-300:])
    rc, head = run(["git", "rev-parse", "--short", "HEAD"])
    # 同步 GitHub 主页的连载进度（独立仓库）
    # 顺带刷新知识库视图与 IMA 待发清单（失败不影响主流程）
    try:
        subprocess.run([PY, os.path.join(TOOLS, "refresh_kb.py")], cwd=ROOT,
                       capture_output=True, text=True, timeout=120)
    except Exception:
        pass
    prof = subprocess.run([PY, os.path.join(TOOLS, "build_profile.py")],
                          cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace")
    prof_out = (prof.stdout or "") + (prof.stderr or "")
    emit({"ok": True, "step": "commit", "commit": head.strip(),
          "profile": prof_out.strip().splitlines()[-1] if prof_out.strip() else "",
          "profile_ok": prof.returncode == 0})


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("next").set_defaults(fn=cmd_next)
    c = sub.add_parser("collect"); c.add_argument("no"); c.add_argument("--site"); c.add_argument("--pricing"); c.set_defaults(fn=cmd_collect)
    e = sub.add_parser("exp"); e.add_argument("no"); e.set_defaults(fn=cmd_exp)
    k = sub.add_parser("skip"); k.add_argument("no"); k.add_argument("--reason"); k.add_argument("--force", action="store_true"); k.set_defaults(fn=cmd_skip)
    b = sub.add_parser("build"); b.add_argument("no"); b.set_defaults(fn=cmd_build)
    m = sub.add_parser("commit"); m.add_argument("no"); m.set_defaults(fn=cmd_commit)
    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
