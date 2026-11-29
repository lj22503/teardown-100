---
type: 产品拆解
产品: Taskade
slug: taskade
队列号: "014"
分类: no-code-ai-agent-builder
系列: AI产品Sense · 第 14 篇
拆解日期: 2026-11-26
实测状态: 未实测（本篇结论不含一手体验，仅采公开材料与评论证据）
状态: 已完成
tags:
  - product-sense
  - 应用层六维
---

# 014 · Taskade

> 材料：公开页面 + 用户评论证据，**本篇未实测**。
> 框架：[[04-概念-应用层六维]]。

## 一句话结论

它把「一个工作区」拆成四层同构（数据/智能/执行/界面），再用四种封装（项目/agent/自动化/app）把同一份对象图卖四遍；护城河不在模板数量，在「结果回流成记忆」这条环。

拔电测试判为原生：拿走 agents、automations 与 Genesis 一句话建站，剩下的是一张任务表加十种视图，价值掉一半——因为它卖的就是「不用写代码也有一个 app」。但要看清楚它的 AI 是什么：不是模型能力，是「任务到模型的路由」（TSK 阶梯）加上把业务流程塞进可控容器的工程能力。这也解释了它为什么敢同时卖模板、卖 agent、卖 app——它们本来就是同一份数据的不同壳。

## 应用层六维

| # | 维度 | 结论 |
|---|---|---|
| ① | 替掉哪一步 | 替掉的是「找人做一个小系统」这一段：原来要买一套 SaaS 或找开发（周级），现在一句话生成 + 模板改（分钟到小时级）。成本从「开发与采购」变成「订阅 + credits」（$0 起）。这是它最锋利的地方，也是它最容易被打断的地方——因为上游模型一旦直接产出 app，这段差价就没了。 |
| ② | 脏活谁干 | 它啃掉数据存储、视图、判断（agent）、执行（automation）与界面（Genesis）五件事；甩回的是「设计判断」：一句话能生成 app，但业务该怎么跑、字段该怎么设、谁能看什么，仍然要人定。它把工程的活接走了，把产品的活留下了。 |
| ③ | 出来能不能用 | 能用，但要人改一轮：App Kit 是「改一改」的起点，不是终稿；生成的 app 在真实业务里通常要调字段、权限与流程。本期未实测，此判断只据官方文档与 App Kit 的配方结构（如 Invoice Generator Pro = 3 projects + 1 agent + 3 automations）。 |
| ④ | 错了怎么兜 | 兜底设计得比同类好：agent 工具可设「需人工批准」，自动化有 Approval step，EVE 会请求批准；但「一句话生成的 app」本身没有公开的失败率或回滚说明——这一层兜底仍是空白。 |
| ⑤ | 错一次多贵 | 大体可逆：.tsk 导出、GitHub 导出、版本历史（Free 7 天 / Pro 1 年 / Business 5 年）都给了退路。不可逆的是「把客户拉进你的 app」：一旦客户在门户里提交了数据，换工具就等于迁客户。 |
| ⑥ | 不用它的替代 | 个人换得掉（Notion 模板 + Zapier 能拼出七八成），团队换不掉：数据、agent 记忆、自动化接线、已发布 app 的终端用户，四样都在它这里。所以它的留存来自「资产在这里」，而不是「功能更好」。 |

## 三个必答

- **值不值这个价**：护城河是「中」：强在四层同构与分发规模（28,602 页 + 6,135 个 UGC app + 完整的 GEO 层），弱在每一层都能被更专注的对手单点击穿（数据模型不如 Airtable、自动化连接器不如 Zapier、界面不如 Bubble、品牌不如 Notion）。它真正的资产是那条 Living Loop 与创作者侧的资产市场——如果 App Kit 真能让人赚到钱，它就从「工具」变成「市场」，那是唯一别人抄不快的部分。
- **门槛在模型还是别处**：<strong>AI 构建过程</strong>：它的 AI 不是「加了一个助手」，是把工作区按四层重写，再让 AI 长在每一层上。① 层（官方 Workspace DNA）：Memory = Projects 存数据；Intelligence = AI Agents 做判断；Execution = Automations 跨 100+ 集成执行；Interface = Genesis App 当
- **会不会留下**：自动化一旦跑起来就是流程的一部分：100+ 集成、webhook、审批步，替换等于重新接线并重新验证。

## 来源

- [官方 llms.txt（Workspace DNA / Living Loop 定义、六档定价与额度、How to Cite Taskade；2026-11-18 更新）](https://www.taskade.com/llms.txt)
- [官方 SKILL.md（The user is usually a business owner, not a developer；连接方式与工具清单）](https://www.taskade.com/SKILL.md)
- [定价页（Free / Starter / Pro / Business / Max / Enterprise 与功能矩阵）](https://www.taskade.com/pricing)
- [Genesis 建 app 入口（一句话生成 live app）](https://www.taskade.com/create)
- [Agents（agent 模板库与角色）](https://www.taskade.com/agents)
- [Automate（自动化配方库）](https://www.taskade.com/automate)
- [App Factory / App Kits（社区成品，可克隆，72 个分类）](https://www.taskade.com/apps)
- [Integrations（173 个连接器，6 类）](https://www.taskade.com/integrations)
- [Hosted MCP（OAuth 2.0 + PKCE）](https://www.taskade.com/mcp)
- [robots.txt（ai-train=yes, search=yes, ai-input=yes 的 Content-Signal 声明）](https://www.taskade.com/robots.txt)
- [sitemap 索引（17 个子 sitemap，合计 28,602 条 URL）](https://www.taskade.com/sitemap.xml)
- [自动化触发文档（Taskade 内部 / 外部 app / 时间 / 入站四类）](https://www.taskade.com/learn/automation/triggers)
- [Agent 工具文档（Research / Documents / AI / Workspace / External apps / Custom，可设人工批准）](https://www.taskade.com/learn/agents/agent-tools)
- [持久记忆文档（记忆存成 Project，可浏览可编辑可 fork）](https://www.taskade.com/learn/agents/knowledge)
- [克隆与邀请赚 credits（Earn Credits When Others Clone / Inviting Friends）](https://www.taskade.com/learn/account/clone-creator-credits)
- [出售 App Kit（Let others clone；Earnings 提现）](https://www.taskade.com/learn/genesis/sell-app-kits)
- [Publish 与自定义域名（*.taskade.app / 自有域名 + SSL）](https://www.taskade.com/learn/genesis/publishing)
- [App Users / GenesisAuth（独立于 Taskade 账号的终端用户体系）](https://www.taskade.com/learn/genesis/app-users)
- [TSK 模型阶梯（Auto / Instant / Standard / Thinking / Reasoning）](https://www.taskade.com/learn/agents/thinking-modes)
- [About（2017 成立、YC S19、2022 Taskade AI、2024 Workspace DNA、2025 Genesis、2026 80 releases）](https://www.taskade.com/about)

---

Created by ranbing · 拆解100个AI+产品。
— 产品拆解 · Principal PM 分析
