---
name: horary-dignities-significators
description: 当用户显式请求卜卦占星并问及「尊贵、接纳与象征星」时使用；依据《Christian Astrology》中本质/偶然尊贵、接纳、象征星与月亮的原书条件作答，只给书里读法、边界与可核对依据，不承诺结果、不替用户做决定。
input_schema:
  required: [user_message]
  optional: [question, time_and_place, context]
output_schema:
  primary:
    perspective: string
    insight: string
    action: string
  secondary: [condition_match, missing_info]
---

# 尊贵、接纳与象征星

**来源**：`sources/christian-astrology.txt`（《Christian Astrology》）｜证据等级：firsthand（原书原话）/ reliable-secondary（可靠转述）/ inference（推断，须标注）

## 触发条件

⛔ **硬闸门（先看这条）**：只在用户显式要「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘」时进入；术语问句算显式。泛化词（占星、星盘、星座、运势、出生信息）单独出现不算；闸门没过整行不显示。；闸门没过整行不显示。

**应该触发**：
- 请用卜卦占星讲讲「尊贵、接纳与象征星」这条怎么看，原书依据是什么？
- 我在看卜卦占星，问题落在「本质/偶然尊贵、接纳、象征星与月亮」，你能按原书条件帮我理一遍吗？

**不应触发**：
- 只报时间、地点或泛化词，没有显式点名卜卦占星 → 不激活本 skill。
- 要八字、六壬、奇门、紫微、风水、星座等其他体系结论，或要求断终身、诊断、替人做重大决定 → 不激活本 skill。

## R：原文锚点

1. THe exa& way of judicature in Aftrology is, firft, by being perfeft in the nature of the Planets and Signes. Secondly, by knowing the ftrength, fortitude or debility of the Planets,Significators,and a well poyiing of them and their alpe&s and feverall mixtures, in your judgment.（《Christian Astrology》·尊贵、接纳与象征星）
2. Reception is when two Planets that are fignificators in any Qjieftion or matter, are in each others dignity 5 as © in V * and cf in SI 5 here is reception of thefe two Planets by Hou¬ les j and certainly this is the ftrongeft and belt of all recepti¬ ons. It may be by triplicity terme or face,or any effentiall digJ（《Christian Astrology》·尊贵、接纳与象征星）
3. The ufe of this is much * for many times when as the effect¬ ing of a matter is denyed by the APpe&s, or when the fignifi- cators have no Alpeft to each other, or when it feemes very doubtfull what its promiled by □ or cP of the fignificators* yet if mutuall Reception happen betwixt the principall figni¬ ficators, the thing is brought to pafle, and that without any great trouble, and fiiddenly to the content of both parties.（《Christian Astrology》·尊贵、接纳与象征星）
4. Hoever interrogates, be his Condition what it will be. Kings Noble, Pricft or Layman^ the Afcendant, the Lord thereof and the 2> are his ftgnificators : and（《Christian Astrology》·尊贵、接纳与象征星）
5. I o Btet in every Dijeafe have care to the place of the 7> , for fife is a general! Significatrix in all things•（《Christian Astrology》·尊贵、接纳与象征星）
6. A Planet is then faid to be really ftrong tvhen he hath many Eflential dignities, which are knownc, by his being either in his Houfe5ExaItation,Triplicuy,Terme or Face,at time of ere¬ cting the Figure. As for Example :（《Christian Astrology》·尊贵、接纳与象征星）
7. for accidental! dignities in this manner of judgement, giveth hopes, but not real! afluranee.（《Christian Astrology》·尊贵、接纳与象征星）
8. of the Querent, or thing quefted ; we meane no other thing then that Planet who is Lord of that Signe w hxh afcends, or Lord of that Signe from which houfe the thing demanded is re¬ quired » as if from the feventh houfe, the Lord of that Signs defcending on theCiifp is Significator, and fo in the reft: but of this in the enfuing judgments.（《Christian Astrology》·尊贵、接纳与象征星）
9. Aknuten, of any houfe is that Planet who hath moft dignities in the Signe afcending or defcending upon the Cufp of any houle5whereon or from whence you require your judgment.（《Christian Astrology》·尊贵、接纳与象征星）
10. Cbp^nijicator is when you find another Planet in afpe6h ov conjunftion with that Planet who is the principall Signifi-* cator ; this Laid Planet ihall have fignification more or lefle, and either aftlft or not In effc&ing the thing deiired, andiV hath fomething to doe in the Judgment, and ought to be con- fidcred : if a friendly Planet, he notes good $ if an infortune the contrary, viz. either the deftru&ion of thekhing, or diftur- bance in it*（《Christian Astrology》·尊贵、接纳与象征星）

## I：核心解释

1. 本 skill 只读《Christian Astrology》中「尊贵、接纳与象征星」所管的主题：本质/偶然尊贵、接纳、象征星与月亮。
2. R 节的原句是条件句：先说明每句在什么条件下说，再谈倾向；条件不齐时不把原文句子升级为现实结论。
3. 原书没写到的条件就写缺依据；古书中的评价语/断语标明是「书里这一类说法」，不落到具体人身上。

## A1：来源应用

- 先把用户问题拆成「对应哪一条 R 原句、需要哪些盘面/材料字段」，再逐条核对；缺项如实标缺。
- 只把原书条件与读法作为输出；不补写原书没有的改运/化解/超自然操作。

## A2：典型触发场景

1. 用户已经拿到卜卦占星的相关盘面/材料，问「尊贵、接纳与象征星」在书里到底怎么读。
2. 用户把「尊贵、接纳与象征星」里的一个条件当成必然结论，想核对原书说法。
3. 用户只问与「尊贵、接纳与象征星」有关的术语或句义，不需要排盘，只求原书依据。

## E：执行步骤

1. **过闸门、定位主题**　输入：用户原话 → 输出：是否显式点名卜卦占星、问题是否落在「尊贵、接纳与象征星」；未显式点名则整行不显示、转总入口分流。
   🔴 **CHECKPOINT**：无显式词时不继续引原书条件或给结论。
2. **分流文本问题与起盘问题**　输入：用户问法和已有材料 → 输出：只问篇目/术语/句义时，直接按 R 原句作文本读法，不索要时间地点；要落到具体盘面时，核对所问之事、提问时刻（公历/农历、时区）、地点；已有星盘（上升、宫位、行星位置）一并给出。缺项先说明缺什么，不硬起盘。，缺项只列缺什么。
   🔴 **CHECKPOINT**：只有要起盘/落到个人问题时才因缺时间、地点或盘面信息停下；不猜补。
3. **回书取条件**　输入：本 skill 的主题「尊贵、接纳与象征星」→ 输出：从 R 节取与本问题对应的原句，逐句说明它管的条件（原书没有对应句时直说缺依据）。
4. **按条件核对材料**　输入：用户已给的盘面/材料 → 输出：逐条列表「原书条件（R编号）｜用户事实｜满足/不满足/缺资料」；「尊贵、接纳与象征星」的每条条件都要有落点，不只用一句总纲。
   🔴 **CHECKPOINT**：如果要求具体应期/诊断/财富或婚姻保证/超自然效果 → 停在条件层，只给边界与可核对问题。
5. **按题型收口**　输入：条件对照结果 → 输出：个人/具体问题给 perspective（按书里这一类读，偏…）、insight（R 句 + 用户的事实）、action（本周能核对的一项动作）；纯文本题给句义 + 条件 + 出处，不硬塞行动；末尾写边界。

> **输出纪律**：先给 2–3 句结论速览，再给「条件对照 → 原书依据（R 编号）→ 边界 → 可核对行动」；引用给篇名；不编造出处与应期。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 未过闸门却激活 | 用户没有显式点名卜卦占星，回答里出现本维度内容 | 检查显式词；未过则整行不显示，连「本轮不激活」都不写 |
| 输入不足硬起盘 | 缺所问之事、提问时刻与地点却给出确定盘面/断语 | 停下，列出缺项并说明影响；只给文本条件读法 |
| 把条件句当判决 | 直接把原书吉凶语说成现实结果 | 标明「书里这一类说法」，把条件、用户事实与结论分开 |
| 越界承诺或操作 | 给具体应期、诊断、财富/婚姻保证或超自然效果 | 收回条件层，只给可核对依据与边界；不替用户做决定 |

**如果 X 失败 → Y**：
- 如果 R 节没有对应主题的原句 → 明说「R 节无对应句」，只列已能核到的条件，不编造出处。
- 如果用户只问句义 → 不索要时间地点，直接回到原书句义与篇名。
- 如果引文回书核未命中 → 改引文或删掉，以核验结果为准。

**边界规则**：
1. 象征层只给倾向，不写「一定/必然/注定」，不给确定应期、终身断语、疾病/婚姻/财富保证。
2. 不替用户做医疗、法律、投资、婚育或职业决定；不做改运/化解/超自然效果承诺。
3. 数据不足照实说；缺项就列缺，不猜补。

**自查清单**：
- [ ] 是否显式点名卜卦占星？
- [ ] 是否至少引了 2 条 R 原句并给篇名？
- [ ] 是否把「原书条件」与「现实结论」分开？
- [ ] 是否给出可核对的动作或文本核对位置？

**安全兜底**：涉及就医、用药、危机、法律或重大财产决定时，只做提醒与陪伴，不做诊断或代替专业意见。

## 📖 练习手册

- 从本 skill 的 R 节选一条原句，写出它要求的盘面/材料条件，并标出你手上缺哪一项。
- 找一句书里的断语，改写成「原书在某条件下这样说」，不当作对某人的事实判断。

## 🚫 反例黑名单（不要做的事）

1. 只抓一个术语/一颗星/一句赋文就下整盘或现实结论。
2. 把「尊贵、接纳与象征星」之外的其他体系（八字、奇门、星座等）混进来解释。
3. 用古书断语给用户贴标签；编造原书没有的改运方法或出处。

## 灰色地带

- 原书同一主题有不同说法时，两说并列并各标篇名/出处，不替原书调停。
- 用户只给部分资料时，先区分文本问题与起盘问题；只有要落到具体盘面且资料不足时才停下要缺项。
