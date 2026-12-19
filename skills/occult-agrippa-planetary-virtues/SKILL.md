---
name: occult-agrippa-planetary-virtues
description: 当用户显式请求西方秘学并问及「Agrippa·行星对应与隐秘品德」时使用；依据《Three Books of Occult Philosophy》中七行星对应、行星品德与属性的原书条件作答，只给书里读法、边界与可核对依据，不承诺结果、不替用户做决定。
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

# Agrippa·行星对应与隐秘品德

**来源**：`sources/agrippa-three-books.txt`（《Three Books of Occult Philosophy》）｜证据等级：firsthand（原书原话）/ reliable-secondary（可靠转述）/ inference（推断，须标注）

## 触发条件

⛔ **硬闸门（先看这条）**：只在用户显式要「Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa、Three Books of Occult Philosophy」时进入；术语问句算显式。泛化词（魔法、仪式、占星、星座、神秘学）单独出现不算；闸门没过整行不显示。；闸门没过整行不显示。

**应该触发**：
- 请用西方秘学讲讲「Agrippa·行星对应与隐秘品德」这条怎么看，原书依据是什么？
- 我在看西方秘学，问题落在「七行星对应、行星品德与属性」，你能按原书条件帮我理一遍吗？

**不应触发**：
- 只报时间、地点或泛化词，没有显式点名西方秘学 → 不激活本 skill。
- 要八字、六壬、奇门、紫微、风水、星座等其他体系结论，或要求断终身、诊断、替人做重大决定 → 不激活本 skill。

## R：原文锚点

1. the Sua; but Maftick is alfo under the Heart of the Lyon, and Mint under the Goat-ftar: Hellebor is dedicated to Mars, iit and the Head of Algol, Moffe, and Sanders, to the Sum, and t€ Venus : Coriander to F'eazus, and Saturne, Amongft Animals, the Sea Calf isunder the Suz, and Jupiter ; The Fox, and Ape m5 under Saturne, and Mercury ; and Domefticall Dogs under hüj- Afercury, and the c/Mcez.（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）
2. over Saturn is fet an intelligence called Oriphiel; over Jupiter Zachariel; over Mars Zamael ; over the Sun Michael; over Venus Anael.; over Mercury Raphael ; over the Moon Gabriel.（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）
3. that which is compounded of the feven Aromaticks, according to the powers of the feven Planets, for it receives from Saturne, Pepper-wort, from 7upiter, Nutmeg, from AZars, Lignum- aloes, from the Sun, Maltick, from Venus Saffron, from Mercury, Cinnamon , and from the AZoon, the Myrtle...（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）
4. What things are Saturnine,or under the power of Saturne. d things, amongft Elements, are Earth , and’ alfo , J Water: amongft humors, black Choller that is moiít, as well natural,as adventitious,adultCholler is excepted. Amongft tafts, foure, tart, and dead. Amongít Metals, Lcad, and Gold, by reafon of its weight, and the golden Marcafite.（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）
5. what things are under the power of Jupiter, aud are called jovial. Ree under 7upiter, amongft Elements, are the Aire : a- mongft humors, blood, and the fpirit of life, alfo aH things which refpect the encreafe, nourifhment, and vegetati- on of the life. Amongft tafts fuch as are fweet, and pleafant. Amoneft Metals, Tin, Silver, and Gold, by reafon of their temperatenefs:（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）
6. bat thin £5 are under tbe power of Mars,and ave called Martial, Hefe things are Martiall, amongft Elements, Fire, toge- ther with all aduft, and fharp things ; Amongft humours! Choller; alfo bitter tafts, tart, and burning the tongue; and caufing tears : Amongft Metals, Iron, and red Brafs; and all fiery, red, and fülphureous things : Amongít Stones the Dia-（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）
7. then Solary things, or things under the power of theSun are, are, among{t Elements, the lucid fame ; in the humours, the purer blood, and fpirit of life; amonglt tafls, that which is uick,mixed with {weetnefs. Amongfít Merals, Gold by reafon ofits fplendor,and its receiving that from the Sun which makes it cordiall.（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）
8. What things are Lunary,or under the power of the Moon, "Hefe things are Lunaty,amongít che Elements,viz. the T Earth, then the Water, as well that of. the Sea, as of the Rivers and all moift things,as the moifture of Trees, and Ani- mals,efpecially they which are White, as the Whites of Eggs, fat fweat,flegme,and the fupeifluities of bodies. Amongft tafts, falt, and infipid * among{t Metals, Silver ; among/ít (tones, Cryfiall, the Silver Marcafite , and allthofe (tones that are White, and Greer.（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）
9. what things are under the power of Venus, and are called V ene- reall, Hefe things are under ez, amongft Elements, Aire,and Water; among(thumours, Flegm, with Blood, Spirit, and Seed ; amongft tafts, thofe which are fweet, unctuous,and among(t Metals, Silver, and Brafs, both yellow, and red; amongft Stones, the Berill, Chryfolite, Emrald, Sa- phir, green Jafper, the Corneola, the {tone Aetites, the Lazull {tone, Corall, and all ofa fair, vartous, white, and green Co- amongft Plants and Trees the Vervin, Violet, Maiden- haire, Valerian , which by the Arabian is called Phu ; alfo Thyme, the gum Ladanum, Amber- grife, Musk, Sanders, Cori- ander,and all fweet perfumes,and delightfull,and fweet fruits, as fweet Pears, Figs, Pomegranats, which the Poets fay weas;in Cyprus, firft fown by Venus.（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）
10. What things are under the power of Mercury,and are called Mer- curia. TT Binge under AZercury are thefe;amongft Elements, Wa- tet, although it movesall things indiftin@ly ; amongft humors, thofe efpecially which are mixed, as alfo the Animall fpirit; among(t taíts thofe that are various, ftrange; and mix- ed: amongft Metals, Quick. filver, Tin, the Silver Marcafite; amongft tones, che Emrald, Achates, red Marble, Topaze.and thofe which are-of divers colours,and ‘various figures naturally, & thofe that are artificiall,as glaís,& thofe which have a colour mixed with yellow, and green, Amongft Plants,and Trees,the Hazle; Five-leaved-grafs, the Hearb Mercury, Fumitary, Pimpernell ; Majoram, Parfly, and fach as have (horter and lefs leaves, being compounded of mixed natures, and divers . colours. Animals alfo, that are of quick fence, ingenious,（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）

## I：核心解释

1. 本 skill 只读《Three Books of Occult Philosophy》中「Agrippa·行星对应与隐秘品德」所管的主题：七行星对应、行星品德与属性。
2. R 节的原句是条件句：先说明每句在什么条件下说，再谈倾向；条件不齐时不把原文句子升级为现实结论。
3. 原书没写到的条件就写缺依据；古书中的评价语/断语标明是「书里这一类说法」，不落到具体人身上。

4. 版本边界：Picatrix 用 Source Library AI 英译 v1.0.0（未经审校）；Agrippa 用 1651 年 OCR 文本；两书并陈，说法不同各标出处。

## A1：来源应用

- 先把用户问题拆成「对应哪一条 R 原句、需要哪些盘面/材料字段」，再逐条核对；缺项如实标缺。
- 只把原书条件与读法作为输出；不补写原书没有的改运/化解/超自然操作。

## A2：典型触发场景

1. 用户已经拿到西方秘学的相关盘面/材料，问「Agrippa·行星对应与隐秘品德」在书里到底怎么读。
2. 用户把「Agrippa·行星对应与隐秘品德」里的一个条件当成必然结论，想核对原书说法。
3. 用户只问与「Agrippa·行星对应与隐秘品德」有关的术语或句义，不需要排盘，只求原书依据。

## E：执行步骤

1. **闸门**：用户是否显式点名 Picatrix/占星魔法/行星护符/魔法方阵/阿格里帕/Agrippa/Three Books of Occult Philosophy；没有 → 不显示本 skill。
2. **分流输入**：本 skill 处理「Agrippa·行星对应与隐秘品德」的文本问题；给问题与文本范围（Book/Chapter）即可。只有涉及择时或行星时刻时才要时间地点，并说明是否具备排盘条件；不把文本题当起盘题。
3. **取原句**：从 R 节取对应原句，核对项：七行星对应、行星品德与属性。标明是《Picatrix》还是《Three Books of Occult Philosophy》与 Book/Chapter；Picatrix 为 Source Library AI 英译 v1.0.0（未经审校），Agrippa 为 1651 年 OCR 文本（重要处回页图核）；两书说法不同各标出处。
4. **分界**：把「书里说法」与「现代事实」分开，把「文本条件」与「现实操作」分开；不把配方当现实操作指令，不承诺超自然效果。
5. **收口**：文本题给定义/条件/卷章 + 版本边界；只有用户明确要落到现实行动且属安全可核对范围时才给一项核对动作。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把 AI 英译/OCR 残片当原典 | 把 Picatrix 的 AI 英译或 Agrippa 的 OCR 残句当作校勘原句 | 标明版本（Picatrix AI 英译 v1.0.0 / Agrippa 1651 OCR）；断句回页图核或换完整句 |
| 空卷/章节错配 | 引用与「Agrippa·行星对应与隐秘品德」无关的 Book/章节 | 回到 R 节与对应 Book/Chapter；无原句就明说缺依据 |
| 两书混为一句 | 把 Picatrix 与 Agrippa 的说法合成同一句 | 各标出处并列；两书不同不替它们调停 |
| 把文本配方当操作指令 | 给用户可执行的护符/仪式步骤或灵验承诺 | 只做历史文本解读；不把配方当现实操作，不承诺超自然效果 |

**边界规则**：
1. 只给原书条件与倾向，不写「一定/必然/注定」，不给具体应期、终身断语或现实保证。
2. 不替用户做医疗、法律、投资、婚育或职业决定；不做改运/化解/超自然效果承诺。
3. 数据不足照实列缺；古书旧评价语标明是「书里这一类说法」，不落到具体人。


## 📖 练习手册

- 从本 skill 的 R 节选一条原句，写出它要求的盘面/材料条件，并标出你手上缺哪一项。
- 找一句书里的断语，改写成「原书在某条件下这样说」，不当作对某人的事实判断。

## 🚫 反例黑名单（不要做的事）

1. 只抓一个术语/一颗星/一句赋文就下整盘或现实结论。
2. 把「Agrippa·行星对应与隐秘品德」之外的其他体系（八字、奇门、星座等）混进来解释。
3. 用古书断语给用户贴标签；编造原书没有的改运方法或出处。

## 灰色地带

- 原书同一主题有不同说法时，两说并列并各标篇名/出处，不替原书调停。
- 用户只给部分资料时，先区分文本问题与起盘问题；只有要落到具体盘面且资料不足时才停下要缺项。
