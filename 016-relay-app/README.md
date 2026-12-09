---
type: 产品拆解
产品: Relay.app
slug: relay-app
队列号: "016"
分类: no-code-ai-agent-builder
系列: AI产品Sense · 第 16 篇
拆解日期: 2026-12-09
实测状态: 未实测（本篇结论不含一手体验，仅采公开材料与评论证据）
状态: 已完成
tags:
  - product-sense
  - 应用层六维
---

# 016 · Relay.app

> 材料：公开页面 + 用户评论证据，**本篇未实测**。
> 框架：[[04-概念-应用层六维]]。

## 一句话结论

它把「AI 干活前先让人签字」做成了产品积木，这是这条赛道里最对的一刀；但公司没等到这套积木变成壁垒——人一走，产品就关，数据全删。

拔电测试判为**中间态**：拿走 AI，产品还能跑（连接器、审批积木、运行历史都在），但差异化没了——它退化成又一个自动化工具，属于「能看、不能用出原来的意思」。所以它的价值不在模型，在流程工程；而真正杀死它的不是竞品，是团队的退出——关停那天，用户的工作流与历史被一并删除。六维第⑤条（错一次多贵）在这里给出了最贵的答案。

## 应用层六维

| # | 维度 | 结论 |
|---|---|---|
| ① | 替掉哪一步 | 替掉的是「串系统的重复动作 + 雇人盯流程」：一份专用 SaaS 的双倍订阅费，换成一个 Google Form + 一个 AI agent + 几条流程（用户原话）；另一头是 3 小时 2,000+ 条 VC bio 这种人力做不完的量。原来是人天加外包或专用 SaaS 费用，现在是几天搭建加 $19/月。 |
| ② | 脏活谁干 | 它啃掉三件：连接器与授权、AI 步骤编排、审批与留痕。甩回两件：① 长尾系统自己上 webhook；② 异常处理与 AI 输出不合 schema 的兜底自己搭（用户明确要「自动 if-then」而没有）。第二件是真门槛——它不是脏活，是可靠性工程。 |
| ③ | 出来能不能用 | 多数评论落在「能用」：切换后三天内跑起系统、日常流程在跑；但要改一两处——异常通知、按成本排序运行、HIPAA 场景直接不能用（无 BAA）。归到「改一两处」，不是「直接用」。 |
| ④ | 错了怎么兜 | 人工复核是它的产品选择：AI 步骤内建审核要求 + 核准积木 + 表单收集 + 等待 Webhook，四件套把兜底摆在流程里。缺的是自动兜底（规则校验）——所以严格说是「人工复核为主、规则校验为辅」。 |
| ⑤ | 错一次多贵 | 流程内部可撤回（看运行历史、改流程）；对外动作靠审批卡住。但最贵的一次错发生在产品层：关停时所有工作流与历史永久删除，错一次等于资产清零。这是系列里唯一给出「不可逆」实证的一篇。 |
| ⑥ | 不用它的替代 | 换得掉，而且已经被迫换：n8n（审批节点要用 Wait + Slack/表单重建，不一一对应）、Zapier（HITL 从付费档起）、Make、Gumloop。换的成本主要不是工具，是把「谁批准什么」重新排一遍。 |

## 三个必答

- **值不值这个价**：产品层有一层薄壁垒（审批即节点 + 双计量定价 + 服务口碑），公司层没有壁垒（单一创始人、两轮小额融资、无生态锁定），所以护城河没能穿越团队的离开。
- **门槛在模型还是别处**：AI 在它这里的位置很明确：AI 是流程里的一种步骤，不是整个产品。用户用它跑抽取字段、写草稿、总结、生成内容，然后在出口处被人拦住。官方支持 GPT / Claude / Gemini 多模型并可自带 API key，说明它把模型当可替换零件。
- **会不会留下**：组织习惯：谁批哪一步被写进流程，换工具等于重排权责。

## 来源

- [Relay.app 官网（现为关停公告：2026 年 9 月关停，账号、工作流、运行历史永久删除）](https://relay.app/)
- [关停前官网存档（Internet Archive，2026-07-14）](https://web.archive.org/web/20260714102304/https://www.relay.app/)
- [关停前定价页存档快照（2026-06-29）](https://web.archive.org/web/20260629112941/https://www.relay.app/pricing)
- [Product Hunt 产品页（2026-02-03 发布，2.2K 关注）](https://www.producthunt.com/products/relay-app)
- [Product Hunt 用户评论（43 条，本篇 B 级证据主要来源）](https://www.producthunt.com/products/relay-app/reviews)
- [G2 评论页（4.5 / 2,178 条；本篇差评正文抓取失败，仅取到聚合分）](https://www.g2.com/products/relay-app/reviews)
- [TechMoon：Relay.app 关停与创始人加入 Google Chrome 的报道，含最后版本定价快照](https://techmoon.xyz/relay-app-ai-automation-shutdown)
- [第三方迁移指南：Relay 到 n8n 的流程迁移做法（审批节点需 Wait + Slack/表单重建）](https://newanv.com/relay-to-n8n)
- [n8n 官网（开源可自托管，替代路线之一）](https://n8n.io/)
- [Zapier 帮助中心（Human in the Loop：Collect Data、Request Approval）](https://help.zapier.com/)
- [Make 官网（可视化自动化画布）](https://www.make.com/)
- [Gumloop 官网（AI-first 流程沙盒）](https://www.gumloop.com/)
- [Glean 官网（企业级搜索与助手，用户称价格与技术门槛偏高）](https://www.glean.com/)

---

Created by ranbing · 拆解100个AI+产品。
— 产品拆解 · Principal PM 分析
