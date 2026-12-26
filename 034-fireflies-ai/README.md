---
type: 产品拆解
产品: Fireflies.ai
slug: fireflies-ai
队列号: "034"
分类: ai-meeting-notetakers
系列: AI产品Sense · 第 34 篇
拆解日期: 2026-12-26
实测状态: 未实测（本篇结论不含一手体验，仅采公开材料与评论证据）
状态: 已完成
tags:
  - product-sense
  - 应用层六维
---

# 034 · Fireflies.ai

> 材料：公开页面 + 用户评论证据，**本篇未实测**。
> 框架：[[04-概念-应用层六维]]。

## 一句话结论

记录这一层它已经封顶；争议全在「摘要能不能直接用」和「自动化敢不敢放手」。

它把「会议里谁说了什么」做到了不需要人再动手：bot 按日历自动进场、100+ 语言转录、每句话带时间戳可回听（C）。但用户原话最集中的两类抱怨不是准确率，而是「摘要给一堆假待办，我拆它比自己写还久」与「该进的时候没进，我丢了会上的信息」（B）。六维看下来：省下的记录时间是真的，兜底基本靠人复核，所以它是省事工具，不是可以撒手不管的同事。

## 应用层六维

| # | 维度 | 结论 |
|---|---|---|
| ① | 替掉哪一步 | 替掉「会中手记 + 会后补纪要 + 会后手动建待办」这一串。C：bot 按日历自动进场、100+ 语言转录、会后即出摘要与 action items；B：用户原话是「一场重要会议 bot 没进去，我只能手写，丢了很多信息」。频次是每天 1–5 次、每次 20–30 分钟的记录动作；具体省几分钟本篇没有一手计时，不写具体数字（A 缺位）。 |
| ② | 脏活谁干 | 它啃掉三件：进会议（bot / 扩展 / 桌面端三条路）、转录与说话人切分、把 action item 推进 15+ 项目管理工具（C）。甩回给你三件：日历读写与自动加入规则（不设就会乱入 1-on-1，B）、说话人标错后的手改（B：一年多我都在教它谁在说话）、系统级听写与录制权限（B：Mac 的 Fn 键被改而没人告知）。判断：甩回的恰好是这个品类的真门槛——权限与日历，不是模型（[推断]）。 |
| ③ | 出来能不能用 | 直接用：转录、时间戳回听、简短纪要（B：PH 好评「98% 准确、可检索」）。改一两处：摘要要删掉一半假待办、改错说话人（B：30 分钟的会给 30+ 个 action，我拆它比写还久）。基本重做：要发给客户或进项目历史的纪要——G2 4 星用户明确说要人复核，否则「周五也许行」会被写成「周五定了」（B）。 |
| ④ | 错了怎么兜 | 以「可核对来源 + 人工复核」为主：每句有时间戳可回听、转录可编辑、说话人可纠正（C）；企业档还有规则引擎、审计日志、仅转录+摘要模式（C：定价页）。没有内容层的自动校验：摘要夸大了业务承诺，系统不拦，只能靠人（B：G2 原文「AI 仍需要人复核，探索性对话最容易被写过头」）。→ 兜法：可核对来源 + 人工复核，没有规则校验。 |
| ⑤ | 错一次多贵 | 分两半。记错了便宜：原文与录音都在，改一句或重新生成摘要即可（C：转录可编辑、可回听）。没记上很贵：bot 没进场等于这场会不存在，用户只能手写补（B：丢了很多信息；B：经常不录，笔记里根本没有）。往外发更贵：把没复核的摘要当项目历史，会把「可能」写成「已定」（B）。结论：错得起的前提是人先看一遍——这正是它不敢全自动的原因（[推断]）。 |
| ⑥ | 不用它的替代 | 换得掉，用户已经在换：B 里有明确「改用 Granola」「Fathom 界面更简单、支持更好」；官网 FAQ 自己把 Otter、Granola 列为对比对象（C）。换的成本不在钱（$10–19 / 席位），在重配日历规则、重建历史会议与搜索索引、重接 CRM / ATS（[推断]，依据其知识库与集成深度）。个人换一次一个下午，团队换一次一个采购周期（[推断]）。 |

## 三个必答

- **值不值这个价**：半个护城河：历史会议 + 团队引用 + 集成深度是真迁移成本（C）；但「记录」这一层正被会议软件免费吸收（[推断]）。
- **门槛在模型还是别处**：模型被用在四个环节：转录（100+ 语言）、摘要与待办抽取、跨会议问答（AskFred 与知识库）、实时辅助（Live Assist 在通话中给建议）。企业档还有「仅转录 + 摘要」模式，说明有客户只信前两环（C：定价页）。
- **会不会留下**：接上日历与 CRM 后，停下来就有人漏跟进（C：FredBots、CRM 同步）

## 来源

- [Fireflies.ai 官网首页（C：定位 Fred, Your AI Teammate For Meetings, Emails, Messages, Tasks；USED ACROSS 1 MILLION+ COMPANIES；AI Notetaker / Email Assistant / Slack Assistant / Fireflies Talk / Knowledge Base & Search / Tasks / Personal Assistant / Analytics / AskFred / FredBots / Live Assist / Voice Agents；240+ 应用集成；ISO 42001、SOC 2 Type II、GDPR 不用于训练、Enterprise 私有存储与 HIPAA）](https://fireflies.ai/)
- [Fireflies.ai 定价页（C：Free $0 / Pro $18 月付或 $10 年付 / Business $29 或 $19 / Enterprise $39 仅年付；AI credits 20 / 30 / 50；存储 400 分钟每团队 / 8,000 分钟每席位 / 无限；录制上限 2 / 2 / 3 / 4 小时；API 30 次每分钟·500 次每天（免费）与 60 次每分钟·5,000 次每天（Pro）；100+ 语言；Chrome 扩展免 bot 录制；SSO / SCIM、审计日志、规则引擎、私有存储、仅转录+摘要模式）](https://fireflies.ai/pricing)
- [Fireflies.ai 帮助中心（C：bot 加入机制 fred@fireflies.ai、自动加入设置、转录编辑与说话人纠正、时间戳笔记、全局搜索）](https://guide.fireflies.ai/)
- [Fireflies.ai API 文档（C：会议、转录、摘要的接口与 webhook）](https://docs.fireflies.ai/)
- [Fireflies.ai 博客（C：产品更新与用法说明，用于核对功能存在性）](https://fireflies.ai/blog)
- [G2 Fireflies.ai 用户评论（B：760 条评论 4.7 分，5 星 91%、1 星 1%；差评原话含 30 分钟会 30+ action、说话人标错一年多、会议未录制、账单与退款、需过 17 个界面、bot 乱入 1-on-1、外部人需注册；4 星原话「AI 仍需要人复核」）](https://www.g2.com/products/fireflies-ai/reviews)
- [Product Hunt Fireflies.ai 评论（B：33 条评论，好评集中在转录与摘要准确、可检索、API 易用；Cons 含定价贵、语言限制、bot 行为打扰）](https://www.producthunt.com/products/fireflies-ai/reviews)
- [Product Hunt 产品页（B：产品介绍与社区反馈池；该页对直连抓取返回 403，本篇不引用其页面正文，仅引用已采集的评论原文）](https://www.producthunt.com/products/fireflies-ai)
- [Granola 官网（对照：不进场、吃系统音频的方案，用于竞品地图与「换去 Granola」原话的对照）](https://www.granola.ai/)
- [Fathom 官网（对照：被用户直接拿来做界面与支持对比的对手）](https://fathom.video/)
- [Otter.ai 官网（对照：官网 FAQ 自己点名的同赛道对手）](https://otter.ai/)
- [tl;dv 官网（对照：录制与片段剪辑侧常被一起提的对手）](https://tldv.io/)


## 证据等级

**SIX_GRADE：B+**

**SIX_GRADE_NOTE**：六维每条都有 B 或 C——①③⑤ 主要靠 G2 与 PH 用户原话（B），②④⑥ 靠官网、定价页与帮助中心（C），④另有一条 G2 4 星原话加强；本篇未实测，因此不给 A。

## 评论证据（用户原话）

- 待办太多、返工（B，G2 1 星）：「30 + actions from a 30 minute meeting..? Get real. I spend more time unpicking it and trying to make sense of it than I would writing the notes myself.」
- 只是转录再贴给模型（B，G2）：「just a transcription service... copy-pastes to ChatGPT with prompts... summaries make no sense」。
- 说话人长期标错（B，G2）：「It doesn't record the right person... Aaron... actually Mike... a year + of me re-writing and trying to teach the AI who is talking」。
- 该录没录（B，G2）：「Meetings won't record a lot of the time」；重要会议 bot 没加入，只能手写并丢信息，客服三天未回。
- 需要人复核（B，G2 4/5 星）：「The AI still needs a human check before its interpretation becomes part of the project history... 'Friday could work'... very different from actually committing to Friday」。
- 外部人必须先注册（B，G2）：「forces you to sign up... 17 different screens... just to view the transcripts」。
- 默认自动加入过激（B，G2 4/5 星）：auto-join 默认值可能误进 private 1-on-1。
- 账单与退款（B，G2）：未清晰同意被收三个月 Business 与 AI credits；自动续费无邮件、取消无果、不退款。
- 换去别家（B，G2）：「Randomly not joining meetings. UI is not as simple or easy as Fathom. Support is terrible in comparison to Fathom.」
- 好评侧（B，PH，33 条）：automated meeting notes 12、meeting recording 9、AI Super Summaries 8、productivity 7；Cons：expensive pricing 2、language limitation 2、spammy bot behavior 3。
---

Created by ranbing · 拆解100个AI+产品。
— 产品拆解 · Principal PM 分析
