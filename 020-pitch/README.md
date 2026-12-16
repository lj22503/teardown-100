---
type: 产品拆解
产品: Pitch
slug: pitch
队列号: "020"
分类: ai-presentation-software
系列: AI产品Sense · 第 20 篇
拆解日期: 2026-12-10
实测状态: 未实测（本篇结论不含一手体验，仅采公开材料与评论证据）
状态: 已完成
tags:
  - product-sense
  - 应用层六维
---

# 020 · Pitch

> 材料：公开页面 + 用户评论证据，**本篇未实测**。
> 框架：[[04-概念-应用层六维]]。

## 一句话结论

它卖的不是 AI 生成，是「团队一起把 deck 做到能交出去」的合规与可追踪。

六维里最能打的是 ①②：把「几个人改同一份 deck、每页不掉品牌」这件脏活啃掉了（品牌库 + teamspace + 评论与状态 + 链接追踪）。③④⑤开始漏：AI 出的版式越来越像，得人改；PPTX 进出两头掉东西（动画、视频、自定义字体）；删除是 Delete forever，回收站只留 10 天，版本历史 Pro 只保 30 天。所以它不是「AI 帮你做 PPT」的答案，是「AI 时代还愿意做精细控制的那批团队」的收费位。

## 应用层六维

| # | 维度 | 结论 |
|---|---|---|
| ① | 替掉哪一步 | 替掉的是「把脑子里的结构排成页」这一段。原来：打开 PowerPoint/Keynote/Google Slides，从空白或旧模板起手，调版式、对齐、字号，一个人做 3-8 小时；现在：prompt 或从 Claude/ChatGPT 经 MCP 出草稿，落回可编辑 slide，精细处再手调。官方口径是「平均每周省 5 小时以上」，未披露样本。【证据：C（官方） + B（GetApp 原话：Working in Keynote, PowerPoint, or Google Slides, eventually turned into time eating pain；Software Finder 原话：spending too much time trying to get creative rather than focusing on topic）】 |
| ② | 脏活谁干 | 啃掉的是「排版 + 协作收敛 + 交付」，甩回来的脏活有四项：① 品牌库要自己建（上传自定义字体、模板、已批媒体），否则护栏不存在；② 存量 PPTX 要先转 16:9 再导入，导入后黄色占位块要逐页手动替换；③ MCP/API 要自己按 setup guide 配，外部 AI 才能写进来；④ 交付前要自己确认导出格式（PPTX 从 Plus 起、动画与视频不跟着走）。【证据：C（帮助中心与定价） + B（原话：My company's primary font isn't available / PPTX import leaves placeholders）】 |
| ③ | 出来能不能用 | 100% 浏览器，无离线；网络差或高峰时「慢」是被反复提到的（B：加载慢、要每天重装）。跨端：浏览器 + 移动查看为主，重度编辑在桌面浏览器。部署形态是 SaaS，重协作、重权限的团队要 SSO/SCIM 得走 Enterprise（30 席起）。它不解决「在客户会议室里没网怎么办」这个问题。【证据：B（多条低分评论） + C（Enterprise 才给 SAML SSO/SCIM）】 |
| ④ | 错了怎么兜 | （1）替换文档：它取代的不是「设计」，是「做文件 + 发文件」这一整套动作，包括版本对齐、评论收敛、交付追踪。（2）动作变了：从「改完另存为 v7_final」变成「同一份链接，谁改的看历史」。（3）新动作被造出来：看谁打开、在哪页停留、按数据自动出 QBR。（4）没变的是人：最后一页的字、数字、口径，仍然要人负责——它不替你判断内容对不对。【证据：C + D】 |
| ⑤ | 错一次多贵 | 结算单位是「deck × 访问 × 保真」：免费层 500 credits 一次性不续，超额 $0.004/条；PPTX 导出与自定义字体从 Plus（€10/席/月，仅 1 席）起；可追踪的高级链接与 pitch room 从 Team（€15/席/月）起；无限与 API 批量在 Business（€20/席/月）。结果的不确定性全部转给用户：导入后的占位块要多花多少时间、导出的保真缺口要返工多久，都得自己承担。裸价看着便宜，真实成本是「返工 + 升档」。【证据：C（定价页 + FAQ + 帮助中心）+ 第三方比价页口径】 |
| ⑥ | 不用它的替代 | 结构上是「AI 生成器 + 编辑器 + 协作 + 交付分析」四合一，但比例失衡：生成器那半边是行业里最弱的一段，编辑器与协作那半边是最强的。判断：它是被 AI 这一轮逼着往「agentic」改定位的老牌协作编辑器，而不是从模型长出来的新产品。它自己也知道——所以卖点写的是 Create slides that win，不是 fastest AI generator。【证据：C + D】 |

## 三个必答

- **值不值这个价**：谈不上深护城河。它的壁垒是编辑器引擎 + 团队资产，都在「一年到两年可被追上」的范围；真正的分发（AI 入口、文件格式、会议/CRM 软件）全不在它手里。
- **门槛在模型还是别处**：AI 在它这里的用法很克制：生成可编辑的整份 deck、按品牌改写、按摘要出要点、通过 MCP 从外部 AI 接进来。所有产物都落回 slide，不给你一张图，也不替你做决定。这个设计说明它把 AI 当「起稿工」而不是「作者」——这也解释了为什么它不会被 AI 直接淘汰：AI 越强，起稿越便宜，精修与交付的那一段反而更值钱。【C + D】
- **会不会留下**：存量 deck 与已发出的 pitch room 链接：换工具，链接就断。

## 来源

- [Pitch 官网首页（The agentic presentation platform、Create slides that win、4M+ teams、客户 logo、工具包、MCP/API）](https://pitch.com/)
- [Pitch 定价页（Free/Plus/Team/Business/Enterprise、credits、超额 $0.004）](https://pitch.com/pricing)
- [Pitch vs Gamma 对比页](https://pitch.com/pitch-vs-gamma)
- [Pitch vs PowerPoint 对比页](https://pitch.com/pitch-vs-powerpoint)
- [Pitch 帮助中心（删除不可撤销、回收站 10 天、版本历史保留期）](https://help.pitch.com/)
- [G2 Pitch 评论页（4.8/5、416 条；正文本次未取到）](https://www.g2.com/products/pitch/reviews)
- [Product Hunt Pitch 评论页（本次被验证拦住）](https://www.producthunt.com/products/pitch/reviews)
- [Software Advice 用户评论（Mark R. 2 星原话、Alessandra I. 原话）](https://www.softwareadvice.com/presentation/pitch-profile/reviews/)
- [GetApp 用户评论（Eliška 原话、Anthony 去标识诉求）](https://www.getapp.com/collaboration-software/a/pitch/reviews/)
- [Software Finder 用户评论（Abid Emre K. 原话、字体与视频限制）](https://softwarefinder.com/presentation-software/pitch)
- [裁员与转型记录（2024-01 约 80 人、CEO 更替、转 bootstrapping）](https://layoffs.nl/)
- [Trustpilot Pitch 页面（第三方口径 2.6/5、客服慢）](https://www.trustpilot.com/review/pitch.com)

---

Created by ranbing · 拆解100个AI+产品。
— 产品拆解 · Principal PM 分析
