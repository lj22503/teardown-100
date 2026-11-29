# Marvis 执行手册（每日拆解）

> 这份文件是给 Marvis 的。人不用照着做，人只做一件事：按任务单实测 20 分钟。
> 所有"判断"都在脚本里，你只需要按顺序跑命令、照抄输出。

## 一条铁律

**任何命令输出 `ERROR=` 或以非零退出码结束，立刻停止，只回复那一行错误，不许继续下一步，不许换方案，不许跳到下一篇。**

## 每日五步

### 第 1 步 · 问今天做哪篇

```
cd D:\claudework\teardown-100
python _tools\daily.py next
```

读最后一行 `RESULT={...}`：
- `state=need_start` → 这篇还没采集，走第 2 步
- `state=need_report` → 素材齐了，跳到第 4 步
- `state=all_done` → 全部完成，今天就结束

**不要自己看目录猜进度，一切以这条命令为准。**

### 第 2 步 · 采集

```
python _tools\daily.py collect <no> --site <官网> --pricing <定价页>
```

`--site` 和 `--pricing` 自己找，通常挂在 Product Hunt 产品页的 Visit website 上。找不到就只传 `--site`，不许瞎填。

成功会输出 `RESULT={"ok": true, "step": "collect", ...}`，目录里会出现 `_raw.md`、`<slug>-评论.md`、`<slug>-G2评论.md`。

### 第 3 步 · 抢实测（不要自己翻目录）

采集完先跑这一条：

```
python _tools\daily.py exp <no>
```

- 输出 `found: true` → 实测已找到，并已自动复制成 `<dir>\实测.md`，继续第 4 步
- 输出 `found: false`（退出码 2）→ 停下，把输出里那句 message 原样回给老板，等补实测

**没有实测就不许写体验结论，不许编用时、不许编评分。**

实测只有一处：`D:\ObsidianVault\03-Resources\product sense\01-拆解\NNN-slug.md`（跟卡片同目录，平铺）。
**不要按文件名猜，一律用这条命令。**

### 第 4 步 · 写卡与文案（这是唯一需要你动脑的部分）

按 `PIPELINE.md` 第 5 步和第 6 步：
- 写 `<dir>\README.md`：8 维度 + 9 字段 + 评论证据
- 写 `<dir>\content.json`：中英两套 + 来源 ≥10 条 + metrics 三卡 + 附录四段（16 竞品地图 / 17 竞品技术底座 / 18 可迁移机会 / 19 流量与变现）

字段规范看 `_tools\CONTENT-SCHEMA.md`，可以直接抄上一篇的 `content.json` 改。

三条不能破：
1. 事实只写可核实的，末尾必须有来源链接
2. 未公开的写 `[推断]` 并给依据，不写假精度
3. 实测署名「实测（燃冰）」，没有实测就写「未实测」，不许编


### 第 4 步的一条硬要求 · 按六维写

全系列的主框架是**应用层六维**，概念见 D:\ObsidianVault\03-Resources\product sense\04-概念-应用层六维.md。

卡片和报告必须回答这六条，每条给具体证据，不许写空话：

1. **替掉哪一步**：原来谁做、多久、多少钱
2. **脏活谁干**：数据/权限/格式的麻烦，它自己啃还是甩回给人，甩回几次
3. **出来能不能用**：直接用 / 改一两处 / 基本重做
4. **错了怎么兜**：规则校验 / 人工复核 / 可核对来源 / 什么都不兜
5. **错一次多贵**：能撤回 / 要返工 / 不可逆
6. **不用它的替代**：另一个 AI / 人工 / Excel / 干脆不做

三个必答结论：值不值这个价；门槛在模型还是在别处；会不会留下。
content.json 里对应字段 SIX_1 到 SIX_6；缺字段渲染器会填「—」并在页面上标本篇按旧框架完成。

### 第 5 步 · 渲染、刷墙、提交

```
python _tools\daily.py build <no>
python _tools\daily.py commit <no>
```

`build` 必须看到 `残留占位符=0`。有残留就是 content.json 缺字段，回去补，不许硬提交。

`commit` 会自动调 `python _tools\build_profile.py` 同步 GitHub 主页（lj22503/lj22503）上的「进度 N/100 ｜ 最新一篇」。
如果输出里 `"profile_ok": false`，说明主页没同步上，**单独再跑一次** `python _tools\build_profile.py`，还是失败就报错停下，不要忽略——主页是唯一对外入口。


### 第 5 步补一条 · 卡片不能漏

渲染前后跑一次：

`
python _tools\make_card.py <dir>
`

它从 content.json 生成 <dir>\\README.md（含六维表、结论、来源）。**没有 README 的篇算没完成**，因为 IMA 和 Obsidian 都吃这份卡。

### 第 6 步 · 发 IMA（你的活）

把这两个文件发到 IMA 知识库「拆解100个AI＋产品」：
- `<dir>\README.md`
- `<dir>\teardown-zh.html`

正文按原文，不许改文案。

## 输出格式

每次执行完，固定三行，不多写：

```
今天：第 N 篇 <产品>（<state>）
结果：<完成到哪一步>
下一步：<等实测 / 已发 IMA / 报错原因>
```

## 常见失败与处理

| 报错 | 原因 | 怎么办 |
|---|---|---|
| `选题器跑不通` | 队列文件被改坏 | 停下，报给老板，不要自己补队列 |
| `采集失败` | ego-browser 不可用 / 页面打不开 | 停下，把错误原文贴出来 |
| `缺 content.json` | 第 4 步没做 | 回去写 content.json |
| `残留占位符=x` | content.json 缺 key | 按提示的 key 名补 |
| `git push 失败` | 网络或凭证 | 停下，报给老板，不要 force push |

## 一句话总结

**判断交给脚本（next / build / commit），动脑只做一件事（写卡和文案），体验交给老板。**

| `Error: Unexpected string` / `ModuleLoader` | 生成器写坏脚本（语法错误） | 停下报给老板修生成器，**不许自己改脚本重试** |
| 实测表 frontmatter 被改 | 有人把 `状态: 已完成` 写上了，但正文全空 | **实测表只读**，不许改它的 frontmatter；填不填由老板决定 |
| 卡片头部出现 AIGC: | 公众号发布声明被粘进了仓库 | commit 前会自动剥离；**以后先粘到公众号稿，不要粘卡片** |
