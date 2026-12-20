# tarot-reading-process 参考工作页

- 主来源：[`../../../sources/everyday-tarot.txt`](../../../sources/everyday-tarot.txt)（*Everyday Tarot*，Gail Fairfield，Ch. 7–8）；[`../../../sources/pictorial-key-to-the-tarot.txt`](../../../sources/pictorial-key-to-the-tarot.txt)（*The Pictorial Key to the Tarot*，A. E. Waite，Part 3, Ch. 8）
- 配套 skill：[`../SKILL.md`](../SKILL.md) ｜ 测试题：[`../test-prompts.json`](../test-prompts.json) ｜ 抽牌工具：[`../../../tools/tarot.py`](../../../tools/tarot.py)
- 用法：把已抽到的牌按 A 表登记，按 B 表做 Groundwork，C 表逐张定位，D 表串联，E 表收尾。空白写“未知”。本页只做反思读牌，不预测未来、不替人做决定。

## 一、来源地图（R1–R12）

| R | 原文（与 SKILL.md 一致） | 书 / 章 | 在本 skill 里的用途 |
|---:|---|---|---|
| 1 | "The reading can be divided into three parts: groundwork, analysis and synthesis." | *Everyday Tarot*, Ch. 8 "The Reading Process" | 三段式读牌骨架 |
| 2 | "No matter how thoroughly you understand the meanings of the cards, your reading can fall flat if you can't integrate your presentation into some kind of unified process." | *Everyday Tarot*, Ch. 8 | 为什么需要统一流程 |
| 3 | "Also, emphasize that you will not be telling her what to do; she is not giving you power over her." | *Everyday Tarot*, Ch. 8 | 不替人下命令 |
| 4 | "You are helping her to understand her own values so that she can make excellent decisions for herself." | *Everyday Tarot*, Ch. 8 | 读牌目标：帮对方看清自己的价值 |
| 5 | "She always has the choice; she always has the power in her own life." | *Everyday Tarot*, Ch. 8 | 选择权归提问者 |
| 6 | "Begin your scan by looking at the overall balance between uprights and reversals." | *Everyday Tarot*, Ch. 8 | Groundwork：先看正逆位比例 |
| 7 | "Look at the overall balance between Major and Minor Arcana cards." | *Everyday Tarot*, Ch. 8 | Groundwork：看大小牌比例 |
| 8 | "When you analyze a card, first identify it." | *Everyday Tarot*, Ch. 8 | 逐张：先辨认牌 |
| 9 | "ALWAYS INTERPRET THE CARD, STRAIGHTFORWARDLY, IN ITS POSITION." | *Everyday Tarot*, Ch. 8 | 逐张：把牌放回位置 |
| 10 | "Start by connecting each card to the one before it and the one after it in the sequence" | *Everyday Tarot*, Ch. 8 | Synthesis：相邻连接 |
| 11 | "It is well, at the beginning of a reading, to run through the cards quickly, so that the mind may receive a general impression of the subject-the trend of the destiny--and afterwards to start again--reading them one by one and interpreting in detail." | *The Pictorial Key to the Tarot*, Part 3, Ch. 8 | Waite：先通览再逐张 |
| 12 | "Where intuition fails, or is absent, concentration, intellectual observation and deduction must be used to the fullest extent to obtain a satisfactory result." | *The Pictorial Key to the Tarot*, Part 3, Ch. 8 | 直觉缺席时的推演 fallback |

> 引文按“只留 ASCII 拉丁字母与数字、忽略大小写、空白与标点”的规则回核两个源文本，逐条命中。

## 二、两本书在本 skill 的分工

| 书 | 关键贡献 | 用到的章节 |
|---|---|---|
| *Everyday Tarot*（Fairfield） | 读牌三段式；读前约定、环境、隐私；Groundwork 的各类比例；逐张“辨认→核心→正逆位→位置价值→符号/直觉→反馈”；Synthesis 的连接与综述；自我/团体读牌；收尾与后续读牌 | Ch. 8；Ch. 7 的牌阵/位置定义 |
| *The Pictorial Key to the Tarot*（Waite） | 先快速通览整局，再逐张细读；牌义随提问者/处境调整；直觉不足时用专注、观察、推演补足；操作前明确问题、放下偏见 | Part 3, Ch. 8；Part 3, Ch. 7（明确问题） |

## 三、A 表：登记牌面（用户报什么就记什么）

| 序号 | 位置 | 牌（含大小阿卡纳/花色/数字） | 正逆位 | 是谁抽的/给谁读 | 备注（信息缺口） |
|---:|---|---|---|---|---|
| 1 |  |  |  |  |  |
| 2 |  |  |  |  |  |
| 3 |  |  |  |  |  |

**缺信息规则**：缺位置 → “未报位置”；缺正逆位 → “未报正逆位”；缺牌名 → 留空请补，不猜。牌面以用户报的为准，不擅自调换/纠正。

需要工具补抽时（只出牌面，不作预测）：

```bash
python -X utf8 tools/tarot.py --seed 20261220 --positions "现状,我的选择,可试一步"
```

```text
seed: 20261220
cards: 3

1. [现状] King of Pentacles — upright
2. [我的选择] Justice (Major Arcana) — reversed
3. [可试一步] Five of Pentacles — reversed

说明：这里只列出牌面与位置，不作预测，也不替用户做决定。
```

## 四、B 表：Groundwork 总览

| 扫描项 | 数量/观察 | 初步含义（待核对） |
|---|---|---|
| 正位 vs 逆位 | 正 __ / 逆 __ | Fairfield 框架：较多正位偏外部/客观，较多逆位偏内在/私人/未明，平衡则两者都有 |
| 大阿卡纳 vs 小阿卡纳 | 大 __ / 小 __ | 大牌多：普遍/重大课题；小牌多：日常过程与已学内容的运用 |
| 四花色 | 权杖 __ / 圣杯 __ / 宝剑 __ / 星币 __ | 议题集中在哪个生活领域（行动/情感/思维沟通/现实资源） |
| 重复数字 |  | 某个数字主题是否反复出现 |
| 焦点牌/突出牌 |  | 唯一大牌、唯一逆位、中心牌等 |
| 暂定假设（1–2 句） |  | 只写“初步看/可能”，后续用逐张与反馈核对 |

**提醒**：以上是 Fairfield 的象征读法，不是统计规律；不把“全逆位/全大牌”写成“大凶/命定”。

## 五、C 表：Analysis 逐张定位

**位置价值判断（A1）**

| 位置类型 | 例子 | 取哪一面读 |
|---|---|---|
| 正面位置 | 资源、支持、最佳行动、可试一步 | 建设性用法：这张牌在此能提供什么帮助/做法 |
| 负面位置 | 阻碍、代价、问题、担心 | 较困难的用法：这张牌在此可能显示什么困难/代价 |
| 中性位置 | 现状、我的感受、对方的看法、可能走向 | 展开整段光谱，请用户选择哪一面更贴近 |

**逐张表**

| # | 位置 | 牌（正逆位） | ① 辨认（大/小、花色、数字/宫廷） | ② 核心主题（一句） | ③ 正逆位修正/取向 | ④ 放回位置的偏重（可能对应） | ⑤ 可核对问题 |
|---:|---|---|---|---|---|---|---|
| 1 |  |  |  |  |  |  |  |
| 2 |  |  |  |  |  |  |  |
| 3 |  |  |  |  |  |  |  |

**可直接用的反馈句**
- “在『位置』这个位置，这张牌通常可读作……；放到你说的『事实』里，它可能对应……。你听到哪部分贴近、哪部分不贴合？”
- “如果这张牌不贴合，它让你第一反应想到的是哪件事？我们可以把它只当作一个触发词。”
- “这里我只能给出一种可能的读法，不是定论；你愿意说说你看到它时想到什么吗？”

**卡住时的 fallback**
- 牌义不熟：只写“大/小牌 + 花色 + 数字/宫廷 + 位置”的最小读法，或说明需要查牌义；不编造来源。
- 直觉缺席：观察牌面人物/物件/花色/数字/位置关系，再用推演补足（Waite, Part 3, Ch. 8）。
- 用户说不贴合：接受并删改该句，不争辩；必要时标“此牌暂不采用”。

## 六、D 表：Synthesis 串联

| 检查项 | 填写 |
|---|---|
| 相邻连接：1→2、2→3 各说明了什么 |  |
| 整体模式：花色/数字重复？大牌到小牌的变化？正逆位分布？ |  |
| 流动方向：从哪里走到哪里 |  |
| 整体图像（1 句） |  |
| 你能选择的（至少 1 个选择点） |  |
| 仍未知/需核实的（至少 1 项） |  |
| 有没有冲突/两股拉扯？如何保留而不强行调和 |  |
| 2–3 句综述（不用“注定/一定会”） |  |

**综述模板**
> 把这几张放在一起看，这局主要把「事实/张力」摆在「你的选择」旁边。你可能在……和……之间拉扯；其中你能选择的是……，仍需核实的是……。这只是按当前信息的一种读法，不是定论。

## 七、E 表：收尾与记录

| 项目 | 填写 |
|---|---|
| 用户反馈：最贴近的一句 |  |
| 用户反馈：不贴合/需要删改的一句 |  |
| 修订后的读法（1 句） |  |
| 今天/本周可勾的反思动作（可逆、由用户选） |  |
| 是否需要后续聚焦读牌？聚焦哪一张/哪一个问题 |  |
| 安全/边界检查（是否提到预测、诊断、命令、第三方读心） |  |

**读牌记录行模板**

`日期｜seed｜提问（改写后）｜位置｜牌面（正逆位）｜读者读法 2 句｜用户反馈｜修订｜后续动作`

## 八、快速分流

| 用户情况 | 处理 |
|---|---|
| 还没抽牌 | 转 `tarot-layouts` 先设计牌阵 |
| 只问某张牌什么意思 | 转 `tarot-hub` 或对应牌义 skill |
| 要预测他会不会回来/什么时候结婚 | 先改写成选择与可控问题；坚持预言 → STOP |
| 只有牌名，无位置/正逆位 | 只作部分反思读法，标注缺口；不编造完整牌阵 |
| 牌面全逆位/全是“坏牌”（死神、恶魔、塔） | 不吉凶化；按主题/位置/反馈读；安抚并核对 |
| 用户读完更慌/出现危机 | 停止读牌，做稳定化与现实安全支持 |
| 要解梦、对话、团体、仪式、长期练习 | 转 `tarot-ways-to-use` / `tarot-expanding-skills` |

## 九、自检清单

- [ ] 我用 1–2 句复述了具体事实，并确认了这次是“反思不是预言”吗？
- [ ] 牌名/位置/正逆位按用户给的登记了吗？信息缺口标了吗？
- [ ] 正文清楚分了三段：Groundwork → Analysis → Synthesis 吗？
- [ ] 每张牌都先辨认，再放回位置，并区分位置价值吗？
- [ ] 我没有把逆位一律读成坏/凶吗？
- [ ] 综述包含“能选择的”和“仍未知的”，没有“注定/一定”吗？
- [ ] 结尾有反馈问题、可勾动作与记录吗？
- [ ] 遇到高风险或预测执念，停在 STOP 并给出替代路径了吗？
