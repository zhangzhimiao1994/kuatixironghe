# 风格卡 · 西方秘学（occult）

> 本族 skill 从两部源书蒸馏：Picatrix 与 Agrippa《Three Books of Occult Philosophy》，共用一个 `occult-*` 维度、一个 `occult-hub`。写完每条按本卡自检。

## 源书与账目

| 源文件 | 书 / 版本 | 本族管什么 |
|---|---|---|
| `sources/picatrix.txt` | Picatrix（Ghayat al-Hakim），Source Library **AI 辅助英译 v1.0.0**（2026，未经过人工编辑；Zenodo DOI 10.5281/zenodo.21460122） | 四卷：智慧/魔法/天球、护符与比例、行星/国度/属性、行星之石/黄道面/度数图像、灵体与仪式操作 |
| `sources/agrippa-three-books.txt` | Henry Cornelius Agrippa《Three Books of Occult Philosophy》，1651 英译（Internet Archive `b30335231`；612 页 OCR，清洗后文本） | Book I 自然魔法；Book II 天体魔法（数/音乐/图像/方阵）；Book III 仪式魔法（宗教/圣名/灵体/仪式/边界） |

- **版本限制**：Picatrix 是 AI 翻译，R 节引用时注明「据 Source Library AI 英译 v1.0.0」，不得冒充人工学术译本或阿拉伯原文；Agrippa 是 1651 年 OCR 文本，R 引文逐句回 PDF 页图核对，看不清/读不通的句子不取。
- 两书并陈：同一问题说法不同时，两说各标出处、不合成一句；**不替它们调停**。
- 引文只从对应源文件抄；出处写「Picatrix, Book/Chapter」或「Agrippa, Book/Chapter」。行号只作内部回核。

## R 节硬规矩

1. 每条 R 必须是源文件原句、逐字（含 OCR/译本拼写）；回核以 `tools/verify_citations.py` 为准。
2. 一条 skill 至少 3 条 R；少于 3 条并回邻近 skill。
3. 书里的操作、配方、灵名、评价语标明「书里的说法」，不作现实承诺；不把书里的操作包装成现实可执行指令。
4. 书上没有的做法不写；必要的现代说明标「（补充）」。

## 判读口径

1. 只作文本解读、概念说明与象征框架；不承诺超自然效果，不写「灵验/必然」。
2. 不接：不判寿夭疾病生育、不替用户做医疗/法律/财务/婚姻/职业决定；不提供危险配方、毒物、伤害或现实违法操作。
3. 输入不足照实说；不猜章节、不编造引文或「原书配方」。
4. 不给确定应期；不把占星魔法写成现代科学事实。
5. 不混入托勒密本命盘、八字、紫微、奇门、六壬等其他体系结论；跨体系互译仅在用户明确要求时另标来源。

## 骨架（缺一不可）

- frontmatter 四字段：`name` / `description` / `input_schema`（required+optional）/ `output_schema`（primary+secondary）。
- 正文十节：`## 触发条件` / `## R：原文锚点` / `## I：核心解释` / `## A1：来源应用` / `## A2：典型触发场景` / `## E：执行步骤` / `## B：边界与失败模式` / `## 练习手册` / `## 反例黑名单` / `## 灰色地带`。
- `test-prompts.json`：`should_trigger` / `should_not_trigger` / `boundary` 三类。
- 每个 skill 触发条件开头写硬闸门：只在用户显式要「Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa、Three Books of Occult Philosophy」时进入；泛化词（魔法、仪式、占星、星座、神秘学）不算；闸门没过整行不显示。

## 不许出现的东西

- 任何 agent/工具/模型/运行时专有名词；路径只写包内相对路径。
- 把 AI 英译/OCR 文本称作「原典唯一原文」；编造引文；自我否定的「迷信」腔或兜售「灵验」腔。
- 抄别族正文；把本命占星/中式术数混成自己的判断；为凑 95 分堆废话。
