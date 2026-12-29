# 拆解 100 个 AI+产品

> 每天拆一个 AI 产品：**可核实的事实 + 一手实测 + 明确标注的判断**。
> 不给假精度，不把推断说成事实。

**进度：37 / 100（37%）**

---

## 进度墙

✅ = 已出报告 · 🟡 = 素材齐了待出报告 · ⏸ = 主动跳过 · ⬜ = 在队列里

|  |  |  |  |  |  |  |  |  |  |
|---|---|---|---|---|---|---|---|---|---|
| ✅ [Notion](001-notion/) | ✅ [Obsidian](002-obsidian/) | ✅ [Capacities](003-capacities/) | ✅ [Reflect](004-reflect-notes/) | ✅ [HyNote AI](005-hynote-ai/) | ✅ [Claude by Anthropic](006-claude/) | ✅ [Framer](007-framer/) | 🟡 Cursor | ✅ [Figma](009-figma/) | ✅ [Fathom](010-fathom/) |
| ✅ [ElevenLabs](011-elevenlabs/) | ✅ [Gamma](012-gamma-3/) | ✅ [Slack](013-slack/) | ✅ [Taskade](014-taskade/) | ✅ [Midjourney](015-midjourney/) | ✅ [Relay.app](016-relay-app/) | ✅ [Gmail](017-gmail/) | ✅ [JetBrains](018-jetbrains/) | ✅ [Final Round AI](019-final-round-ai/) | ✅ [Pitch](020-pitch/) |
| ✅ [Canva](021-canva/) | ✅ [Softr](022-softr/) | ✅ [AI Image Upscaler by Upscale.media](023-ai-image-upscaler-by-upscale-media/) | ✅ [Spline](024-spline/) | ✅ [Linear](025-linear/) | ✅ [v0 by Vercel](026-v0/) | ✅ [Groq Chat](027-groq-chat/) | ✅ [Microsoft Designer](028-microsoft-designer/) | ✅ [Google Chrome](029-google-chrome/) | ✅ [Writesonic](030-writesonic-2/) |
| ✅ [Cortex](031-findr-5/) | ✅ [Dovetail](032-dovetail/) | ✅ [Resend](033-resend/) | ✅ [Fireflies.ai 👔](034-fireflies-ai/) | ✅ [YourGPT](035-yourgpt/) | ✅ [YouWare](036-youware/) | ✅ [Arc](037-arc-browser/) | ✅ [Supademo](038-supademo/) | ⬜ Vapi | ⬜ Typeahead |
| ⬜ Screen Studio | ⬜ Movie Deep Search by AI Keytalk | ⬜ Meshy | ⬜ PitchLeague.ai | ⬜ Jira | ⬜ Podwise AI | ⬜ exa.ai | ⬜ Wordware | ⬜ Raycast | ⬜ Suno.ai |
| ⬜ Daily.co | ⬜ Rupt | ⬜ Loom | ⬜ Genie AI | ⬜ Fellow.ai | ⬜ Causo | ⬜ HubSpot | ⬜ Wondercraft | ⬜ Mubert | ⬜ Merlin - ChatGPT powered chrome extension (Cmd+M) |
| ⬜ lemlist | ⬜ FISKL AI Accounting | ⬜ Heyday | ⬜ Markopolo AI | ⬜ Magic Patterns | ⬜ Kiro | ⬜ Veltrix AI | ⬜ Hex | ⬜ Zeko AI | ⬜ Scoutflo |
| ⬜ Augment Code | ⬜ Grok AI assistant | ⬜ Draftboard | ⬜ Circleback | ⬜ Ween.ai | ⬜ Stable Diffusion XL | ⬜ Vivago | ⬜ Camel AGI | ⬜ Receiptor AI | ⬜ Peony |
| ⬜ Instruct | ⬜ Zawa (formerly X-Design) | ⬜ Fortune | ⬜ Android Studio Panda 4 | ⬜ Ragie | ⬜ Told | ⬜ ReplyMind | ⬜ AI Lawyer | ⬜ Podsqueeze | ⬜ Play |
| ⬜ Cedric AI | ⬜ Leonardo AI | ⬜ PostgresML | ⬜ Bob's Workshop | ⬜ Pensieve AI | ⬜ Splash Pro | ⬜ stagecaptions.io | ⬜ Artlist | ⬜ The Drive AI | ⬜ Data Explorer |

---

## 每篇怎么看

| 文件 | 内容 |
|---|---|
| `teardown-zh.html` | 中英双语产品拆解报告（15 段：快照 / JTBD / 核心循环 / 架构 / 手艺 / 体验 / 商业模式 / 竞品 / 增长 / AI 就绪度 / 指标 / 摩擦 / 风险 / 机会 / 终局） |
| `teardown-en.html` | 英文版 |
| `README.md` | 拆解卡：8 维度 + 9 字段 + 用户评论证据 |
| `实测.md` | 体验者的一手记录 |

## 三条规矩

1. **事实只写可核实的**（官网 / 定价页 / 帮助中心 / 用户评论），并在报告末尾附来源链接。
2. **未公开的写推断，但必须标 `[推断]` 并写依据**；不写假精度数字。
3. **一手体验署名**（体验者：燃冰），不冒充他人实测。

## 文档

| 文件 | 干什么 |
|---|---|
| [PIPELINE.md](PIPELINE.md) | 一篇拆解的完整流水线（7 步 + 质量闸 + 故障排查） |
| [_tools/CONTENT-SCHEMA.md](_tools/CONTENT-SCHEMA.md) | content.json 字段规范（加新一篇必读） |
| [_tools/EXPERIENCE.md](_tools/EXPERIENCE.md) | 实测清单（人做，20 分钟） |

## 目录说明

```
_data/queue.csv      100 个产品的队列（含分类、PH 链接）
_tools/build_wall.py 重新生成本 README 的进度墙
NNN-slug/            每个产品的报告目录
```

## 联系

- 公众号 / 小红书：拆解100个AI+产品
- 有想看的 AI 产品，开 issue 点单。

---

*内容许可：CC BY-NC-SA 4.0（署名 · 非商业 · 相同方式共享）。引用请注明来源。*
