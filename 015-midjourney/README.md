---
type: 产品拆解
产品: Midjourney
slug: midjourney
队列号: "015"
分类: ai-generative-media
系列: AI产品Sense · 第 15 篇
拆解日期: 2026-12-04
实测状态: 未实测（本篇结论不含一手体验，仅采公开材料与评论证据）
状态: 已完成
tags:
  - product-sense
  - 应用层六维
---

# 015 · Midjourney

> 材料：公开页面 + 用户评论证据，**本篇未实测**。
> 框架：[[04-概念-应用层六维]]。

## 一句话结论

它把「审美判断」外包给用户、把「可复用的风格」做成资产，再按 GPU 小时卖订阅；护城河在审美模型与社区反馈池，不在工作流。

拔电测试判为原生：拿走生成模型，剩下只有订阅页和画廊。它的 AI 不是「辅助」而是全部产出，所以六维里最脆的是第③条——图好看，但精确控制（只改局部、保住构图）要靠人反复重试。用户原话给了两个极端：有人 15 分钟拿到一整套「值 $100-200」的 logo 方案；也有人 10 天只定稿 3 张插画。

## 应用层六维

| # | 维度 | 结论 |
|---|---|---|
| ① | 替掉哪一步 | 替掉的是「找人画一张」这一段：外包 logo 按 PH 用户自己的估价是 $100-200+，他用约 15 分钟拿到了 a catalog of business card/storefront worthy logos；换成订阅价，最低 $10/月、生产力档 $30/月。原来是人天级 + 数百美元，现在是分钟级 + 月费。锋利的边界也很清楚：替得掉「要好看」，替不掉「要精确」——G2 有人接视频项目只做 simple artistic adjustments，10 天只定稿 3 张。 |
| ② | 脏活谁干 | 它啃掉三件：出图、风格统一（Personalization & references 四档全含）、图转视频。甩回给用户两件：① 挑图——一次四张，人眼判定，产品不给理由；② 提示词与参数——版本、比例、风格引用要人自己学，Discord 入口更被 G2 直接列为 hassle 与 learning curve。这两件事就是这个品类的真门槛：甩回的不是脏活，是审美判断本身，它没打算替你做。 |
| ③ | 出来能不能用 | 分三档看：情绪图、氛围图、概念草图——直接用（PH：outputs that look designed, not just generated）；社媒图与简单品牌视觉——改一两处，主要要放大与修手（G2：it is important to pay close attention to details such as number of fingers）；需要精确构图、只改局部、图上带字的商业交付——基本重做（G2：couldn't even keep the basic composition、doesn't allow to rebrief to modify only specific areas）。 |
| ④ | 错了怎么兜 | 兜底方式是「人工复核」，而且是把复核完全交给用户：一次给 4 个候选让你挑、可放大可变体、可用写作指令再改。它没有可核对的来源（生成内容无出处），没有规则校验，也没有置信度标注。对「好看不好看」这个目标够用，对「对不对」这个目标等于什么都不兜。 |
| ⑤ | 错一次多贵 | 钱上错得起，时间上错不起。单张图废了就是几秒额度（Fast hours 按小时计，废图不按张扣），重来成本低；但订阅层面错不起——PH 多条 1 星称取消后仍被扣款，G2 提到退款被 20-minute GPU rule 挡住，意味着「买错一档」的钱基本不可逆。交付层面则是时间不可逆：10 天才 3 张的案例里，损失的是工期。 |
| ⑥ | 不用它的替代 | 换得掉，但要接受降级或加门槛。G2 用户直接点名 Nano Banana（not as smart as Nano Banana，同时也说它更快更好登入），也有人用 Discord 之外的替代；在意商用与文字准确的会去 Adobe Firefly / Ideogram，在意可控与本地部署的会去 Stable Diffusion / Flux（ControlNet、LoRA），已经在 ChatGPT 里的人用 GPT Image 就够。换不掉的是这套审美偏好本身——别家能改得更准，但不容易一眼更像。 |

## 三个必答

- **值不值这个价**：中偏强（我的评分 7/10，不是测量）：审美模型与社区偏好是真资产，四档定价透明且换算成产出；但可控性与无免费档是两处结构性缺口。
- **门槛在模型还是别处**：门槛不在模型能力，在审美数据与社区反馈。60 人、self-funded 的实验室把资源全投在「更好看」这一件事上（官网自述 building the most beautiful AI models in the world），十年 Discord 社区又持续产出偏好信号；这套东西不是算力能买的。反过来，它缺的（精确编辑、可控生成）恰恰是工程问题，对手可以用产品补——所以它的护城河是审美，不是技
- **会不会留下**：历史图库在它这里：一个项目出一批图，素材散落在账号里，迁移成本是「找图」而不是「换工具」。

## 来源

- [官网首页（自述「a community-funded research lab of 60 people」、TBA 项目与 imagination/beauty 等项目主题；本期采集器抓取）](https://www.midjourney.com/home)
- [定价页（Basic $10 / Standard $30 / Pro $60 / Mega $120，年付省 20%；Fast hours 3.3/15/30/60；图与视频条数换算；V8.2 口径；本期采集器抓取）](https://www.midjourney.com/pricing)
- [定价页 FAQ（What is an image job / Fast hours / Relax mode / Stealth mode / commercial use / cancel 等条目）](https://www.midjourney.com/pricing)
- [Explore 公共画廊（官方 Ideas & discovery 入口，四档全含；作为分发与展示面参照，本次未逐条抓取）](https://www.midjourney.com/explore)
- [Discord 官方社区入口（官网指明的支持与社区渠道，G2 差评集中提到其命令学习曲线）](https://discord.gg/midjourney)
- [Product Hunt 产品页（本期采集失败：page.goto failed net::ERR_NETWORK_CHANGED，仅作队列定位）](https://www.producthunt.com/products/midjourney)
- [Product Hunt 评论页（81 条评论，正负面原话均取自此处）](https://www.producthunt.com/products/midjourney/reviews)
- [G2 评论页（按 Lowest Rated 抓取，差评原话取自此处）](https://www.g2.com/products/midjourney/reviews)
- [G2 产品页（作为评分与功能概述的参照，本次未取到总分，故不引用分数）](https://www.g2.com/products/midjourney)
- [Nano Banana / Gemini 图像（G2 差评直接点名的对照对象）](https://gemini.google/overview/image-generation/)
- [Stable Diffusion / ComfyUI（可控生成一侧的对照：ControlNet、LoRA）](https://github.com/comfyanonymous/ComfyUI)
- [Adobe Firefly（商用授权一侧的对照）](https://www.adobe.com/products/firefly.html)
- [Ideogram（图上文字一侧的对照）](https://ideogram.ai)

---

Created by ranbing · 拆解100个AI+产品。
— 产品拆解 · Principal PM 分析
