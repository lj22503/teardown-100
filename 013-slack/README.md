---
type: 产品拆解
产品: Slack
slug: slack
队列号: "013"
分类: productivity
系列: AI产品Sense · 第 13 篇
拆解日期: 2026-11-26
实测状态: 未实测（本篇结论不含一手体验，仅采公开材料与评论证据）
状态: 已完成
tags:
  - product-sense
  - 应用层六维
---

# 013 · Slack

> 材料：公开页面 + 用户评论证据，**本篇未实测**。
> 框架：[[04-概念-应用层六维]]。

## 一句话结论

它是把业务动作标准化成消息流原子的协议层；AI 时代它不争「谁的模型强」，争「agent 住在谁家」。

拔电测试判为嵌入型：拿走 Slackbot 与 AI 摘要，频道、Slack Connect、Canvas、List、Huddle、Workflow Builder 都照常卖——AI 不是地基，是长在地基上的第二层。它的护城河也不在功能表上，在接入协议 + 权限模型 + 工作场所占据：2,600+ 应用愿意接它，是因为它先定义了身份、权限、事件与消息格式，生态替它长功能。代价是它的每一次 AI 升级都必须以「已有形态」出现——agent 得是一个能被 @ 的成员，而不是一个新 App。

## 应用层六维

| # | 维度 | 结论 |
|---|---|---|
| ① | 替掉哪一步 | 替掉的是「这件事该找谁、上次怎么定的」这段往返：原来靠记忆与私聊，现在靠频道历史 + Enterprise Search + @Slackbot。成本从「找人的时间」变成席位费（Free $0 起）——所以它的价值判断从来不是「AI 有多强」，而是「组织够不够大」。 |
| ② | 脏活谁干 | 它啃掉检索、摘要、跨应用取数、把结果写回 Canvas/List；甩回两件：一是权限与接入（app 审批、OAuth scope、管理员批准 MCP），二是治理（信息屏障、法定保留、DLP）。这两件是它最贵的部分，也是它最不愿意替你做的部分——因为那正是它收费的地方。 |
| ③ | 出来能不能用 | 能用，但产出需要人确认：Slackbot 在频道里给的是可排序/可筛选/可固定的视图与草稿，不是终稿。本期未实测这一点，只据官方功能页描述，因此不给「能不能直接用」的结论。 |
| ④ | 错了怎么兜 | 兜底在权限与审批，不在 AI：app approvals、MCP 管理员审批、Enterprise+ 的合规开关构成外层的护栏；但 AI 的产出有没有来源标注与置信度，本次未核验到证据——所以「它凭什么这么说」这一段仍然要靠人。 |
| ⑤ | 错一次多贵 | 大体可逆：消息可编辑/删除、Canvas 有版本、workflow 可停用。不可逆的是那条发到 250 个外部组织（Connect）里的消息——它一旦发出，就同时离开了你的权限边界。对 B 端，这才是真正「错不起」的地方。 |
| ⑥ | 不用它的替代 | 个人换得掉（Discord、Teams、甚至邮件），组织换不掉：历史 + 2,600 应用的集成位 + 治理策略 + 员工的肌肉记忆，四样叠起来，迁移成本远高于订阅费。所以它的留存不是「离不开」，是「换不起」。 |

## 三个必答

- **值不值这个价**：护城河是「强」的，但类型要看清：它强在协议与网络（2,600+ 应用按它的身份/权限模型写好、Connect 把外部组织拉进来），不强在 AI（AI 层几乎全是可复制的封装）。真正脆弱的地方只有一处：它的护城河建立在「工作发生在频道里」这个前提上，而 agent 时代的用户可能不再关心「在哪儿说」——那时它的协议层会从资产变成一层昂贵的中间件。
- **门槛在模型还是别处**：<strong>AI 构建过程</strong>：Slack 的 AI 不是「一个功能」，是一条从原子到封装的装配线。① 先有 12 个原子：Channel / Canvas / List / Message / Huddle / App / Agent / Slackbot / Workflow / MCP tool / Search / 权限。② 再给一条拼接公式：容器 × 身份 × 权限 ×
- **会不会留下**：2,600+ 应用的集成位与 OAuth 授权关系一旦铺开，换工具等于重做一遍接入与审批。

## 来源

- [官网首页（H1：All your people and AI agents working together；副标 Slack connects your team）](https://slack.com/)
- [Agent 平台页（The platform agents and AI call home；与 Anthropic / OpenAI / Perplexity 的互背书）](https://slack.com/features/agentic-platform)
- [Slackbot 功能页（AI 队友、现场产物、按席位固定成本口径）](https://slack.com/features/slackbot)
- [Slack AI 功能页（频道/线程摘要、每日回顾、AI 搜索、97 分钟口径）](https://slack.com/features/ai)
- [定价页（四档金额、Slackbot limited trial、Enterprise+ 无周上限、Flex Credits、教育折扣）](https://slack.com/pricing)
- [Workflow Builder 功能页（付费功能、up to 15 conditions、70+ 连接器、AI 生成工作流）](https://slack.com/features/workflow-automation)
- [Slack MCP Server 文档（https://mcp.slack.com/mcp，远程 HTTP + OAuth，可读写消息/Canvas/List）](https://docs.slack.dev/ai/slack-mcp-server)
- [Slackbot MCP Client 文档（反向接入、4 种鉴权）](https://docs.slack.dev/ai/slackbot-mcp-client)
- [Slackbot Skills 文档（markdown/canvas → 创建/更新/组织级发布/入成员库）](https://docs.slack.dev/ai/slackbot-skills)
- [Marketplace（官方口径 Browse over 2,600 apps；23 个分类与编辑合集）](https://slack.com/marketplace)
- [模板库（1 gallery + 14 分类 + 35 个模板）](https://slack.com/templates/gallery)
- [产品级对比页（Slack vs Teams，含 94% / 97min / 1.7M 三个数字）](https://slack.com/compare/slack-vs-teams)
- [营销站 sitemap（英文 1,769 条；13 个语种子 sitemap）](https://slack.com/sitemaps/sitemap_en-us.xml)
- [Marketplace sitemap（英文 2,881 条 = 2,871 应用页 + 9 合集 + 1 首页）](https://slack.com/sitemaps/sitemap_marketplace_en-us.xml)
- [帮助中心 sitemap（英文 579 条 = 578 篇文章 × 13 语言）](https://slack.com/sitemaps/sitemap_help_en-us.xml)
- [开发者文档 sitemap（3,266 条文档 URL：359 API / 121 事件 / 129 scope / 46 block element）](https://docs.slack.dev/sitemap.xml)
- [G2 评论页（4.5 分 / 40,606 条；5★75% · 4★20% · 3★3% · 2★0% · 1★0%）](https://www.g2.com/products/slack/reviews)
- [增长史与方法（2013 发布 / 2019 DPO / 2021 Salesforce 收购 / 2025 阻止 LLM 索引）](https://en.wikipedia.org/wiki/Slack_(software))

---

Created by ranbing · 拆解100个AI+产品。
— 产品拆解 · Principal PM 分析
