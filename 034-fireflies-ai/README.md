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

> 材料：官网 / 定价页 / 帮助中心 / API 文档 + Product Hunt 与 G2 评论证据，**本篇未实测**。
> 框架：[[04-概念-应用层六维]]。

## 一句话结论

它把「会开完没人记、记完没人看」这件组织性脏活做成了默认动作——bot 自己进会、逐句带时间戳、会后把待办推进 CRM；护城河是语料与集成路径，枷锁是「摘要还得人改一遍」和「bot 在不在场」。

<p>Fireflies 的自我定位已经不是会议记录，而是 AI teammate：Fred 这个名字同时挂在不记录（notetaker）、邮件助理、Slack 助理、语音 agent、知识库搜索上（C：官网）。对外它仍按人卖：免费档先给「无限转录」，把「拿走」和「自动化」锁在 Pro 之后（C：定价页）。</p><p>钱收在两处：席位（Free $0 / Pro $10 / Business $19 / Enterprise $39，年付价）与 AI credits（20 / 30 / 50）（C：定价页）。</p>

## 应用层六维

| # | 维度 | 结论 |
|---|---|---|
| ① | 替掉哪一步 | 替掉「边开会边记 + 会后整理 + 手建待办」这一串。原来：一场 20–30 分钟的会会后要花十几分钟整理；现在：会后笔记与待办自己出来（C：日历自动加入、100+ 语言转录、摘要与 action item）。没替掉：判断哪条待办是真的（B：一场 30 分钟的会给出 30+ 条 action，"我花在拆解它的时间比我自己写还多"）。本篇无一手计时（A 缺），不给分钟数。 |
| ② | 脏活谁干 | 它啃掉三件：进场（bot / 扩展 / 桌面录制）、转录与分说话人、把待办推给 15+ 项目工具（C）。甩回给你三件：日历授权与自动加入规则（放太宽就乱进 1-on-1，B）、说话人标错后的手工纠正（B：一年多还在教它认人）、系统级听写与录制权限（B：更新后改掉了 Mac 的 Fn 键）。判断：甩回的正是这个品类的真门槛——权限与日历，不是模型（[推断]）。 |
| ③ | 出来能不能用 | 直接用：转录、时间戳回听、短笔记（B：PH 好评集中在「转录 98% 准、能搜」）。改一两处：删掉一半不存在的待办、改说话人（B）。基本重做：要发给客户或进项目历史的段落——G2 4 星原话「AI 的解读进入项目历史前仍需要人复核」，否则「周五也许行」就变成「周五可以」（B）。 |
| ④ | 错了怎么兜 | 兜法是「可回溯原文 + 人复核」：每句话带时间戳可回听、转录可编辑、说话人可纠正（C）；企业档另有规则引擎、审计日志、仅转录+摘要模式（C：定价页）。内容层没有自动校验：摘要把承诺放大，没有任何机制拦（B）。→ 兜法：可回溯源 + 人工复核，没有规则校验。 |
| ⑤ | 错一次多贵 | 分两半：记错很便宜——音频和转录都在，改一句或重新生成摘要即可（C）。漏记很贵——bot 没进会，这场会就不存在，只能手写（B："只能手写笔记，丢了很多信息"；B："很多时候根本不录"）。发出去更贵——未复核的摘要进入项目历史，「也许」变「说定」（B）。便宜的前提是人先看一眼，这正是它停在「半自动」的原因（[推断]）。 |
| ⑥ | 不用它的替代 | 换得掉，而且用户真的在换：B 里有明确换去 Granola、以及「Fathom 的 UI 更简单、支持更好」；它自己的 FAQ 把 Otter、Granola 写成了对比对象（C）。切换成本不在钱（$10–19 每席位），在重配日历规则、重建会议历史与搜索索引、重接 CRM / ATS（[推断]）。个人一下午能换，团队要走一次采购（[推断]）。 |

## 三个必答

- **值不值这个价**：值是「省掉记录这件事」，不是「替掉判断」。席位 $10–19 买到的是自动进场 + 100+ 语言 + 240+ 集成 + 合规（C），这套组合在同价位里最全；但摘要层要人复核（B），所以它卖的仍是「更快的初稿」，不是「可直接发出去的成品」。真正的价格争议在 credits 与「无限摘要」并排出现，用户不清楚什么会被扣费（[推断]），以及 G2 上被反复提到的自动续费与退款（B）。
- **门槛在模型还是别处**：门槛不在模型。转录已经是商品，模型差异用户感知不到（B 里的抱怨无一是「识别不准」，全是「待办太多」「说话人不对」「没进会」）。真正门槛是三件：日历与系统权限（C）、自动加入的礼仪规则（B：乱进 1-on-1、外部人必须注册才能看）、以及下游写入路径（C：CRM / ATS / 项目工具）。这三件都不是训练能解决的。
- **会不会留下**：会留下，但留的是语料不是界面。会议历史越多越难搬，团队在别人分享的笔记里形成引用习惯（C：知识库与全局搜索），集成接进 CRM 后停用等于漏跟进（C：FredBots）。所以它的护城河是时间型：越用越沉，但单条记录的替代成本趋近于零（[推断]）。

## 证据等级

**SIX_GRADE：B+**
**SIX_GRADE_NOTE**：六维每条都有 B 或 C——①③⑤ 主要靠 G2 与 PH 用户原话（B），②④⑥ 靠官网、定价页与帮助中心（C），④另有一条 G2 4 星原话加强；本篇未实测，因此不给 A。

## 评论证据（用户原话）

- **待办太多、返工**（B，G2 1 星）：「30 + actions from a 30 minute meeting..? Get real. I spend more time unpicking it and trying to make sense of it than I would writing the notes myself.」并称 customized summaries 实际不存在。
- **只是转录 + 贴到 ChatGPT**（B，G2 差评）：「just a transcription service... copy-pastes to ChatGPT with prompts... summaries make no sense」。
- **说话人识别长期不准**（B，G2）：「It doesn't record the right person... Aaron... actually Mike... a year + of me re-writing and trying to teach the AI who is talking」。
- **该录没录**（B，G2）：「Meetings won't record a lot of the time」；另一条称重要会议 bot 没加入，只能手写笔记并丢信息，客服三天未回。
- **需要人复核的判断依据**（B，G2 4/5 星）：「The AI still needs a human check before its interpretation becomes part of the project history. Exploratory conversations... 'Friday could work'... very different from actually committing to Friday」。
- **外部人必须先注册**（B，G2）：「forces you to sign up... go through 17 different screens... just to view the transcripts... somebody shares with you」。
- **默认自动加入过于激进**（B，G2 4/5 星）：bot auto-join 默认值可能误进 private 1-on-1。
- **账单与退款**（B，G2）：未清晰同意即被收三个月 Business 与 AI credits；自动续费无邮件、取消无果、不退款。
- **换去别家**（B，G2）：「Randomly not joining meetings. UI is not as simple or easy as Fathom. Support is terrible in comparison to Fathom.」
- **好评侧**（B，PH）：Transcript accuracy、Automated meeting notes、AI Super Summaries、AI-powered search、integration with tools 是出现最多的优点（AI 汇总计数：automated meeting notes 12、meeting recording 9、AI Super Summaries 8、productivity 7）；Cons 侧为 expensive pricing 2、language limitation 2、spammy bot behavior 3。

## 来源

- [Fireflies.ai 官网首页（C：定位 Fred, Your AI Teammate For Meetings, Emails, Messages, Tasks；USED ACROSS 1 MILLION+ COMPANIES；AI Notetaker / Email Assistant / Slack Assistant / Fireflies Talk / Knowledge Base & Search / Tasks / Personal Assistant / Analytics / AskFred / FredBots / Live Assist / Voice Agents；240+ 应用集成；ISO 42001、SOC 2 Type II、GDPR 明确不用于训练、Enterprise 私有存储与 HIPAA / FERPA）](https://fireflies.ai/)
- [Fireflies.ai 定价页（C：Free $0 / Pro $18 月付或 $10 年付 / Business $29 或 $19 / Enterprise $39 仅年付；AI credits 20 / 30 / 50；存储 400 分钟每团队、8,000 每分钟每席位、无限；录制上限 2 / 2 / 3 / 4 小时；API 30 次每分钟 500 次每天（Free）与 60 次 5,000 次（Pro）；100+ 语言；Chrome 扩展免 bot 录制；SSO / SCIM、审计日志、规则引擎、私有存储、仅转录+摘要模式）](https://fireflies.ai/pricing)
- [Fireflies.ai 帮助中心（C：bot 以 fred@fireflies.ai 身份加入、自动加入设置、转录编辑与说话人纠正、时间戳笔记、全局搜索）](https://guide.fireflies.ai/)
- [Fireflies.ai API 文档（C：会议、转录、摘要接口与 webhook）](https://docs.fireflies.ai/)
- [Fireflies.ai 博客（C：产品更新与用法，用于核对功能存在性）](https://fireflies.ai/blog)
- [G2 Fireflies.ai 评论（B：760 条 4.7 分，5 星 91%、4 星 4%、1 星 1%，按 Lowest Rated 抓取；差评原文含 30 分钟 30+ action、说话人标错一年多、会议未录、账单与退款、需过 17 个界面、bot 乱入 1-on-1、外部人需注册；4 星原话「AI 仍需要人复核」）](https://www.g2.com/products/fireflies-ai/reviews)
- [Product Hunt Fireflies.ai 评论（B：33 条；好评集中在转录与摘要准确、可检索、API 易用；Cons 含定价贵、语言限制、bot 行为打扰）](https://www.producthunt.com/products/fireflies-ai/reviews)
- [Product Hunt 产品页（B：产品介绍与评论池；该页对直连抓取返回 403，本篇不引用其页面正文，只引用已采集的评论原文）](https://www.producthunt.com/products/fireflies-ai)
- [Granola 官网（对照：不进场、吃系统音频的方案，用于竞品地图与「换去 Granola」原话对照）](https://www.granola.ai/)
- [Fathom 官网（对照：被用户直接拿来做界面与支持对比的对手）](https://fathom.video/)
- [Otter.ai 官网（对照：官网 FAQ 自己点名的同赛道对手）](https://otter.ai/)
- [tl;dv 官网（对照：录制与片段剪辑侧常被一起提的对手）](https://tldv.io/)

---

Created by ranbing · 拆解100个AI+产品。
— 产品拆解 · Principal PM 分析
