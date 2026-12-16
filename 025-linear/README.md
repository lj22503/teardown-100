---
type: 产品拆解
产品: Linear
slug: linear
队列号: "025"
分类: project-management
系列: AI产品Sense · 第 25 篇
拆解日期: 2026-12-16
实测状态: 未实测（本篇结论不含一手体验，仅采公开材料与评论证据）
状态: 已完成
tags:
  - product-sense
  - 应用层六维
---

# 025 · Linear

> 材料：公开页面 + 用户评论证据，**本篇未实测**。
> 框架：[[04-概念-应用层六维]]。

## 一句话结论

它真正卖的是「协调」，不是「记录」：官网迁移页把这句话说透了——agent 会读上下文、写代码、改 issue，于是协调成了最难的一段。

官方给的机制是三条：issue、项目、spec 以干净 Markdown 存（原文：stores every issue, project, and spec in clean Markdown with native MCP tools）；人可以「把 issue 直接指派给 Cursor、Codex 或 Claude」；项目和路线图留在人类层。用户端最硬的证据来自一位用了两家公司的 PM：「这是我的首选工具，但有几处磨人的毛边」。所以它不是无痛工具，是一个用「统一数据模型 + 快」换「定制自由」的交易。

## 应用层六维

| # | 维度 | 结论 |
|---|---|---|
| ① | 替掉哪一步 | 原来：Jira + 一堆插件 + 一个专职管理员 + 散在 Sheets/Productboard 的路线图。官方迁移页原话：Brex 把四个工具并成一个路线图；Klaviyo 退役二十年自定义 Jira 工作流；Oscar Health 的自定义字段多到撞上 Atlassian 硬上限（C）。现在：一套 Cycles/Projects/Initiatives，进度自动往上卷，agent 直接改 issue。官方没给「原来每周花多少小时」的数字，本篇不编。可核的成本对照：Jira Cloud Standard 1–100 用户 $9.05/用户/月 vs Linear Business $16（C）。 |
| ② | 脏活谁干 | 它啃掉三件：把组织复杂度变成一套统一数据模型（不需要专职管理员）、把 issue 与 PR 状态用 webhook 自动同步（用户原话：「基于 GitHub 事件自动更新状态、留评论、追进度」）、把 issue 存成 agent 能直接读的干净 Markdown + native MCP。甩回给你三件：权限与可见性的设置（PH「看不到 ticket 不知道去哪了」、G2「权限没解释清楚」）、流程与视图的适配（没有看板、定制受限、「opinionated by design」）、agent 用量的预算（定价页一律 usage-based，无公开单价）。**权限**是这个品类真正的脏活，而它恰好把这段从管理员手里拿走、交给了每个人。 |
| ③ | 出来能不能用 | 分两档看。结构化产物（issue、项目、路线图、导出 CSV）：可直接用，G2 原话「喜欢能把数据导成 CSV 做分析」；但要跨团队汇总或用看板，得**改一两处**（PH 评论聚合里 no kanban board 出现 9 次）。agent 产物（Review Agent、Triage Intelligence、Linear Code 全标 Beta）：属于**需人工复核**，官方自己在定价与首页都标了 Beta / Coming soon，等于承认还没到能直接用的程度。 |
| ④ | 错了怎么兜 | 兜底靠**人工复核 + 状态可追溯**：issue 与 PR、Slack 讨论同处一地，agent 的每个动作落在 issue 上，官方称全部以干净 Markdown 存（C）；review 走 Guided Reviews 与 diff。但 G2 原话点出「API 和 MCP 只做了部分」，且官方未见任何置信度标注或生成结果校验机制。结论：人与代码是可靠来源，agent 的判断不是——这一维的下限由人兜。 |
| ⑤ | 错一次多贵 | 编辑层错得起：issue 可改、可关、评论留痕，agent 做错了人 review 时能退回。协作层错一次很贵：把团队可见性配错，用户原话是「一次次困惑为什么看不到 ticket」，而这类错误没有报错提示，只会表现为「人找不到东西」。迁移层最贵：换工具是全公司动作，官方自己拿「几周不是几个季度」当卖点，说明这一步失败的代价它心知肚明。结论：**编辑错得起，权限与迁移错不起**。 |
| ⑥ | 不用它的替代 | 换得掉，但看你要哪一层。要治理与合规（自定义字段、审计、超大组织）→ Jira；要业务团队也能用 → Asana / Monday；要开源可自托管 → Plane（PH 相似产品区原话「Work infrastructure for humans and agents」，定位几乎撞车）；只要工程侧、issue 与代码同源 → GitHub Issues / Projects，G2 原话就是「我更希望直接被带到 GitHub」；不做也能交差 → 白板 + 周会（多数小团队的真实选择）。换不掉的只有一个场景：人和 agent 要在同一批 issue 上交接工作。 |

## 三个必答

- **值不值这个价**：值这个价，但要看你在哪个位置。Business $16/用户/月，对一支已经在用 coding agent 的工程团队，它省掉的是一份专职 Jira 管理岗与每周的同步会；对照 Jira Cloud Standard 约 $9/用户/月的表价，多出的 $7 买的是「不用配字段」和「agent 能直接改单」。反过来，如果团队只需要工单流转、没有 agent 参与，这 $7 买不到东西——Jira 或 GitHub Issues 更划算。
- **门槛在模型还是别处**：门槛不在模型：MCP 是公开协议，Cursor、Codex、Claude 谁都能接，官方自己也说「assign issues directly to Cursor, Codex, or Claude」。难补的是三件工程活：一套让几千人不用配字段的统一数据模型、把 issue 与 spec 存成 agent 直接吃得下的干净 Markdown、以及「Everything feels instant」
- **会不会留下**：切换成本是公司级的，不是个人级的：路线图、issue 历史、Slack/GitHub 集成、agent 的 MCP 连接、团队权限约定全绑在一起。

## 来源

- [Linear 官网首页](https://linear.app/)
- [定价页（四档与 usage-based 标注）](https://linear.app/pricing)
- [迁移对比页（八个企业案例与人数）](https://linear.app/switch)
- [客户案例页](https://linear.app/customers)
- [官方文档](https://linear.app/docs)
- [更新日志](https://linear.app/changelog)
- [Linear MCP 入口（PH 页列出）](https://mcp.linear.app/mcp)
- [Product Hunt 产品页（480 条评论、4.9 分）](https://www.producthunt.com/products/linear)
- [Product Hunt 评论页（本篇 8 条 B 级原话来源）](https://www.producthunt.com/products/linear/reviews)
- [G2 评论页（本篇 10 条 B 级原话来源）](https://www.g2.com/products/linear/reviews)
- [Atlassian Jira 云定价（竞品价格对照）](https://www.atlassian.com/software/jira/pricing)

---

Created by ranbing · 拆解100个AI+产品。
— 产品拆解 · Principal PM 分析
