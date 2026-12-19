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

1. In short, Magic is that whose cause is hidden from most minds and whose derivation is difficult to deduce.（《Picatrix》·Book I·总入口引文）
2. Magic is divided into two parts: the theoretical and the practical. The theoretical is the knowledge of the positions of the fixed stars, for their positions are the loci of forms, and how they cast their rays upon the planets, and the configurations of their relationships...（《Picatrix》·Book I·总入口引文）
3. The order and procefs of all thefe I (hall endeavor to deliverin thefe three Books : Whereof the firft contains natu- rall Magick, the fecond Celeftiall, and the third Ceremoniall.（《Three Books of Occult Philosophy》·总入口引文）
4. We have already described to you, O observer, in the preceding treatise regarding the actions of talismans and images, their influences, their proportions, and their pairings, as much as we were able to bestow upon you. We noted that everything formed in the belly of the earth, upon its surface, and in the air above and beyond it, has a form in the celestial sphere904 that resembles its own form, a shape that corresponds to it, and a counterpart that is its likeness. For whenever the Sun reaches a position in the sphere through its perpetual motion, it performs an action different from the one before it; thus its actions are diverse and perpetual. This is due to the changing positions of the wandering planets905 and the fixed stars in their dwellings. Therefore, whenever there is a need to set something in motion...（《Picatrix》·Book III·总入口引文）
5. ...one observes the proper time for it. When its form moves within the celestial sphere907 and aligns with the place where the action is intended to occur, we activate its nature by incorporating something terrestrial or aerial that resembles both natures. From this, a great spiritual movement occurs within the terrestrial object according to the intended purpose. For talismans act through two directions: one is celestial and the other is terrestrial. This is what I have deposited in this treatise regarding the types（《Picatrix》·Book III·总入口引文）

## I：核心解释

1. 本入口只做一件事：先过硬闸门，再按问题路由到对应子 skill；不在入口层抢答子领域的结论。
2. 原书条件与边界由子 skill 的 R 节展开；入口引文用于总纲，不代替分题核对。
3. 缺输入先列缺、说明影响；不猜盘、不硬起盘。
4. 版本边界：Picatrix 用 Source Library AI 英译 v1.0.0（未经审校）；Agrippa 用 1651 年 OCR 文本，重要断句回页图核；两书并陈，说法不同各标出处。

## A1：来源应用

- 先辨问题落在哪个章节/主题，再选对应子 skill；一次问题跨多个主题时分清主次。
- 只引包内 `sources/` 文本；原书没有的条件不补写。

## A2：典型触发场景

1. 用户第一次接触西方秘学，问这个体系怎么看、该从哪里读。
2. 用户已经拿到相关盘面/材料，想找对应分支来读条件。
3. 用户只问术语或篇目，不需要起盘。

## E：执行步骤

1. **过硬闸门**：检查用户是否显式点名 Picatrix/占星魔法/行星护符/魔法方阵/阿格里帕/Agrippa/Three Books of Occult Philosophy；未过则整行不出现，连「本轮不激活」都不写。
   🔴 **CHECKPOINT**：泛化词单独出现不激活。
2. **分流文本题与择时题**：纯篇目/术语问题直接走文本读法；涉及择时或行星时刻时才核对时间、地点与排盘条件；缺项只列缺。
   🔴 **CHECKPOINT**：纯文本题不索要时间地点，也不套出生资料。
3. **按路由表选子 skill**：用户说法 → 对应 `occult-*`；只选最相关的一到两个。
4. **交回文本条件**：给出子 skill 的 R 原句、文本定义/条件与版本边界；两书并陈，不替它们调停；不在入口层抢答结论。
5. **按题型收口**：文本题给定义/条件/卷名 + 版本边界；只有用户明确要落到现实行动且属安全可核对范围时才给一项核对动作。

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
