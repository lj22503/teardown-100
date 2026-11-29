# -*- coding: utf-8 -*-
"""从 content.json 自动生成 <dir>/README.md 卡片（免得报告出了、卡片漏了）。

用法：python _tools/make_card.py <dir> [<dir> ...]
"""
import csv, json, os, sys

sys.stdout.reconfigure(encoding="utf-8")
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def queue_row(no):
    with open(os.path.join(REPO, "_data", "queue.csv"), encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            if str(r.get("no", "")).strip() and int(r["no"]) == int(no):
                return r
    return None


def main(dirs):
    for d in dirs:
        d = d.strip("/\\")
        path = os.path.join(REPO, d)
        cj = os.path.join(path, "content.json")
        if not os.path.exists(cj):
            print("SKIP %s：没有 content.json" % d)
            continue
        c = json.load(open(cj, encoding="utf-8"))
        zh = c.get("zh") or {}
        no = int(d[:3])
        row = queue_row(no) or {}
        name = c.get("product") or row.get("name") or d
        tested = os.path.exists(os.path.join(path, "实测.md"))

        def g(k, default="—"):
            v = zh.get(k)
            return str(v).strip() if v and str(v).strip() else default

        six = [
            ("① 替掉哪一步", g("SIX_1")),
            ("② 脏活谁干", g("SIX_2")),
            ("③ 出来能不能用", g("SIX_3")),
            ("④ 错了怎么兜", g("SIX_4")),
            ("⑤ 错一次多贵", g("SIX_5")),
            ("⑥ 不用它的替代", g("SIX_6")),
        ]
        src = c.get("sources_zh") or []
        lines = [
            "---",
            "type: 产品拆解",
            "产品: %s" % name,
            "slug: %s" % (row.get("slug") or d[4:]),
            "队列号: \"%03d\"" % no,
            "分类: %s" % (row.get("category") or ""),
            "系列: AI产品Sense · 第 %d 篇" % no,
            "拆解日期: %s" % c.get("date", ""),
            "实测状态: %s" % ("已实测" if tested else "未实测（本篇结论不含一手体验，仅采公开材料与评论证据）"),
            "状态: 已完成",
            "tags:",
            "  - product-sense",
            "  - 应用层六维",
            "---",
            "",
            "# %03d · %s" % (no, name),
            "",
            "> 材料：公开页面 + 用户评论证据%s。" % ("+ 一手实测（`实测.md`）" if tested else "，**本篇未实测**"),
            "> 框架：[[04-概念-应用层六维]]。",
            "",
            "## 一句话结论",
            "",
            g("VERDICT_ONE_LINER"),
            "",
            g("VERDICT_BODY_2_3_LINES"),
            "",
            "## 应用层六维",
            "",
            "| # | 维度 | 结论 |",
            "|---|---|---|",
        ]
        for t, body in six:
            body = body.replace("|", "/").replace("\n", " ").strip()
            lines.append("| %s | %s | %s |" % (t[0], t[2:], body))
        lines += ["", "## 三个必答", ""]
        lines.append("- **值不值这个价**：%s" % g("FINAL_MOAT_OR_LACK_THEREOF"))
        lines.append("- **门槛在模型还是别处**：%s" % g("CURRENT_AI_USAGE_PARAGRAPH")[:200])
        lines.append("- **会不会留下**：%s" % g("RETENTION_2"))
        lines += ["", "## 来源", ""]
        for s in src[:20]:
            try:
                label, url = s[0], s[1]
            except Exception:
                label, url = str(s), ""
            lines.append("- [%s](%s)" % (label, url) if url else "- %s" % label)
        lines += ["", "---", "",
                  "Created by ranbing · 拆解100个AI+产品。", "— 产品拆解 · Principal PM 分析", ""]
        open(os.path.join(path, "README.md"), "w", encoding="utf-8").write("\n".join(lines))
        print("WROTE %s/README.md" % d)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法：python _tools/make_card.py <dir> [<dir> ...]")
        sys.exit(1)
    main(sys.argv[1:])
