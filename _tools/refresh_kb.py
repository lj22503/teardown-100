# -*- coding: utf-8 -*-
"""知识库视图刷新（daily commit 后自动跑）：归并资源类型、重建两个可用视图、刷新 IMA 待发清单。"""
import csv, glob, os, sys
sys.stdout.reconfigure(encoding="utf-8")
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TYPE_MAP = {
    "模板": "模板", "模板/资源": "模板", "模板/示例": "模板", "模板/案例": "模板",
    "组件": "组件", "SDK/组件": "组件", "Agent/组件": "组件", "界面": "组件",
    "接口": "接口", "接口规范": "接口", "协议/接口": "接口", "协议/文档": "接口",
    "协议/索引": "接口", "集成": "接口", "插件": "接口", "插件/组件": "接口",
    "Agent": "Agent", "提示词": "Agent", "自动化": "Agent",
    "文档": "文档", "知识": "文档",
    "身份/案例": "案例", "服务": "案例", "应用": "案例", "应用/资产": "案例",
    "工具": "工具", "工具/源码": "工具", "工具页": "工具", "主题": "工具",
    "结构": "结构", "模型/基准": "结构", "资源": "结构",
}


def num(x, d=0.0):
    try:
        return float(x)
    except Exception:
        return d


def refresh_types():
    p = os.path.join(R, "_kb", "05-resources.csv")
    if not os.path.exists(p):
        return 0
    rows = list(csv.DictReader(open(p, encoding="utf-8-sig")))
    for r in rows:
        r["resource_type"] = TYPE_MAP.get((r["resource_type"] or "").strip(), "结构")
    fields = list(rows[0].keys())
    with open(p, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in rows:
            w.writerow(r)
    return len(rows)


def build_views(rows):
    rev = sorted(rows, key=lambda r: (-num(r["reuse_score"]), num(r["migration_cost"], 9), r["product"]))
    lines = ["# 逆向清单 · 按「值得抄」排序", "",
             "> 复用分高、迁移成本低 = 好抄。", "",
             "| 资源 | 产品 | 类型 | 解决什么 | 怎么拿 | 抄成什么 | 复用分 | 迁移成本 |",
             "|---|---|---|---|---|---|---|---|"]
    for r in rev:
        lines.append("| %s | %s | %s | %s | %s | %s | %s | %s |" % tuple(
            r.get(k, "") for k in ("resource_name", "product", "resource_type", "problem_solved",
                                   "how_to_access", "reuse_form", "reuse_score", "migration_cost")))
    open(os.path.join(R, "_kb", "逆向清单.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")

    byprob = {}
    for r in rows:
        byprob.setdefault(r.get("problem_solved", "其他"), []).append(r)
    lines = ["# 日常选型 · 按「我要解决什么」查", ""]
    for prob, items in sorted(byprob.items(), key=lambda kv: -len(kv[1])):
        lines.append("## %s" % prob)
        for r in sorted(items, key=lambda x: -num(x["reuse_score"])):
            lines.append("- **%s**（%s）→ %s" % (r.get("resource_name"), r.get("product"), r.get("how_to_access")))
        lines.append("")
    open(os.path.join(R, "_kb", "日常选型.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")


def ima_manifest():
    ima = os.path.join(R, "_ima")
    os.makedirs(ima, exist_ok=True)
    rows = [["no", "title", "local_md", "local_html", "repo_md_url", "repo_html_url"]]
    for dirn in sorted(os.listdir(R)):
        dp = os.path.join(R, dirn)
        if not (dirn[:3].isdigit() and os.path.isdir(dp)):
            continue
        md = os.path.join(dp, "README.md")
        html = glob.glob(os.path.join(dp, "teardown-zh-*.html"))
        if not os.path.exists(md):
            continue
        rows.append([dirn[:3], "%s-%s" % (dirn[:3], dirn[4:]), md,
                     html[0] if html else "",
                     "https://github.com/lj22503/teardown-100/blob/main/%s/README.md" % dirn,
                     "https://github.com/lj22503/teardown-100/blob/main/%s/%s" % (dirn, os.path.basename(html[0])) if html else ""])
    with open(os.path.join(ima, "manifest.csv"), "w", encoding="utf-8-sig", newline="") as f:
        csv.writer(f).writerows(rows)
    return len(rows) - 1


def main():
    n = refresh_types()
    p = os.path.join(R, "_kb", "05-resources.csv")
    rows = list(csv.DictReader(open(p, encoding="utf-8-sig"))) if os.path.exists(p) else []
    if rows:
        build_views(rows)
    m = ima_manifest()
    print("KB 刷新：资源 %d 条，视图已更新，IMA 待发 %d 篇" % (n, m))


if __name__ == "__main__":
    main()
