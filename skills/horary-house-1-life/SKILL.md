---
name: horary-house-1-life
description: 当用户显式请求卜卦占星并问及「第一宫：问者本人与生命」时使用；依据《Christian Astrology》中问者、生命、身体、性情与来意的原书条件作答，只给书里读法、边界与可核对依据，不承诺结果、不替用户做决定。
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

# 第一宫：问者本人与生命

**来源**：`sources/christian-astrology.txt`（《Christian Astrology》）｜证据等级：firsthand（原书原话）/ reliable-secondary（可靠转述）/ inference（推断，须标注）

## 触发条件

⛔ **硬闸门（先看这条）**：只在用户显式要「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘」时进入；术语问句算显式。泛化词（占星、星盘、星座、运势、出生信息）单独出现不算；闸门没过整行不显示。；闸门没过整行不显示。

**应该触发**：
- 请用卜卦占星讲讲「第一宫：问者本人与生命」这条怎么看，原书依据是什么？
- 我在看卜卦占星，问题落在「问者、生命、身体、性情与来意」，你能按原书条件帮我理一遍吗？

**不应触发**：
- 只报时间、地点或泛化词，没有显式点名卜卦占星 → 不激活本 skill。
- 要八字、六壬、奇门、紫微、风水、星座等其他体系结论，或要求断终身、诊断、替人做重大决定 → 不激活本 skill。

## R：原文锚点

1. Of the firfl Houfe and its fignification. The fird houfe, which containeth all that part of Heaven' &otn the line where the figure one ftandeth, until! the figure- two, where the fecond houfe bcginneth. >（《Christian Astrology》·第一宫：问者本人与生命）
2. It hath fignification of the life of man,of the ftature, colour, complexion* forme and fhape of him that propounds the Que- dion, or is borne } in Eclipfes and great Con junctions, and sipon the © his annuall ingreffe into T $ it fignifieth the Com¬ mon people, or generall State of that Kingdome where the Fi~ gure is ere&ed.（《Christian Astrology》·第一宫：问者本人与生命）
3. And as it is the firfl houfe, it reprefents the head and face of man（《Christian Astrology》·第一宫：问者本人与生命）
4. The Confignificators of this houfe are T and T?; for as this houfe is the firft houfe, fo is T the firft Signe, and h the firft oi ‘the Planets,and therfore when h is but moderately well fortifi- ed,in this houfe,andin anybeneuolent afpeft of^ $ ®or 2> ,tt promifeth a good fober conftitution of body, and dually long life * 5 doth alfo joy in this houfe, becaufe it reprefents the Head, and he the Tongue, Fancy and Memory: when he is well dignified and pofited in this houfe, he produced! good Orators : it is called the Afcendant, becaufe when the © com- meth to the cufp of this houie* he alcends, or then aiifeth, and is vifible in our Horizon.（《Christian Astrology》·第一宫：问者本人与生命）
5. Of colours, it hath the White ; that is, if a Planet be in^ this houfe that hath fignification of white, the complexion of the Party is more pale, white or wan j or if you enquii e after the colour of the cloaths of any man, if his fignificatcr be ill the firft houfe, and in a Signe correfponding, the parties appa¬ rel! is white or gray, or fomewhat neer that colour, fo alio if the Qjefiion be for Cattle, when their Significators are found in this houfe, it denotes them to be of that colour or neer it:（《Christian Astrology》·第一宫：问者本人与生命）
6. fome blemilh in the face, or in that member appropriate to the Signe that then is upon the culp of the houle ; as if T be in the Afcendant, the mark, mole, or fcarre is without fade in the head or face * and if few degrees of the Signe afeend, the mark is in the upper part of the head ; if the middle of the Sign be on the cufp, the mole, mark or fear is in the middle of the face,or neeritj if the later degrees afeend, the face is blemifhed neec the chin,towards the neck: This I have found true in hundreds of examples.（《Christian Astrology》·第一宫：问者本人与生命）

## I：核心解释

1. 本 skill 只读《Christian Astrology》中「第一宫：问者本人与生命」所管的主题：问者、生命、身体、性情与来意。
2. R 节的原句是条件句：先说明每句在什么条件下说，再谈倾向；条件不齐时不把原文句子升级为现实结论。
3. 原书没写到的条件就写缺依据；古书中的评价语/断语标明是「书里这一类说法」，不落到具体人身上。

4. 版本边界：Christian Astrology 只取 Book I 基础与 Book II 问卦；Book III 本命法不在本 skill 范围内。

## A1：来源应用

- 先把用户问题拆成「对应哪一条 R 原句、需要哪些盘面/材料字段」，再逐条核对；缺项如实标缺。
- 只把原书条件与读法作为输出；不补写原书没有的改运/化解/超自然操作。

## A2：典型触发场景

1. 用户已经拿到卜卦占星的相关盘面/材料，问「第一宫：问者本人与生命」在书里到底怎么读。
2. 用户把「第一宫：问者本人与生命」里的一个条件当成必然结论，想核对原书说法。
3. 用户只问与「第一宫：问者本人与生命」有关的术语或句义，不需要排盘，只求原书依据。

## E：执行步骤

1. **闸门**：用户是否显式点名卜卦占星/卜卦盘/问事盘/时占盘/卜卦星盘；没有 → 不显示本 skill。
2. **分流输入**：只问「第一宫：问者本人与生命」的术语/句义 → 直接走第 3 步；要起盘 → 收齐所问之事、提问时刻（公历/农历+时区）、地点、已有星盘（上升、宫位、行星位置），缺项只列缺，不硬起盘。
3. **取原句**：从 R 节取与「第一宫：问者本人与生命」对应的原句，核对项：问者、生命、身体、性情与来意。引本周卦材料只取 Book I 基础或 Book II 问卦；Book III 本命章不得当作卜卦依据。R 无对应句 → 明说缺依据。
4. **判断**：按象征星、宫位主星、相位、接纳/尊贵逐项核对，给「成事/不成事/条件不足」的**倾向**，并标 R 编号；单一配置不单独定结论。
5. **收口**：具体问题给倾向 + 依据 + 边界；纯文本题给定义 + 条件 + 篇名；不承诺结果、不给应期、不替用户做决定。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 缺盘硬起盘 | 缺提问时刻/地点或星盘，却给上升与宫位结论 | 列缺项；只做「第一宫：问者本人与生命」的文本读法；不硬起盘 |
| 拿 Book III 本命章当卜卦依据 | 用本命寿夭/父母材料回答卜卦问题 | 退回 Book I/II 对应章；无原句就明说缺依据，不改用本命材料 |
| 单一象征星定论 | 只凭一颗象征星或一个相位就断成/不成 | 逐项核宫位主星、尊贵/接纳、相位与 Moon；给条件不足时就写条件不足 |
| 越界承诺/医疗判断 | 给复合/升职/疾病一定结果或应期 | 只给倾向与边界；医疗/法律/重大决定转给专业意见 |

**边界规则**：
1. 只给原书条件与倾向，不写「一定/必然/注定」，不给具体应期、终身断语或现实保证。
2. 不替用户做医疗、法律、投资、婚育或职业决定；不做改运/化解/超自然效果承诺。
3. 数据不足照实列缺；古书旧评价语标明是「书里这一类说法」，不落到具体人。


## 📖 练习手册

- 从本 skill 的 R 节选一条原句，写出它要求的盘面/材料条件，并标出你手上缺哪一项。
- 找一句书里的断语，改写成「原书在某条件下这样说」，不当作对某人的事实判断。

## 🚫 反例黑名单（不要做的事）

1. 只抓一个术语/一颗星/一句赋文就下整盘或现实结论。
2. 把「第一宫：问者本人与生命」之外的其他体系（八字、奇门、星座等）混进来解释。
3. 用古书断语给用户贴标签；编造原书没有的改运方法或出处。

## 灰色地带

- 原书同一主题有不同说法时，两说并列并各标篇名/出处，不替原书调停。
- 用户只给部分资料时，先区分文本问题与起盘问题；只有要落到具体盘面且资料不足时才停下要缺项。
