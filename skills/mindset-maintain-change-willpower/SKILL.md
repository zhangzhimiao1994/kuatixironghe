---
name: mindset-maintain-change-willpower
description: 当改变已经开始、状态刚好转，却担心退回旧模式，或一失手就自责「我果然没意志力」而彻底放弃时使用（触发词：维持改变、防复发、意志力不够、一松懈就反弹、破戒后彻底放弃、好转期松懈）。依据《Mindset》第8章将「意志力是有或没有的开关」改写成「需要策略与维护的系统」，输出 3 条可观察维护习惯、好转期警报与失手两问脚本；不替代成瘾戒断与精神科医疗。
input_schema:
  required: [changed_thing, relapse_pattern, lapse_story]
  optional: [maintenance_habit, past_lapse_response, support]
output_schema:
  primary:
    maintenance_plan: string
    lapse_reframe: string
    willpower_view: string
  secondary: [if_then, mirror_question, cautions]
---

# 维持改变：把「意志力」换成「需要维护的系统」

**来源**：《Mindset》第8章 Changing Mindsets: A Workshop（Mindset and Willpower、The Growth Mindset and Self-Control、Maintaining Change）｜ 证据等级：firsthand ｜ 速查表与实操工作纸：[references/mindset-maintain-change-willpower.md](references/mindset-maintain-change-willpower.md)

## 触发条件

**应该触发**：
- 用户说「我戒了/瘦了/好了，可我怕又退回原来的样子」
- 用户刚坚持一阵，一失手就自责「我果然没有意志力」并想彻底放弃
- 用户把反复复发解释成「我这个人就是不行、管不住自己」
- 用户想要一套可长期维持的机制，而不是再下一次空决心
- 用户发现自己「每次一好转就停掉有效做法，然后迅速反弹」

**不应触发**：
- 还停在「要不要开始」、说不清触发点在哪 → 走 `mindset-trigger-reframe`
- 要改的是帮别人改变或对外沟通的话术 → 走 `mindset-help-others-change` 或 `mindset-process-praise`
- 诊断此刻整体用的是固定型还是成长型读法 → 走 `mindset-reaction-diagnosis`
- 涉及成瘾/戒断的急性医疗风险（酒精戒断、暴食催吐、擅自停精神科药） → 立即走 B 节安全兜底，优先就医

## R：原文锚点

1. "If you're strong and have willpower, you can do it. But if you're weak and don't have willpower, you can't."（《Mindset》第8章 Mindset and Willpower）
2. "willpower is not just a thing you have or don't have. Willpower needs help."（《Mindset》第8章 Mindset and Willpower）
3. "They realize that to succeed, they'll need to learn and practice strategies that work for them."（《Mindset》第8章 The Growth Mindset and Self-Control）
4. "They think actively about maintenance. What habits must they develop to continue the gains they've achieved?"（《Mindset》第8章 The Growth Mindset and Self-Control）
5. "instead of beating themselves up, they ask: 'What can I learn from this? What will I do next time when I'm in this situation?'"（《Mindset》第8章 The Growth Mindset and Self-Control）
6. "It's a reminder that you're an unfinished human being and a clue to how to do it better next time."（《Mindset》第8章 The Growth Mindset and Self-Control）
7. "It's amazing—once a problem improves, people often stop doing what caused it to improve. Once you feel better, you stop taking your medicine."（《Mindset》第8章 Maintaining Change）
8. "But change doesn't work that way. When you've lost weight, the issue doesn't go away."（《Mindset》第8章 Maintaining Change）
9. "change from a judge-and-be-judged framework to a learn-and-help-learn framework. Their commitment is to growth, and growth takes plenty of time, effort, and mutual support."（《Mindset》第8章 Maintaining Change）

## I：核心解释

1. **固定型把意志力当「有没有」的开关**：有就能成、没有就不能成（R1），于是只下决心不做环境准备，最终反复破戒放弃。
2. **成长型把意志力当「需要扶着走的系统」**：意志力需要帮助（R2），必须学习和练习对自己有效的策略（R3），提前排布环境而非临场硬扛。
3. **好转本身就是高危复发点**：问题一好转，人常常就停掉让它好转的做法，像病刚轻就停药一样（R7、R8）；因此必须主动设计维护习惯（R4）。
4. **失手是线索，不是人格判决**：固定型一破戒就滑向「前功尽弃」；成长型用「两问」接住失手（R5），把它当成「未完成的人」的提醒与下次改进的线索（R6）。
5. **只抄动作、心态未换会反噬**：必须从「评判与被评判」切换到「学习与帮助学习」，承认维持需要时间、努力与相互支持（R9）。

## A1：来源应用

- **提前造条件（Nathan 减肥案例）**：不靠「咬牙少吃」，而是饭前先拨出一半、让餐馆打包、盘子多填蔬菜、甜点不放家里、提前定好餐馆菜单、每周留一次弹性放纵。
- **失手两问卡（R5）**："What can I learn from this? What will I do next time when I'm in this situation?"
- **好转期警报（R7/R8）**：借鉴戒酒无名会防自满思路——提醒自己好转不等于问题自动消失，成功之后立刻问 "What do I have to do to maintain and continue the growth?"。

## A2：典型触发场景

- 戒糖/戒烟第 20 天破了一次戒，认定「前功尽弃」，当晚报复性反弹
- 状态好转一阵后觉得「我已经好了」，重新熬夜停练
- 和伴侣关系缓和后撤掉让关系变好的小动作，几周后重回互相挑刺
- 孩子成绩刚有起色就撤掉陪伴和过程反馈，很快打回原形
- 反复陷入「下决心 → 冲一阵 → 失手 → 自责 → 彻底放弃」循环

## E：执行步骤

先打开维护工作纸 [references/mindset-maintain-change-willpower.md](references/mindset-maintain-change-willpower.md)，按以下 5 步搭建维护系统：

1. **锁定「要维持的成果」与「具体复发画面」**
   输入：用户的描述（`changed_thing`、`relapse_pattern`、`lapse_story`） → 输出：一句具体维持目标 + 一个可直接观察的复发画面（何时、何地、什么动作紧接着发生，不接受「保持好状态」这类空话）。
   - 🛑 **CHECKPOINT（医疗高危拦截）**：若「退回去」涉及大量饮酒/戒断躯体反应、暴食催吐、擅自停精神科药或自伤念头，立即停在步骤 1，直转 B 节安全兜底并要求优先就医，本流程让位。

2. **把「意志力观」从开关换成支持系统**
   输入：步骤 1 的复发画面 → 输出：成对意志力改写（`willpower_view`：保留旧句「我以前以为是我没意志力（R1）」+ 新句「意志力需要帮助，我还没为它建好环境与策略（R2、R3）」）。
   - 若用户坚持「就是我不够强，别人都行」，不争辩，追问「你过去做成过的一件事，当时靠了什么具体条件」，把焦点从人格移到条件。

3. **搭出 3 条「提前造条件」的维护习惯**
   输入：步骤 2 的新读法 → 输出：3 条可见的维护习惯（`maintenance_plan`，对照 R3、R4 与工作纸 §B 清单：清走诱因 / 预设选项 / 每周留 1 次弹性 / 绑定支持者），严禁出现「我会更自律/我会努力扛住」这类誓言句。

4. **装上 when / where / how 与「好转期警报」**
   输入：步骤 3 的 3 条习惯 → 输出：每条习惯的 `if_then`（when/where/how）+ 一句好转期警报（「当我开始觉得『我已经好了』想停掉做法时，立刻恢复的动作是 ___」，依据 R7、R8）。
   - 🔴 **CHECKPOINT（反极端条检验）**：若习惯里出现「每天 4 小时」「永远不许有一次例外」等零弹性极端项，立即打回并缩到当天可完成且留出弹性（如每周 1 次允许窗口），防止过严计划埋下崩盘伏笔。

5. **预演一次失手，写好「失手两问脚本」**
   输入：步骤 4 的维护计划 → 输出：失手改写脚本（`lapse_reframe`：「如果我破了戒，不跳去『我完了』，先念 R5 两问——这次能学到什么？下次同场景改做什么？——再做 1 个最小恢复动作」，依据 R5、R6、R9）。
   - 🔴 **CHECKPOINT（防失手即崩检验）**：若用户反馈「写了计划但那天还是没做」，严禁指责；引 R6 定性为「未完成之人的线索」，立刻把该条习惯再缩一档，并检查是否缺了「相互支持（R9）」。

> **输出纪律**：先给 2–3 句结论速览（意志力读法切换 + 3 条维护习惯核心 + 失手两问脚本），再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把维护计划写成新决心 | 「从今天起我一定管住自己、绝不再犯」 | 引 R2 叫停：删掉全部「自律/决心」句，逼出 3 条提前造条件的动作 |
| 好转期自动松懈停药 | 「我已经好了，不用再记录和提前准备了」 | 引 R7、R8：把「好转期警报」写进日常清单，明确好转≠问题消失 |
| 一次失手触发全面崩盘 | 破了一次戒就「反正毁了，干脆彻底放纵」 | 引 R5、R6：当场切到失手两问，把失手定义为数据点与线索而非判决 |
| 计划过严零弹性 | 「每天坚持、绝对禁止任何例外」 | 缩到当天可完成并加回合理弹性，避免一破即崩 |
| 只抄动作、心态仍停强/弱 | 照抄环境策略但内心仍在给自己打「强/弱」分 | 引第 8 章反噬警告，先回步骤 2 换回「学习与帮助学习（R9）」框架 |
| 掩盖成瘾或医疗戒断风险 | 酒精/药物戒断躯体反应、暴食催吐、擅自停药 | 🛑 立即停止本流程，转精神/心理科或成瘾门诊专业医疗 |

**如果 X 失败 → Y**：
- 如果涉及酒精/药物戒断躯体危险、暴食催吐、擅自停药或自伤/自杀念头 → 立即停止心态维护流程，指向成瘾门诊、精神/心理科与危机热线。
- 如果用户写不出具体复发画面，只说「想保持自律」 → 退回步骤 1 追问最近一次反弹的时间、地点与触发链。
- 如果用户本次确实造成了现实损失（如爽约、透支、伤人） → 不用「线索（R6）」抹掉现实后果，先承担与修补，再做失手两问。
- 如果用户还停在「不知如何启动第一次改变」 → 分流到 `mindset-trigger-reframe`。

**边界规则**：
1. **不替代医疗**：成瘾戒断、进食障碍、精神科用药调整属医疗范畴，必须由医生判断。
2. **失手不是定罪**：把反复当成未完成之人的线索（R6），不用本工具反过来强化自责。
3. **无 when/where/how 的计划视为未完成**：必须落到可观察环境动作与维护习惯（R4）。
4. **安全兜底**：若涉及自伤、自杀念头、成瘾戒断躯体危险或进食障碍损害，立即停止本流程并联系专业医疗与身边信任的人；中国大陆可拨 **12356** 或 **010-82951332**，紧急拨 **120 / 110**。

**自查清单**：
- [ ] 已写清「要维持什么」与「退回去的具体画面」
- [ ] 已把「我缺意志力」改写成「意志力需要帮助与策略」（R1–R3）
- [ ] 已定出 3 条提前造条件的可见维护习惯，且不含「我会更自律」口号（R4）
- [ ] 已写明「好转期警报」与合理弹性，防止好转即停（R7、R8）
- [ ] 已备好「失手两问脚本」（R5、R6）并确认无医疗/戒断高危风险

## 📖 练习手册

1. **14 天维护勾选表**（对应工作纸 §C）：连续 14 天只记「今天 3 条维护动作各做了没有」，不评判；第 7 天和第 14 天找出最先断掉的那条，给它补 1 个「提前造条件」支撑。
2. **失手两问急救卡**（对应工作纸 §D）：把 R5 两问抄在手机便签或桌边，下次破戒时先念两问再定下一步，禁止直接跳到「我完了」。
3. **相互支持绑定（R9）**：找 1 位不评判你的伙伴，每周 1 次互相汇报「本周守住了哪 1 条维护动作 + 哪 1 次失手学到了什么」。

## 🚫 反例黑名单（不要做的事）

1. 把本流程写成「再下一次狠决心」（违背 R2）。
2. 用成长型词汇包装自责（如「我成长型修得不够」），实质仍是强/弱判决。
3. 心态仍停在「强/弱」却硬抄成长策略，引发反噬（第 8 章警告）。
4. 制定零弹性、绝对化的苦行计划，人为制造一次失手即全面崩盘。
5. 用「维持习惯」掩盖酒精/药物戒断、进食障碍等需要就医的医疗信号。

## 灰色地带

- **这次失手确实造成了真实损失**：先承担后果并完成现实修补，再启动 R5 失手两问，不用「成长线索」替自己开脱。
- **维护住了行为但情绪仍长期低落**：行为达标不代表情绪问题自动消失，暂停加码，转向 `mindset-low-mood-coping` 或专业心理/医疗评估。
- **想靠「维持改变」去倒逼别人回头**（如「我瘦下来/改好了他就会回来」）：明确提醒维护系统的直接受益人是自己的生活，不把成效押在他人反应上。
- **合理调整目标 vs 复发退回**：若某条习惯因生活阶段变化不再适用，经复盘主动替换为更匹配的新习惯，属于策略迭代而非复发。
