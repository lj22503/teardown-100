---
type: 产品拆解
产品: Cortex
slug: findr-5
队列号: "031"
分类: search
系列: AI产品Sense · 第 31 篇
拆解日期: 2026-12-26
实测状态: 未实测（本篇结论不含一手体验，仅采公开材料与评论证据）
状态: 已完成
tags:
  - product-sense
  - 应用层六维
---

# 031 · Cortex

> 材料：公开页面 + 用户评论证据，**本篇未实测**。
> 框架：[[04-概念-应用层六维]]。

## 一句话结论

Cortex 卖的是「不用再切标签页」这口气——搜索框它真做出来了，但它的生与死都不在搜索框里。

早期口径很克制：agents 帮你搜 Slack 里的链接、Notion 里的评论、Gmail 里的邮件（C：PH 产品页原文）。后期官网把自己升级成「个人知识第二大脑」，加进会议录音、不限量集成与多模型（C：2026-01 存档）。41 条 PH 评论、5.0 分，几乎全部在夸同一件事：一个框替代四个 app（B）。但今天它的域名已过期，官网只剩停放页（C），本篇未找到任何停运公告。所以判它：这个需求真、产品也真，死因不在需求侧，在「这件事最后被平台自己收走了」（[推断]）。

## 应用层六维

| # | 维度 | 结论 |
|---|---|---|
| ① | 替掉哪一步 | 原来：想找一个只在 Slack 出现过的链接，得先想它在哪个 app，再进那个 app 搜，搜不到再换一个（B：用户原话「Gone are the days of toggling between Gmail, Slack, Drive…」，说明这就是他原来的动作）。它替掉的是「先判断在哪个 app」和「逐个 app 搜」这两步——按一下键、问一句，跨 app 一起搜（C：官网「No switching tabs, no guesswork」）。它没替掉的是「把内容接进来」：连接哪些 app、授权哪些权限、传哪些文件，仍然要人一个个点（C：Free 档集成受限、上传 5 次/天）。这一维 B、C 齐。 |
| ② | 脏活谁干 | 它啃掉的三件：跨应用同时检索（C）、把答案落到来源链接上（C：Pro 档明写）、顺手整理成 collection（C：Free 档即含）。甩回给人的：①连接与授权——集成数量是分档项，Free 档还限着（C），意味着「接哪几个 app」是用户自己做的取舍；②内容灌入——每天 5 次上传、单次 200 页或 20 MB（C），大批量迁移文档得自己排队；③录音之后的整理——录是自动的，但会议里的结论要变成可搜的条目，还得有人过一遍（[推断]，官网只承诺录制与检索，未提自动纪要）。这一维只有 C，没有 B：41 条评论全部正面，没有一条抱怨授权或上传（B，但为零负面样本，无法反证脏活有多脏）。 |
| ③ | 出来能不能用 | 直接可用：搜到原文 + 来源链接（C：Pro 档承诺），评论里对应的原话是「Getting search results in one place instead of digging through separate services… reduces the friction of accessing fragmented information」（B）。改一两处：搜出来的东西要变成能用的素材，得自己建 collection、自己贴进文档（C：Collections 是用户自建容器）。基本重做：它不产出交付物——不写稿、不做简报、不出结论（C：官网与定价页未承诺任何生成式交付，只有检索与录音）。结论：检索层可用，产出层完全靠人。 |
| ④ | 错了怎么兜 | 兜底方式只有一层，但这一层给得实在：每条答案带来源链接，能回到原文对账（C：Pro 档「Search apps with links to sources」）。另有两条软兜底：可换模型（Claude 3.5 / GPT 4.1 / o4 / DeepSeek R1 / Gemini 2.5，C），以及 Free 档可以先不付钱验证（C）。缺的三层：无置信度标注、无答案与原文的差异提示、无团队审批流（[推断]，C 侧页面均未见；SOC 2 Type II 只在团队档作为宣称出现，C）。这一维只有 C，没有 B 级错例——41 条评论零负面，拿不到「它答错过」的原话，所以这一段置信度有限。 |
| ⑤ | 错一次多贵 | 价格层面错得起：Free $0 先试，Pro $20/月、年付折到 $10/月，甚至 $495 买终身（C：定价页存档）。改错内容也不贵——搜索工具不改你的原始数据，最坏是搜不到（[推断]，C 侧未见任何写回应用的承诺）。真正贵的一次「错」不在订阅费，在托付：把全部个人知识接进一个第三方索引，公司一停，这个「第二大脑」就断电——今天 usefindr.com 已过期、官网只剩停放页（C），用户的索引与录音去哪了，本篇查不到任何说明（C 侧缺失）。这一维主要是 C，用户侧的实际损失无一手证据，标「无一手证据，置信度低」。 |
| ⑥ | 不用它的替代 | 换得掉，而且现在必须换——原站已不可访问（C）。同批活的可选：企业级搜索 Glean（275+ 连接器口径，C）、GoSearch（公开定价，C）、办公套件自带 Copilot / Gemini Enterprise（C）、个人向入口 Raycast / Klu / Ayraa / Notion AI（C：PH 相似产品栏与横评名单；功能细节标[推断]）。用户实际迁移的原话本篇没有（41 条评论里无人提到换工具，B，零负面也零迁移叙事），但用户自己描述的旧动作本身就是替代方案：「toggling between Gmail, Slack, Drive… each app individually」（B）。所以判：能换，迁移成本主要是重新授权连接器与重建 collection 与录音归档（[推断]）。 |

## 三个必答

- **值不值这个价**：护城河很薄：连接器是第三方给的，索引可复制，模型可替换（C：它明写用 Claude/GPT/o4/DeepSeek/Gemini）。唯一可能积起来的是「用户的个人知识存量」与「会议录音档案」，但这两样恰好也是最容易被信任问题打断的（[推断]）——现实结果是它没能守住（C：域名过期）。
- **门槛在模型还是别处**：产品内部：跨应用语义检索、答案生成与来源定位，模型可选 Claude 3.5 / GPT 4.1 / o4 / DeepSeek R1 / Gemini 2.5（C：定价页）；语音侧做会议录音与转写（C：Now, records your meetings too）。
- **会不会留下**：索引沉淀：连的 app 越多、上传的文档越多，换工具的迁移成本越高（C：Free 档上传与集成受限、Pro 档不限量，说明集成广度就是价值刻度）。

## 来源

- [Product Hunt · Cortex 产品页存档（C：产品名 Cortex；发布日期 2024-01-15；结构化评分 ratingCount 41 / ratingValue 5.0；产品描述原文「From important links in slack to comments in notion to emails in Gmail, information is scattered across multiple places… your agents can now search links, documents, and scattered information across all your apps workplace knowledge」；makers 含 Pratham Garg、Prakhar Tripathi、Nishkarsh Srivastava；外链 usefindr.com 与 usecortex.ai）](https://web.archive.org/web/20261221150355/https://www.producthunt.com/products/findr-5)
- [Product Hunt · Cortex 评论区（B：本次抓到 41 条总评论中的最新 8 条，全部正面；AI 汇总 Pros 计数 productivity boost 22、cross-app search 20、AI integration 9、universal search 7、fast performance 6、reliable search 6、good UI 3；1 星与 2 星为 0 条——本文所引全部用户原话出自此处）](https://www.producthunt.com/products/findr-5/reviews)
- [Findr 官网首页存档（C：标题「AI Second Brain for Personal Knowledge Management」；首屏「AI workspace built for knowledge work, capturing ideas, and research」「One place to organise, search, and utilise everything across apps, docs, links, notes, and bookmarks. Now, records your meetings too.」「Everything you know, always within reach」「Just press a key. Instantly ask AI what you want and it responds with exactly what you need. No switching tabs, no guesswork.」）](https://web.archive.org/web/20260125024511/https://www.usefindr.com/)
- [Findr 官网定价区存档（C：Free $0 free forever，含 Limited app integrations、5 file uploads/day、200 pages or 20 MB per upload、capture unlimited links/blogs/articles/bookmarks/memories、smart search filters、collections、optimised Findr AI model；Pro $20/月或年付 $10/月，含 unlimited audio & meeting recordings、unlimited app integrations、search apps with links to sources、Claude 3.5 / GPT 4.1 / o4 / DeepSeek R1 / Gemini 2.5；$30/月或年付 $18/月档含 collaborative editing and chat、SOC 2 Type II、CSM、SLAs and API add-ons；另有 $495 pay once, use forever）](https://web.archive.org/web/20260125024511/https://www.usefindr.com/)
- [usefindr.com 现状探测（C：2026-12-26 探测，HTTP 200 返回 Hostinger 停放页「Your domain is expired… Website content is unavailable due to the fact that domain has expired」；HTTPS 握手失败 ERR_SSL_PROTOCOL_ERROR；A 记录 2.57.91.92——本篇终局判断的凭据）](http://usefindr.com/)
- [usecortex.ai 现状探测（C：2026-12-26 探测，页面标题与正文均为「HydraDB: Knowledge graphs for AI agents」，全页 0 次提及 Findr / Cortex / 其三位 maker——PH 页外链今天指向的是另一个产品）](https://usecortex.ai/)
- [G2 · Findr / Cortex 评论页（未取得有效数据：抓取返回为空，本篇不据 G2 下任何结论，也未引用其任何评分或评论原文）](https://www.g2.com/products/findr-5/reviews)
- [AI 企业搜索横评（GoSearch 官方 FAQ 页，C→用于竞品地图口径：2026 年该格分三类——专职搜索 GoSearch / Glean（Glean 称 275+ 连接器、quote-only）、套件自带 Microsoft 365 Copilot / Google Gemini Enterprise / Atlassian Rovo / Notion AI、知识管理平台 Guru / Coveo）](https://www.gosearch.ai/faqs?p=167)
- [Product Hunt 相似产品栏（C：与 Cortex 同页出现的同类产品含 klu-2、gosearch、ayraa、sense-11、ocular-ai、raycast、granola——用于竞品名单，功能细节未逐个核到官网，标[推断]）](https://web.archive.org/web/20261221150355/https://www.producthunt.com/products/findr-5)
- [本目录采集记录（C：_raw.md 记载 PH 页面初次抓取撞 Cloudflare 安全验证、usefindr.com 与 /pricing 直连因 SSL 协议错误失败，故本篇官网证据全部取自 Wayback 存档；采集失败点如实登记，不作为结论来源）](——（本地 _raw.md）)

---

Created by ranbing · 拆解100个AI+产品。
— 产品拆解 · Principal PM 分析
*（内容由AI生成，仅供参考）*
