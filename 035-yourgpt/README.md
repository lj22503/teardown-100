---
type: 产品拆解
产品: YourGPT
slug: yourgpt
队列号: "035"
分类: ai-chatbots
系列: AI产品Sense · 第 35 篇
拆解日期: 2026-12-27
实测状态: 未实测（本篇结论不含一手体验，仅采公开材料与评论证据）
状态: 已完成
tags:
  - product-sense
  - 应用层六维
---

# 035 · YourGPT

> 材料：公开页面 + 用户评论证据，**本篇未实测**。
> 框架：[[04-概念-应用层六维]]。

## 一句话结论

它把「做一个客服 bot」从工程活变成配置活；争议全在知识训不训得进去、答案敢不敢放手。

门槛被它从写代码挪到了接渠道与灌知识：一段 widget 代码贴上去就能上线，WhatsApp / Instagram / Telegram / Slack / 电话共用同一套知识（C）。但用户原话最集中的两类问题不是界面，而是「信息量大就训不进去、答案会编」（B）与「要它答得准，得先把全部知识喂进去，setup 是要花时间的」（B）。六维看下来：它省掉的是接入与工程，没省掉知识治理，兜底靠流程约束加人工复核——所以它是一个能撑门面的客服，不是一个能自己担责的客服。

## 应用层六维

| # | 维度 | 结论 |
|---|---|---|
| ① | 替掉哪一步 | 替掉「人工回重复问题 + 手工搭 FAQ + 逐个渠道接 bot」这一串。C：官网称可解决最多 90% 的重复提问，知识可多源接入，上线是贴一段 widget；B：G2 用户原话「大约 90% 的客户问题已被解决，我们团队很少介入」，PH 用户原话「we have saved a lot of labor costs with it」「freed up my hands」。原来这些活是客服人力与 24 小时轮值，本篇没有一手计时，不写节省分钟数（A 缺位）。 |
| ② | 脏活谁干 | 它啃掉三件：接渠道（widget / WhatsApp / Instagram / Telegram / Slack / 电话，C）、多源知识导入（网站、PDF、Notion、Google Drive、YouTube，C）、模型选择与切换（C）。甩回给你三件：知识治理（B：信息量大训不进去，「even it can't trained on their knowledge feature」）、重训的触发（C：默认要在面板手动点 ReIndex）、上线前的流程设计与测试（C：Studio 要自己搭 flow；B：「the set up does take some time」）。判断：甩回来的正是这个品类的真门槛——知识，不是模型（[推断]）。 |
| ③ | 出来能不能用 | 直接用：标准 FAQ 型问答与渠道接入（B：「easy to use interface and very quick to implement for Crisp」；B：5 分钟内建好 bot）。改一两处：人设、语气与限制（C：Persona / Restrictions / Guardrails）。基本重做：需要专业口径与精确答案的场景（B：「I cannot fully customize answers for specific professional needs」；B：「Sometimes replies were irrelevant or made up」）。导出能力未取得公开文档，本篇不评。 |
| ④ | 错了怎么兜 | 以「规则约束 + 人工复核」为主：Studio 流程限定走向、Persona Restrictions 限定可说范围、可设 human-in-the-loop 转人工（C：官网 FAQ 与站内 flow / debug 文章）。内容层没有自动校验：答案编了，系统不拦（B：「Sometimes replies were irrelevant or made up」）。答案虽基于知识切片，但页面未见默认的来源引用展示（[推断]，依据官网演示区未展示 citation）。→ 兜法：规则校验 + 人工复核，缺「可核对来源」这一层。 |
| ⑤ | 错一次多贵 | 分两半。配置错便宜：知识可以重灌、流程可以改、可以再点 ReIndex（C）。答错给客户很贵：那句话已经发出去，收回只能靠人解释（B：用户抱怨回答不相关或凭空编造；C：官网无撤回已发消息的机制说明，不可逆部分属 [推断]）。结论：内部测试阶段错得起，对客场景错不起。 |
| ⑥ | 不用它的替代 | 换得掉：官网自己就把 Intercom、Chatbase、Botpress、Zendesk、Voiceflow、Tidio 列成对比对象（C），PH 相似产品里还有 Fin、Moveo.AI、CoPilot.Live（C）。换的成本不在钱（$39 起），在重灌知识、重搭 Studio 流程、重接渠道账号（[推断]，依据其知识源与渠道深度）。个人或小团队换一次一天，多客户代理换一次一个项目周期（[推断]）。 |

## 三个必答

- **值不值这个价**：半个护城河：多源知识与多渠道绑定是真迁移成本（C）；但「喂文档出 bot」这一层正被平台自带 agent 慢慢免费化（[推断]）。
- **门槛在模型还是别处**：模型用在四处：知识检索与作答、流程中的意图判断（Studio）、工具调用（Stripe / Google Calendar / Zendesk / Salesforce）、多语言（100+ 语言，C）。模型可换供应商，价格按 credits 倍率折算（C）。
- **会不会留下**：渠道绑定：WhatsApp / Instagram / Telegram 的接入配置是资产（C：官网 integrations）

## 来源

- [YourGPT 官网首页（C：定位 The AI Agent platform that takes real action；resolve up to 90% of your repeated queries；live in minutes；Trusted by 10,000+ teams；知识源 Website / Documents / Notion / Google Drive / YouTube / FAQs；100+ 语言；Agent Tools（Stripe、Google Calendar、Zendesk、Salesforce、Slack）；Persona / Restrictions / Guardrails；模型可换 OpenAI / Anthropic / Google / xAI / DeepSeek；SOC 2 Type II、GDPR、ISO 27001、No training on user data、Data Isolation、SSO；vs OTHERS 的 50% 对照）](https://yourgpt.ai/)
- [YourGPT 定价页（C：Essential $59 / Professional $129 / Advanced $499 月付，年付 $39 / $79 / $349；chatbots 2 / 5 / 10；webpages 200 / 500 / 2000；documents 20 / 100 / 500；AI credits 10M / 30M / 100M；members 3 / 5 / 20；credits 倍率 GPT-3.5 1x、GPT-4o-mini 0.5x、GPT-4o 5x、GPT-4 Turbo 10x、GPT-4 20x；重训需手动点 ReIndex；50% / 70% / 100% 提醒与加量包；页脚 Compare：Intercom / Chatbase / Botpress / Zendesk / Voiceflow / Tidio）](https://yourgpt.ai/pricing)
- [Product Hunt 产品页（C：4.9 分 / 30 条评论 / 1.2K followers；8 次发布含 YourGPT 2.0（2025-11-17）、Copilot Builder（2025-08-04）、Phone Call（2024-12-03）、Chatbot Studio（2024-02-29）、LLM Spark（2023-11-21）；Runner Up · AI Infra Product of the Year；Similar Products：Fin、CoPilot.Live、Moveo.AI、Thunai、Duvi；MCP server mcp.yourgpt.ai/sse）](https://www.producthunt.com/products/yourgpt)
- [Product Hunt 评论区（B：30 条评论，Pros 计数为 excellent customer support 13、24/7 availability 7、crisp integration 7、multilingual 4、customizable GPT models 4；2 星原话「one of the worse train knowledge feature… can't deliver precise information without hallucinate」；好评原话「saved a lot of labor costs」「build-out a pilot quickly and confidently」）](https://www.producthunt.com/products/yourgpt/reviews)
- [G2 用户评论（B：4.7 分 / 29 条，5 星 75%、4 星 24%；原话含「Sometimes replies were irrelevant or made up」「doesn't have strong security features like MFA」「cannot fully customize answers for specific professional needs」「approximately 90% of our customer queries have been resolved」「the set up does take some time」「cost of premium is very high」「created a chat bot in just less then 5mins」「pricing is a little high… twilo or studio would be good on the starter plan」）](https://www.g2.com/products/yourgpt/reviews)
- [YourGPT 站内帮助文章（C：定价页与官网 AI 助手面板列出的条目——How to use Intents in Chatbot Studio、Flow: Scenarios / Blocks / Steps & Connections、How to capture and store a user's response、How to Debug Flows and View Execution Logs）](https://yourgpt.ai/)
- [Intercom Fin 官网（对照：官网 Compare 页点名的对手，客服系统自带 agent 的代表）](https://www.intercom.com/fin)
- [Chatbase 官网（对照：同类「喂文档出 bot」的轻量对手）](https://www.chatbase.co/)
- [Botpress 官网（对照：偏开发者的流程编排平台）](https://botpress.com/)
- [Voiceflow 官网（对照：设计协作型流程工具）](https://www.voiceflow.com/)
- [Zendesk 官网（对照：官网 Compare 页点名的客服系统，自带 AI 是上游威胁）](https://www.zendesk.com/)

---

Created by ranbing · 拆解100个AI+产品。
— 产品拆解 · Principal PM 分析
*（内容由AI生成，仅供参考）*
