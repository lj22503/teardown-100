---
type: 产品拆解
产品: Dovetail
slug: dovetail
队列号: "032"
分类: user-research
系列: AI产品Sense · 第 32 篇
拆解日期: 2026-12-26
实测状态: 未实测（本篇结论不含一手体验，仅采公开材料与评论证据）
状态: 已完成
tags:
  - product-sense
  - 应用层六维
---

# 032 · Dovetail

> 材料：公开页面 + 用户评论证据，**本篇未实测**。
> 框架：[[04-概念-应用层六维]]。

## 一句话结论

它把「用户说过什么」做成了可引用的资产，也把「记录」本身变成了计费单位——护城河是攒下来的证据，枷锁是每接一条数据都要算钱。

<p>Dovetail 已经不在「研究工具」这一格了：官网自我定义是 Customer Context Layer，给 agent 供上下文，答案必须指回原始证据与收入影响（C）。它真正卖出去的也不是转写和标签，而是「历史研究可以一直查、一直复用、别人也能查」——用户自己的说法是 living, searchable repository, rather than insights forgotten about in old reports gathering dust（B）。</p><p>代价写在计费结构里：每个 data point 处理 1 credit，做 redaction 再 +1，Chat / Digital Twin / Agent 按任务复杂度浮动，credit 是工作区共享池、管理员不能给个人设预算、合同到期未用即作废且不退（C）。于是「要不要多接一个 source」从研究决策变成了财务决策（[推断]）。结论：产品是真的、能力是真的，信任裂缝也是真的——13 条公开评论里唯一那条 1 星，就是工作区被删、三个月工作没了（B）。</p>

## 应用层六维

| # | 维度 | 结论 |
|---|---|---|
| ① | 替掉哪一步 | 替掉「再翻一遍录音找原话」和「旧报告吃灰」这两步。没替掉：判断哪条证据该进 roadmap（C 只做到 connects customer evidence to product decisions，不替你排优先级）；以及把素材接进来的活（每个 source、每个数据点都要人决定导不导，且计费，C）。B 侧原话印证：解决的是 customer feedback is everywhere, but actual insights are nowhere。 |
| ② | 脏活谁干 | 自动干：转写、说话人识别、翻译、OCR、分类、摘要、embedding、CRM enrichment、PII redaction（C：官方列了 10 项处理）。甩回给人：①导入决策（导哪些 source、导多少历史，全按 data point 计费，C）；②额度治理（credits 共享池，管理员不能给个人或团队设预算，C）；③redaction 复核（不应用不扣、应用了每条 +1，C）。B 侧提醒：行业术语与非母语口音更容易转错，最后一公里校对仍在人手里。 |
| ③ | 出来能不能用 | 能直接用：带引用的答案、带引用的 Docs（C）。要改一两处：Agent 起草需求文档再经 MCP 发到 Jira / Linear（C），发出去之前得有人看。基本还得人来：把一个季度的证据压成「先做哪个」（C 侧无自动优先级；B 侧夸的是变成 roadmap「effortless」，说明判断仍由人做，只是材料齐了）。 |
| ④ | 错了怎么兜 | 兜错比同类扎实：答案逐条引用回原文、AI 自动 redaction、audit log、token 花费可追踪、kill switch、SOC 2 Type II / ISO 27001 / ISO 42001（C）。但最贵的一类错没兜住：13 条公开评论里唯一那条 1 星写的是升级付费后 workspace disconnected，三天沟通后被告知 workspace had been deleted，三个月工作没了（B）——这不是模型错，是「数据还在不在」；官网与定价页没有任何导出 / 停服 / 恢复承诺（C：对比页只对试用写了 full export if you decide not to continue）。 |
| ⑤ | 错一次多贵 | 订阅本身不便宜：Bronze $4,800/年只含 5 用户（≈$80/用户/月），超出按 15 美分一个数据点，redaction 再 +1，年付预付、积分不滚存不退（C）。错一次的真实价格是「拿错证据做出的决策」，无法量化（[推断]）；可量化的最贵一次，是那条 1 星的工作区删除（B）。 |
| ⑥ | 不用它的替代 | 能换，成本在「搬历史」。有公开依据的替代只有 Looppanel（C：官方对比页自述其在跨研究检索、对话式追问、跨源证据上为 No / Limited）；上游平台自带洞察（C：它们是 Dovetail 的 connector，能力细节[推断]）；手工栈标[推断]。它的防线也写在同一页：免费迁移、历史可查、unlimited viewers（C）。 |

## 三个必答

- **值不值这个价**：护城河是真的，但不深：真正的资产是客户攒了三五年的证据库 + 组织级工作流嵌入 + 合规资质（C），这三样不好搬；但「检索 + 带引用问答」这一层两年内会被模型侧与上游平台抹平（[推断]）。
- **门槛在模型还是别处**：当前 AI 用量未公开。可用线索：credits 把每类 AI 动作都定了价（转写、翻译、分类、embedding、enrichment、redaction、Chat、Twin、Agent），并明确「查询不消耗、生成才消耗」（C），说明它已按 AI 消耗做成本核算与毛利管理（[推断]）。
- **会不会留下**：工作流嵌入：findings 直接进 Slack / Jira / Productboard / Salesforce（C），离开就要重接一遍。

## 来源

- [Dovetail 官网首页（C：定位 Customer Context Layer；40+ 来源；Indexation / Classification / Synthesis / Embedding / Enrichment / Redaction / Transcription / Translation / Diarization / OCR 十项处理；Agents 与 Digital Twins；治理含 reusable skills、granular permissions、PII redaction、audit log、token spend、kill switch；合规 SOC 2 Type II / ISO 27001 / ISO 42001 / GDPR / HIPAA add-on；客户证言 Itaú Unibanco 30hrs weekly、Okta 66% faster）](https://dovetail.com/)
- [Dovetail 定价页（C：Bronze 5 users / $4,800 per year / credits 15c each / Coming soon；Silver 与 Gold 为 org-wide，Talk to sales，Gold 30-day free trial；平台+用户+credits 三部分年付；数据不训练模型；data residency 美国/欧洲/澳洲；功能矩阵含 Chat 引用答案、Digital Twins、Dovetail MCP 连 Claude/Copilot/Codex/Cursor、External MCP connectors、Agents、Outbound 到 Linear/Jira/Figma、Content-based access control、Audit log、AI redaction、SCIM、Custom data retention、Dovetail Deploy）](https://www.dovetail.com/pricing)
- [Dovetail 帮助中心 · credits and usage（C：Platform / Users / Credits 年付预付；1 data point = 1 credit，覆盖转码与转写、说话人识别、文本抽取、翻译、摘要与分类、Channels 分组、CRM enrichment、语义索引；redaction 每条 +1；Chat / Twin / Agent 按复杂度浮动；共享池、管理员不可设个人或团队预算；有效期约一年不结转；搜索不扣；失败取消不扣；重复导入会扣；MCP 纯查询不扣；非 Dovetail 用户不能经 MCP 访问；合同期内不能降到约定以下、预缴不退；2027-01-11 旧套餐迁 Dovetail One，Professional 无 credit grant）](https://www.dovetailapp.com/help/credits-and-usage)
- [Dovetail vs Looppanel 官方对比页（C：自述 Looppanel 在 conversational querying、跨证据追问、可溯源 AI 答案、来自 research/support/sales/surveys 的证据、Channels 持续监测、AI Agents、unlimited viewer access、US/EU/APAC 驻留、企业安全与 AI 治理、迁移支持上为 No / Limited；30-day full access、no feature limits、onboarding support、full export if not continue；SmartRecruiters 证言 7 tools down to 1 / 100+ team members）](https://dovetail.com/dovetail-vs-looppanel/)
- [Product Hunt · Dovetail 评论区（B：总评论 13 条，AI 汇总 Pros 集中化洞察 3 / 转写准确 2 / 数据汇总 2 / 可搜索仓库 2，Cons 界面变化 2；本篇所有用户原话出自此页，含唯一 1 星的工作区删除）](https://www.producthunt.com/products/dovetail/reviews)
- [Product Hunt · Dovetail 产品页（未取得：抓取撞 Cloudflare 人机验证，内容不可用，本篇不引用其任何字段）](https://www.producthunt.com/products/dovetail)
- [G2 · Dovetail 评论页（未取得逐条正文：页面显示 4.2 分 / 21 条评论，明细抓取失败，本篇不据 G2 下任何结论，也未引用其评论原文）](https://www.g2.com/products/dovetail/reviews)
- [Reddit 检索（不可达：搜索结果页返回空内容，B 侧缺口如实登记，未据此下结论）](https://www.reddit.com/r/UXResearch/search/?q=dovetail)
- [Dovetail 客户页（C：客户故事与奖项墙，含 TrustRadius 与 G2 徽章；页面未给出付费客户总数）](https://dovetail.com/customers/)
- [本目录采集记录 _raw.md（C 级引用源：记录 PH 与 G2 页面被拦、官网与定价页可用的实际状态，被拦页面未作为结论来源）](032-dovetail/_raw.md（本地采集文件）)

---

Created by ranbing · 拆解100个AI+产品。
— 产品拆解 · Principal PM 分析
*（内容由AI生成，仅供参考）*
