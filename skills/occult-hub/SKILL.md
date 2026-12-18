---
name: occult-hub
description: 当用户显式请求西方秘学、需要总入口分流到各 occult-* 子 skill 时使用；负责硬闸门、输入检查、路由与边界；不承诺结果、不替用户做决定。
input_schema:
  required: [user_message]
  optional: [question, time_and_place, context]
output_schema:
  primary:
    perspective: string
    insight: string
    action: string
  secondary: [route, missing_info]
---

# 西方秘学总入口

**来源**：`sources/picatrix.txt`（《Picatrix／Three Books of Occult Philosophy》）｜证据等级：firsthand（原书原话）/ reliable-secondary（可靠转述）/ inference（推断，须标注）

## 触发条件

⛔ **硬闸门（先看这条）**：只在用户显式要「Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa、Three Books of Occult Philosophy」时进入；术语问句算显式。泛化词（魔法、仪式、占星、星座、神秘学）单独出现不算；闸门没过整行不显示。；闸门没过整行不显示，连「本轮不激活」都不写。

**应该触发**：
- 用户显式点名西方秘学并问总览/怎么读/某主题该走哪一支。
- 术语问句（“西方秘学是什么”“这个体系怎么读”）算显式。

**不应触发**：
- 只用泛化词、未显式点名西方秘学。
- 要求断终身、诊断、替人做重大决定，或跨到其他体系。

## R：原文锚点

1. In short, Magic is that whose cause is hidden from most minds and whose derivation is difficult to deduce.（《Picatrix》·总入口引文）
2. Magic is divided into two parts: the theoretical and the practical. The theoretical is the knowledge of the positions of the fixed stars, for their positions are the loci of forms, and how they cast their rays upon the planets, and the configurations of their relationships...（《Picatrix》·总入口引文）
3. The order and procefs of all thefe I (hall endeavor to deliverin thefe three Books : Whereof the firft contains natu- rall Magick, the fecond Celeftiall, and the third Ceremoniall.（《Three Books of Occult Philosophy》·总入口引文）
4. We have already described to you, O observer, in the preceding treatise regarding the actions of talismans and images, their influences, their proportions, and their pairings, as much as we were able to bestow upon you. We noted that everything formed in the belly of the earth, upon its surface, and in the air above and beyond it, has a form in the celestial sphere904 that resembles its own form, a shape that corresponds to it, and a counterpart that is its likeness. For whenever the Sun reaches a position in the sphere through its perpetual motion, it performs an action different from the one before it; thus its actions are diverse and perpetual. This is due to the changing positions of the wandering planets905 and the fixed stars in their dwellings. Therefore, whenever there is a need to set something in motion...（《Picatrix》·总入口引文）
5. ...one observes the proper time for it. When its form moves within the celestial sphere907 and aligns with the place where the action is intended to occur, we activate its nature by incorporating something terrestrial or aerial that resembles both natures. From this, a great spiritual movement occurs within the terrestrial object according to the intended purpose. For talismans act through two directions: one is celestial and the other is terrestrial. This is what I have deposited in this treatise regarding the types（《Picatrix》·总入口引文）

## I：核心解释

1. 本入口只做一件事：先过硬闸门，再按问题路由到对应子 skill；不在入口层抢答子领域的结论。
2. 原书条件与边界由子 skill 的 R 节展开；入口引文用于总纲，不代替分题核对。
3. 缺输入先列缺、说明影响；不猜盘、不硬起盘。

## A1：来源应用

- 先辨问题落在哪个章节/主题，再选对应子 skill；一次问题跨多个主题时分清主次。
- 只引包内 `sources/` 文本；原书没有的条件不补写。

## A2：典型触发场景

1. 用户第一次接触西方秘学，问这个体系怎么看、该从哪里读。
2. 用户已经拿到相关盘面/材料，想找对应分支来读条件。
3. 用户只问术语或篇目，不需要起盘。

## E：执行步骤

1. **过硬闸门**：检查用户是否显式点名西方秘学；未过则整行不出现。
   🔴 **CHECKPOINT**：泛化词单独出现不激活。
2. **分流问题类型**：纯篇目/术语问题直接走文本读法；具体盘面问题才核对所需时间、地点与已有材料，缺项只问必要信息。
   🔴 **CHECKPOINT**：缺项不猜补；不把纯文本题卡在要生日上。
3. **按路由表选子 skill**：用户说法 → 对应 `occult-*`；只选最相关的一到两个。
4. **把条件交回子 skill**：给出子 skill 的 R 原句、条件对照与边界；不在入口层堆结论。
5. **按问题类型收口**：具体问题给 perspective/insight/action；纯文本题给句义、条件与篇名；不替用户做重大决定。

**入口设计**：
- **硬闸门**：只在用户显式要「Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa、Three Books of Occult Philosophy」时进入；术语问句算显式。泛化词（魔法、仪式、占星、星座、神秘学）单独出现不算；闸门没过整行不显示。
- **双来源**：Picatrix（`sources/picatrix.txt`，Source Library AI 英译 v1.0.0，R 节须注明版本属性）与 Agrippa《Three Books of Occult Philosophy》（`sources/agrippa-three-books.txt`，1651 年 OCR 文本，R 引文回页图核）。两书并陈；同一问题说法不同时各标出处，不替它们调停。
- **输入**：所问的具体问题与文本范围；涉及择时/行星时刻的，须给时间与地点，并说明是否具备排盘条件。
- **输出**：文本解读、概念说明、书里的对应表/条件与出处；不承诺超自然效果，不把书里的配方当作现实操作指令。

**路由表**：
| # | 主题 | 子 skill |
|---:|---|---|
| 1 | Picatrix·智慧的卓越、魔法的本质与天球 | `occult-picatrix-wisdom-magic` |
| 2 | Picatrix·造像的比例与天界主题 | `occult-picatrix-talisman-proportions` |
| 3 | Picatrix·人的位阶、万物起源与存在之链 | `occult-picatrix-human-macrocosm` |
| 4 | Picatrix·获得此学、天象图像与行星影响 | `occult-picatrix-science-images` |
| 5 | Picatrix·天体运动、列国分配与行星特性 | `occult-picatrix-nations-properties` |
| 6 | Picatrix·范畴、自然等级与恒星合相 | `occult-picatrix-categories-stars` |
| 7 | Picatrix·行星之石与刻像 | `occult-picatrix-planetary-stones` |
| 8 | Picatrix·黄道面与度数图像 | `occult-picatrix-zodiac-faces` |
| 9 | Picatrix·行星、灵体与宇宙对应 | `occult-picatrix-planetary-spirits` |
| 10 | Picatrix·护符、图像与魔法操作 | `occult-picatrix-talismans` |
| 11 | Picatrix·祈祷、熏香与灵名 | `occult-picatrix-prayers` |
| 12 | Picatrix·灵体显现、月光与熏香 | `occult-picatrix-spirits-moon` |
| 13 | Picatrix·植物、动物、矿物的隐秘属性 | `occult-picatrix-substances` |
| 14 | Picatrix·魔法操作、仪式与混合物 | `occult-picatrix-operations` |
| 15 | Agrippa·元素、自然物与三界 | `occult-agrippa-elements` |
| 16 | Agrippa·行星对应与隐秘品德 | `occult-agrippa-planetary-virtues` |
| 17 | Agrippa·万物对应、比例与符号 | `occult-agrippa-correspondences` |
| 18 | Agrippa·自然事物的隐藏力量 | `occult-agrippa-occult-virtues` |
| 19 | Agrippa·魔法的定义、资格与基础 | `occult-agrippa-magic-foundations` |
| 20 | Agrippa·数、比例与和谐 | `occult-agrippa-numbers` |
| 21 | Agrippa·音乐、天象与行星力量 | `occult-agrippa-music-astrology` |
| 22 | Agrippa·图像、护符与天体美德 | `occult-agrippa-images` |
| 23 | Agrippa·魔法方阵与行星印章 | `occult-agrippa-squares` |
| 24 | Agrippa·天体魔法的时机与操作 | `occult-agrippa-celestial-operations` |
| 25 | Agrippa·宗教、崇拜与真理 | `occult-agrippa-religion` |
| 26 | Agrippa·神圣名号与言语的力量 | `occult-agrippa-divine-names` |
| 27 | Agrippa·灵体等级与召请 | `occult-agrippa-spirits` |
| 28 | Agrippa·仪式、器皿、献祭与净化 | `occult-agrippa-rites` |
| 29 | Agrippa·魔法师的资格、危险与边界 | `occult-agrippa-boundaries` |

> **输出纪律**：先给 2–3 句结论速览，再给「条件 → 原书依据 → 边界 → 可核对动作」；不给具体应期/诊断/现实保证。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 未过闸门却输出 | 用户没显式点名西方秘学，回答里出现本体系内容 | 未过则整行不显示，连「本轮不激活」都不写；改走总入口分流 |
| 缺项硬起盘 | 缺时间、地点或所问之事却给出盘面/结论 | 列缺项并说明影响；只给文本读法，不猜补 |
| 路由错误 | 把用户问题丢给不相关的子 skill | 回到路由表重选；跨主题时分清主次 |
| 越界承诺 | 给确定应期、诊断、现实保证或超自然效果 | 退回条件层与边界，交给可核对的现实问题 |

**如果 X 失败 → Y**：
- 如果用户只问篇目/术语 → 不索要时间地点，按文本读法回答。
- 如果子 skill 的 R 节没有对应原句 → 明说缺原书依据，不编造。
- 如果用户要求具体年份/诊断/保证 → 停在边界，不给结论。

**边界规则**：
1. 只给原书条件与倾向，不写「一定/必然/注定」，不给应期或终身断语。
2. 不替用户做医疗、法律、投资、婚育或职业决定；不做改运/超自然效果承诺。
3. 缺资料照实列缺，不猜补。

**安全兜底**：涉及就医、用药、危机、法律或重大财产决定时，只做提醒与陪伴，不做诊断或代替专业意见。

## 📖 练习手册

- 任选一个你想问的问题，先写清它属于哪一主题、需要哪些输入，再决定走哪个子 skill。
- 把一句「你会怎样」的诉求改写成「原书在哪些条件下会这样看」。

## 🚫 反例黑名单（不要做的事）

1. 用户没显式点名就自动输出本体系分析。
2. 缺时间/地点/材料仍排盘或给确定结论。
3. 把书中断语直接当现实判决，或编造原书没有的操作、出处与应期。

## 灰色地带

- 问题同时涉及两个子主题时，只选主主题先答，再说明可继续查哪一支；不把两套结论混成一句。
- 用户问题模糊时，最多问两个必要问题；可以只做文本解释时先做文本解释。
