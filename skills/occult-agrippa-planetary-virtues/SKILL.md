---
name: occult-agrippa-planetary-virtues
description: 当用户显式请求西方秘学并问及「Agrippa·行星对应与隐秘品德」时使用；依据《Three Books of Occult Philosophy》中七行星对应、行星品德与属性的原书条件作答，只给书里读法、边界与可核对依据，不承诺结果、不替用户做决定。
input_schema:
  required: [user_message]
  optional: [question, planet_or_object, context]
output_schema:
  primary:
    perspective: string
    insight: string
    action: string
  secondary: [condition_match, missing_info]
---

# Agrippa·行星对应与隐秘品德

**来源**：`sources/agrippa-three-books.txt`（《Three Books of Occult Philosophy》）｜证据等级：firsthand（原书原话）/ reliable-secondary（可靠转述）/ inference（推断，须标注）｜速查表与工作纸：[references/occult-agrippa-planetary-virtues.md](references/occult-agrippa-planetary-virtues.md)

## 触发条件

**准入条件（语义触发）**：用户涉及象征对应、仪式感与节律、时机选择、行星意象、护符/符号象征、大宇宙与小宇宙共振、深度精神修炼，或出现「西方秘学、神秘学、魔法、仪式、Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa」等词时进入（术语问句算显式）。：只在用户显式要「西方秘学、Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa、Three Books of Occult Philosophy」时进入；术语问句算显式。泛化词（魔法、仪式、占星、星座、神秘学）单独出现不算；闸门没过整行不显示。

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
5. what things are under the power of Jupiter, aud are called jovial. Ree under 7upiter, amongft Elements, are the Aire : a- mongft humors, blood, and the fpirit of life, alfo aH things which refpect the encreafe, nourifhment, and vegetati- on of the life. Amongft tafts fuch as are fweet, and pleafant. Amoneft Metals, Tin, Silver, and Gold, by reafon of their temperatenefs: Among{t (tones, the Hyacinth, Beril, Saphir, the Emrald, green Jafper, and aiery colours : Amongft Plants and Trees,Sea-green,Garden Bafil Buglofs, Mace, Spike,Mints, Maftick, Elicampane, the Violet, Darnell, Henbane, the Po- plar tree, and thofe which are called lucky trees, as the Oke, the tree JEfculus, which is like an Oke, but much bigger, the Holm tree, the Beech tree, the Hafle tree, the Service tree, the white Fig tree, the Pear tree, the Apple tree, the Vine, the Plum tree, the Afb, the Dog. tree,and the Olive tree, and alfo - Alfo all manner of Corh,as Barley, Wheat,alfo Raifins, Licorith,Sugar, and all fach things whofe fweetnels Is manifeft, . and fubtile, partaking fomewhat of an aftringent, and fharp taft, as are Nuts, Almonds, Pine-apples, Filberds , Piftake Nuts, roots of Peony, Mirabolaus, Rhubarb, and Manna, Or- phews adds Storax. Amongft Animals fuch as have forne ftate- linefs, and wifdom inthem, and thofe which are mild, well trained üp, and of good difpofitions, as the Hart, Elephant, and thofe which are gentle,as the Sheep,and Lambs : Amongtt birds, thofé that are of a temperate complexion, as Hens, toge- ther with the Yolk of their Eggs. Alfothe Partridge, the Pheafant, the Swallow, the Pellican, the Cuckow, the Stork, birds given toa kind of devotion which are Emblemes of gra- titude. The Eagle is dedicated to 7upiter, the is the Enfigne of. Emperours,and an Embleme of Juftice,andClemency. Amonglt: fih, the Dolphin, the fifh called Anchia, the Sheath fi(h, by reafon of his devoutnefs.（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）
6. bat thin £5 are under tbe power of Mars,and ave called Martial, Hefe things are Martiall, amongft Elements, Fire, toge- ther with all aduft, and fharp things ; Amongft humours! Choller; alfo bitter tafts, tart, and burning the tongue; and caufing tears : Amongft Metals, Iron, and red Brafs; and all fiery, red, and fülphureous things : Amongít Stones the Dia- mond, Load(tone, the Blood-ftone, the Jafper, the ftone that confilts of divers kinds, the Amethift. Amongít Plants, and Trees, Hellebor, Garlick, Euphorbium, Cartabana, Armoni- ack, Radith, the Laurell, Wolfs. bane, *cammony, and all fach. as are poyfonous,by reafon of too much heat, and thofe which are befet round about with prickles, or by touching the skin, burn it, prick it, or make it fwell, as Cardis, the Nettle, Crow- foot, and füch as being eaten caufe tears, as Onyons, Afcolo- nia, Leeks, Muftardfeed, and all thorny Trees, and the Dog- tree, which is dedicated to AZars. And all fuch Animals asare warlike, ravenous, bold,and of clear fancy,as the Horfe,Male, Goat, Kid, Wolf, Libard, the wild Afs ; Serpents alfo, and Dragons full of difpleafure, and poyfon ; alfo all fuchasare offenfive to men, as Gnats, Flies, Baboon, by reafon of his anger. All Birds that are ravenous, devon; fleth, break bones, as the Eagle, the Faulcon, the Hawk, the Vultar; and thofe which are called the fatall Birds, as the Horn- Owl, the Scrich- Owl, Caftrels, Kites, and füch as are hungry,and ravenous,and fuch as make a noife in their {wallowing, as Crows, Daws, the , Pie, which above all the reft is dedicated to (Mars. And a- . monglt Fifhes, the Pike, the Darbell, the Fork-fith, the Fifh that hath horns like a Kam, the Sturgeon, the Glaucus, all which are great devuurers, and ravenous.（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）
7. then Solary things, or things under the power of theSun are, are, among{t Elements, the lucid fame ; in the humours, the purer blood, and fpirit of life; amonglt tafls, that which is uick,mixed with {weetnefs. Amongfít Merals, Gold by reafon ofits fplendor,and its receiving that from the Sun which makes it cordiall.（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）
8. What things are Lunary,or under the power of the Moon, "Hefe things are Lunaty,amongít che Elements,viz. the T Earth, then the Water, as well that of. the Sea, as of the Rivers and all moift things,as the moifture of Trees, and Ani- mals,efpecially they which are White, as the Whites of Eggs, fat fweat,flegme,and the fupeifluities of bodies. Amongft tafts, falt, and infipid * among{t Metals, Silver ; among/ít (tones, Cryfiall, the Silver Marcafite , and allthofe (tones that are White, and Greer.（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）
9. what things are under the power of Venus, and are called V ene- reall, Hefe things are under ez, amongft Elements, Aire,and Water; among(thumours, Flegm, with Blood, Spirit, and Seed ; amongft tafts, thofe which are fweet, unctuous,and among(t Metals, Silver, and Brafs, both yellow, and red; amongft Stones, the Berill, Chryfolite, Emrald, Sa- phir, green Jafper, the Corneola, the {tone Aetites, the Lazull {tone, Corall, and all ofa fair, vartous, white, and green Co- amongft Plants and Trees the Vervin, Violet, Maiden- haire, Valerian , which by the Arabian is called Phu ; alfo Thyme, the gum Ladanum, Amber- grife, Musk, Sanders, Cori- ander,and all fweet perfumes,and delightfull,and fweet fruits, as fweet Pears, Figs, Pomegranats, which the Poets fay weas;in Cyprus, firft fown by Venus.（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）
10. What things are under the power of Mercury,and are called Mer- curia. TT Binge under AZercury are thefe;amongft Elements, Wa- tet, although it movesall things indiftin@ly ; amongft humors, thofe efpecially which are mixed, as alfo the Animall fpirit; among(t taíts thofe that are various, ftrange; and mix- ed: amongft Metals, Quick. filver, Tin, the Silver Marcafite; amongft tones, che Emrald, Achates, red Marble, Topaze.and thofe which are-of divers colours,and ‘various figures naturally, & thofe that are artificiall,as glaís,& thofe which have a colour mixed with yellow, and green, Amongft Plants,and Trees,the Hazle; Five-leaved-grafs, the Hearb Mercury, Fumitary, Pimpernell ; Majoram, Parfly, and fach as have (horter and lefs leaves, being compounded of mixed natures, and divers . colours. Animals alfo, that are of quick fence, ingenious, ftrong, inconftant, fwift, and fuch as become eafily acquain- ted with men, as Dogs, Apes, Foxes, Weefels, the Hart, and Mule ; and all Animals that are of both fexes, and thofe which can change their Sex, as the Hare, Civet- Cat, and füch like. Amongft birds,thofe which are naturally witty,melodious, and inconftant, as the Linet, Nightingale, Blackbird, Thruth, Lark, the Gnat- fapper, the bird Calandra, the Parret, the Pie, the Bird Ibis, the bird Porphyrio, the black Betle with one horn. And amongft fifh;che fith called Troch us, which goes into himfelf, alfo Pourcontrell for deceitfulnefs, and Changeable- nefs, and the Fork fith for its induftry ; the Mullet alfo that (hakes off the bait on the hook with his raíle,（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）
11. M Oreoverwhatfoever is found in the whofe world 1s made À according to the governments of the Planets , and ac- cordingly receives its vertue. So in Fire the enlivening hight thereof is under the government of the Sun,the heat of it under Mars, in the Earth, the various fuperficies thereof under the Moon, and Mercury, andthe {tarry Heaven, the whole mafs of it under Saturne, but inthe middle Elements, Aire is under Jupiter, and Water the 74202, but being mixed are under Mercury, and Venus. In like manner naturall active caufes obferve the Sun, the matter the Moon, the fruitfulnefs of a&ive caufes Pupiter, the fruitfullnefs of the matter, Venus,the fudden effecting of any thing, 74275, and adLer- cury, that for his vehemency, this for his dexterity, and mani- fold yertue: But the permanent continuation of all things is afcribed to Saturne.（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）
12. Alfo amoneft Vegetables, every thing that bears fruit is from 7zpiter,and every thing that bears Flowers is from Venusall Seed,andBark is from Adercury,and all roots from Saturne, and all Wood from Z4zrs, and leaves from the Moon.（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）
13. Al beauty is from Vexus,. all ftrength from ars, and every. Planet rules, aud. difpofeth that which is like to it. Alfo in ftones,their weight; lamminefs, Slipticknefs is of Saturae; their ufe, and temperament of 7xpi- ter, their hardnefs from ars, their life fromthe Sum, their beauty and fairnefs from Venus, their occult vertue-from AZer- cury, their common ufe from the Loon.（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）
14. Oreover the whole Orb of-the Earth is diftributed by M Kingdoms, and Provinces to the Planets, and Signes:（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）
15. Under 7piter with Sagittarius are Tufcana, Celtica, Spaine, and happy Arabia : under him with Pifces, ate Lycia, Lydia, Cilicia, Pamphylia, Paphlagonia, Nafamonia, and Lybia. cars with Aries governs Britany, France, Germany, Baftarnia,the lower parts of Syria, Idumes, and Judea: with Scorpio, he rules Syria, Comagena, Cappado- cia, Metagonium;Mauricania;and Getulia.（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）
16. The Sau with Leo.go- verns Italy, Apulia, Sicilia,Phenicia,;Chaldea,& the Orchenians, Venus with Taurus governs the fles Cyclades,che Seas. of litfe Afia, Cyprus, Parthia, Media; Perfia : but with Libra fhe com- mands the people of the Ifland Dractia, of ‘Cafpia, of Seres, of Thebais, of Oafis, andof Troglodys. Mercury. with Gemini, rüles:Hircania, Armenia, Mantiana , Cyrertaica.,..Marmarica, and the lower Egypt : but with Virgo, Greece, Achaia, Creta, Babylon, Mefopotamia, Affyria, and Ela, whence they of that placeare in Scripture called Elamites.（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）
17. The AZoon with (ancer governs Bithivia, Phrygia,Colchica, Numidia A- frica, Carthage, and all Carchedonta.（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）
18. But he which knows howto compare -thefe divifi- ons of Provinces according to the divi(ions of the Stars, with the Miniftery of che ruliag Intelligencies, anc bleffings of the Tribes of Ifrael, che lotsofthe Apoftles, and eypicallfeales of the facred Scripture,(hall be able to obtain great and prophe- ticall oraclés concerning every Region, of things to come.（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）
19. He like.confideration is to be had in all things concern- ing the figures of the fixed Stars: fo they will have the Terreftiall Ram to be under the rule of the Celeftiall Aries: and the Terreftiall Bull, and Ox to be under the Celeftiall Taurus. So alfo that Cancer (hould rule over Crabs, and Leo - over Lyons : Virgo over Virgins, and Scorpio over Scorpions. Capricorn over Goats, Sagittarius over Horfes, and Pifces over Fifhes. Alfo the Celeftiall 77/2 over Bears, Hydra over Serpents, and the Dog-{tar over Dogs, and fo of the ret.（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）
20. Apuleius diftributes certain and peculiar Hearbs to the Signes, and Planets, viz, to Aries the Hearb Sange , to Zaurus Ver- vine that grows ftraight,to Gemini Vervine that growes bend- ing, to Cancer Comfrey, to Leo Sowbread, to Virgo Calamint, to Libra Mug-wort, to Scorpio Scorpion-grafs, to Sagittarius Pimpernell, to Capricorn the Dock , to Aquarius Dragon- wort, to P;f/ces Hart-wort. And tothe Planets thefe,viz. to Saturne Sen-green, to Jupiter Agrimony, to AZars Sulphur- wort, to the 577 Marygold, to Venus Wound-wort, to AZer- exry Mulleine, to the AZoon, Peony.（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）
21. But Hermes, whom A/- bertus follows, diftribures to the Planets thefe,viz. to Saturae the Daffodil!, to 7zpiter Henbane, to AZars Rib-wort, to the Sun Knotgrafs, to Venus Vervine, to Afercary Cinquefoile, to the A4oon, Goof foot.（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）
22. Moreover I will according to the doctrine of Hermes, and Thebit reckon up fome of the more eminent Stars, whereof the firít is called thehead of e-Z/gol, and a- mongtt (tones, rules over the Diamond, amongi{t Plants, black Hellebor,and Mugwort.（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）
23. Stars,which amongft ftones, rule over Cryftall, and the ftone Diodocus; amongft Plants, the Hearb Diacedon, and Frankin- cenfe , and Fennill: and amongft Metals, Quick-filver.（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）
24. The third isthe Star e4/deboran', which hath under it, amongft ftones, the Carbuncle, and Ruby : amongft Plants, the Milky Thiftle, and Matry-filva. The fourth is called the Goat-Star, which rules,amongft (tones, the Saphir, amongft Plants, Hore- hound, Mint, Mugwort, and Mandrake. The fifth is called the great Dog. ftar, which amongft ftones, rules over the Berill : a- mongft Plants, Savin, Mugwort, and Dragonwott : and a- monet Animals the tongue of a Snake.（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）
25. The fixth is called the leffer Dog (tar, and amongft ftones, rules over Achates ; a- mongft Plants the Flowers of Marigold, and Penyroial. . The feventh is called the Heart of the Lyon, which amongft ftones, rules overthe Granate ; amongft Plants,Sallendine,Mugwort, and Maftick.（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）
26. The eighth is the Taile ofthe leffer Bear, which amongtt (tones,rules over the Loadítone,amongft Hearbs,Suc- cory, whofe leaves, and Flowers turn towards the North, alfo Mugwort, and the flowers of Perwinckle; and amongft Ani- mals the tooth of a Wolf, - The ninth is called the Wing of the Crow, under which;amongft ftones, are fuch ftones as are of the Colour of the black Onyx ftone : amongft Plants the Bur, Quadraginus, Henbane,and Comfrey ; and amongft Animals the tongue of a Frog.（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）
27. The tenth is called Spica, which hath under it, amongft ftones, the Emrald : amongft Plants, Sage, Trifoile, Perwinkle, Mugwort, and Mandrake. The eleventh is called Alchamech, which amongft ftones, rules over the Jaf-- per: amongft Plants the Plantain. The twelfth is called El- pheia, under this, amongft.ftones, is the Topaze ; amonatt Plants, Rofemary, Trifoile,and Ivy.（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）
28. The chirceenth is called the Heart of the Scorpion, under which,amongit ftones, is the Sardonius, and Amythift; amongft Plants long Ariltolochy, and Saffron. The fourteenth is: the Falling Vultur, under which,amongft ftones,is the Chryfolite : amongft Plants Succo- ry,and Fumitary. The fifteenthisthe aile of Capricorn.un- der which,amongft {tones,is the Chalcedone : amongft Plants, Majoram, Mugwort, and Nip, and the root of Mandrake,（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）
29. Moreover this we muft know,that every ftone,or Plant, or A- nimall, or any other thing is not governed by one Star alone, but many of them receive influence, not feparated, but con- joyned, from many Stars.（《Three Books of Occult Philosophy》·Agrippa·行星对应与隐秘品德）


## I：核心解释

1. 本 skill 只读《Three Books of Occult Philosophy》中「Agrippa·行星对应与隐秘品德」所管的主题：七行星对应、行星品德与属性。
2. R 节的原句是文本陈述或条件：先说明书中在讲什么、适用条件是什么，再谈倾向；不要把每句都读成条件句，也不把文本陈述升级为现实结论。
3. 原书没写到的条件就写缺依据；古书中的评价语/断语标明是「书里这一类说法」，不落到具体人身上。

4. 版本边界：Picatrix 用 Source Library AI 英译 v1.0.0（未经审校）；Agrippa 用 1651 年 OCR 文本；两书并陈，说法不同各标出处。

## A1：来源应用

- 先把用户问题拆成「对应哪一条 R 原句、需要哪些文本/材料字段」，再逐条核对；缺项如实标缺。
- 只把原书条件与读法作为输出；不补写原书没有的改运/化解/超自然操作。

## A2：典型触发场景

1. 用户已经拿到西方秘学的相关文本/材料，问「Agrippa·行星对应与隐秘品德」在书里到底怎么读。
2. 用户把「Agrippa·行星对应与隐秘品德」里的一个条件当成必然结论，想核对原书说法。
3. 用户只问与「Agrippa·行星对应与隐秘品德」有关的术语或句义，不需要排盘，只求原书依据。

## E：执行步骤

**输入→输出表**：
| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门 | 用户原话 | 是否进入 |
| 2 做文本对应 | 行星名/事物 | 该行星的对应与品质 |
| 3 区分性质与意义 | 对应结果 | 文本品质/不扩为命运结论 |
| 4 出处与版本 | R 句 | 篇名/OCR 截断/缺章提示 |
| 5 收口 | 对应表与边界 | 表格/原句/缺项/不操作 |

1. **过闸门**　输入：用户原话 → 输出：是否进入 + 所问行星/恒星/具体事物。
   - 核对用户是否显式点名 Agrippa/阿格里帕/Three Books of Occult Philosophy/西方秘学；没有 → 整行不显示。
   🔴 **CHECKPOINT**：泛化词（行星、魔法、占星、星座）单独出现不激活；现代占星本命盘解读不走本 skill。

2. **只做文本对应**　输入：行星名/恒星名/具体事物 → 输出：对应 R 段落与门类归属表（速查见 [references/occult-agrippa-planetary-virtues.md](references/occult-agrippa-planetary-virtues.md) §A–§B）。
   - 按 R 的 Saturn(R4) / Jupiter(R5) / Mars(R6) / Sun(R7) / Moon(R8) / Venus(R9) / Mercury(R10) 顺序，按需逐颗列「元素、体液、味道、金属、石头、植物、动物」对应；只问一颗时只引该行星段，不混其他行星。
   - 问七智灵/七香料：引 R2（七行星智灵）与 R3（七香料复方）；问多星共治：引 R1、R29（一物常受多星联合影响）。
   - 问万物分工、植物部位、石头品德与地域：按需引 R11（自然因与元素归属）、R12（植物部位）、R13（美/力与石头品德）、R14–R18（行星与星座对应地域及地域神谕说）。
   - 问恒星与药草表：按需引 R19（地上动物对应天星）、R20（Apuleius 星座/行星药草表）、R21（Hermes/Albertus 药草表）、R22–R28（Algol、Pleiades、Aldebaran、Goat-Star、大小犬星、狮心、小熊尾、乌鸦翼、Spica、Alchamech、Elpheia、天蝎心、Falling Vulture、摩羯尾等十五恒星对应）。
   🔴 **CHECKPOINT**：严禁把行星对应写成现代因果、人格诊断或医疗用药指南。

3. **区分性质与意义**　输入：对应结果 → 输出：文本归类表（填写入 [references/occult-agrippa-planetary-virtues.md](references/occult-agrippa-planetary-virtues.md) §C2）+ 边界隔离。
   - R 给出的是古代自然哲学中的归类与品质；用户问「土星代表什么」时，只列 R4/R11–R13 的 Saturnine 事物与品质，不扩展到 R 没有的心理/命运结论。

4. **出处与版本标注**　输入：已选 R 句 → 输出：Book I 篇名 + 1651 OCR 拼写/截断提示。
   - Agrippa 用 1651 OCR 文本，尽量给 Book I + 篇名（无法确认不补造），重要处回页图核；保留 OCR 原拼写（如 `AZars`、`7upiter`、`c/Mcez`）与截断提示。

5. **收口成文与边界核查**　输入：对应表 + 原句 + 缺项 → 输出：速览 + 行星对应表 + 原句 + 缺项 + 边界与可打勾行动。
   🛑 **CHECKPOINT**：用户要求由行星对应推导护符制作、配药剂量、择时开运或召唤智灵时，必须停在文本对应层，绝不提供操作步骤或效果承诺。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

**完整输出样例（假设问题：土星对应什么？）**：
- perspective：这是单一行星对应的文本题，只引 R4 的 Saturnine 段，不展开其他六颗，也不把对应当因果或医疗诊断。
- insight：R4 说 Saturnine 在元素中为 Earth/Water，在体液为 black Choller，在味道为 tart/dead，在金属为 Lead（以及因重量而归入的 Gold）；引文按 1651 OCR 保留原拼写。
- action：若问现实命运或健康诊断，说明越界；可回查 Book I 与 1651 OCR（重要处回页图核）。
- condition_match：已核 R4 Saturnine 对应；missing_info：其他行星对应未问，不展开。
自然语言答段：按 Agrippa 的 R4，Saturnine 包括 Earth、Water、black Choller、tart/dead 味道，以及 Lead 等金属。这是文本对应表，不是土星致贫/致病或人格诊断，也不推出护符/择时操作。
（不把对应当因果、不补造象征意义。）

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把对应关系当因果 | 「土星导致贫穷/疾病」 | 只说书里把某类事物归为 Saturnine；不作现代因果判断 |
| 漏一颗或混两颗 | 只给六颗，或把金星对应给水星 | 按 R 七段逐颗核对；缺者标缺，不挪借 |
| 补造 R 没有的象征意义 | 给心理、命运、医疗结论 | 只引 R 的品质/事物对应 |
| 给仪式/护符操作 | 由对应推导做护符、择时 | 只作历史文本解释，不给操作步骤 |

**如果 X 失败 → Y**：
- 如果把对应关系当因果 → 只说书里把某类事物归为 Saturnine；不作现代因果判断。
- 如果漏一颗或混两颗 → 按 R 七段逐颗核对；缺者标缺，不挪借。
- 如果补造 R 没有的象征意义 → 只引 R 的品质/事物对应。
- 如果给仪式/护符操作 → 只作历史文本解释，不给操作步骤。


**边界规则**：
1. 只给文本对应与历史读法，不写「一定/必然/注定」，不承诺超自然效果。
2. 不替用户做医疗、法律、投资或职业决定。
3. R 缺 Book/Chapter 或完整句时，明说缺依据，不补造。
**自查清单**：
- [ ] 是否显式点名 Agrippa/西方秘学？
- [ ] 是否按所问行星的 R 段落核对（问一颗只展开该段，问七颗才并列）？
- [ ] 是否不把对应关系当因果或医疗用药指南？
- [ ] 是否标明 OCR 截断、缺 Book/Chapter？

**安全兜底**：涉及就医、用药、危机、法律或重大财产决定时，只做提醒与陪伴，不做诊断或代替专业意见。

## 📖 练习手册

1. **单星拆表**：任选一颗行星（如 Mars 或 Venus），从 R6 或 R9 中按「元素 / 体液 / 味道 / 金属 / 石头 / 植物 / 动物」七栏抄录，并补充 R2 智灵与 R3 香料。
2. **多星共治核对**：读 R1 与 R29，举出两个受两颗以上行星或恒星共同管辖的例子（如 Coriander、Dog、Gold），说明为何不能用「一物唯一属一星」来简答。
3. **两家药草表对照**：对比 R20（Apuleius）与 R21（Hermes/Albertus）对七行星药草的分配差异，练习「两说并列、各标出处」的写法。
4. **恒星反查**：从 R22–R28 中找出 Algol、Spica、Heart of the Lyon 各自对应的宝石与植物，标出 1651 OCR 拼写特征。
5. **误读改写**：把「黑胆汁和铅都属土星，所以土星重的人一定抑郁贫穷」改写成符合本 skill 边界的文本读法。

## 🚫 反例黑名单（不要做的事）

1. 把行星归类表当成现代因果或医疗/人格诊断（「土星导致贫穷/抑郁」「吃火星草药治病」）。
2. 把七行星对应混搭挪借（如把金星的铜或木星的锡张冠李戴给水星），或漏掉 R1/R29 的多星共治说明。
3. 将 Apuleius（R20）与 Hermes/Albertus（R21）不同的药草表私自合并或删去其一。
4. 凭记忆为 R 节未载的现代宝石/草药编造行星归属，不标「R 节未载」。
5. 由行星香料（R3）、智灵名（R2）或恒星对应（R22–R28）推导出护符制作、焚香召唤或择时操作步骤。
6. 混入现代心理占星的性格描述、八字五行或 Picatrix 未标出处的对应表。

## 灰色地带

- **同一物品分属多星（如 Gold 兼属土/木/日）**：R4 因重量把金归土星、R5 因中和归木星、R7 因光辉归太阳；回答时按各自理由并列说明，并引 R29 解释多星共治，不强行裁定唯一归属。
- **Apuleius 与 Hermes/Albertus 药草表不同（R20 vs R21）**：书内本就并列引述不同古家说法；回答时并列呈现并各标源头，不替 Agrippa 选边。
- **R18 的地域神谕与 R2 的七智灵名**：只作 Book I 文本记载的宇宙对应结构呈现，不扩写为国家命运预测或 Book III 的智灵召唤仪式。
- **1651 OCR 严重变形字（如 `AZars`、`7upiter`、`c/Mcez`）**：引文保留原 OCR 形态并可在括号内附现代对照拼写，重要判定注明须回页图复核。
