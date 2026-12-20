# 蒸馏计划 · 卜卦占星（horary）

维度：**卜卦占星**（象征层）｜前缀 `horary-*`｜入口 skill `horary-hub`
来源：`sources/christian-astrology.txt`（只准从这里抄引文）；`sources/tetrabiblos-ashmand.txt`（托勒密《Tetrabiblos》Ashmand 英譯，理論參考來源，未自動新增 skill）
规矩：`distill/horary/STYLE.md`；骨架：`templates/skill-template/SKILL.md`。
说明：本 PLAN 的引文清单由源文本按主题关键词筛出 3 条候选并回书核验；行号是 1-based 源行号，供内部核对，不写出处。

## 一、skill 拆分（15 个原子 + 1 个 hub = 16 个）

| # | slug | 标题 | 源定位 | 核心内容 |
|---:|---|---|---|---|
| 1 | `horary-fundamentals` | 基础：黄道十二宫、七政、宫位与相位 | Book I（基础篇） | 星座、行星、宫位、相位与基础判断语言 |
| 2 | `horary-dignities-significators` | 尊贵、接纳与象征星 | Book I–II | 本质/偶然尊贵、接纳、象征星与月亮 |
| 3 | `horary-judgement-method` | 问卦总则：起盘、考量与判断次序 | Book II（问卦篇） | 起盘、问卦条件、判断次序、成事/不成事 |
| 4 | `horary-house-1-life` | 第一宫：问者本人与生命 | Book II·第一宫 | 问者、生命、身体、性情与来意 |
| 5 | `horary-house-2-riches` | 第二宫：财帛与所有物 | Book II·第二宫 | 财帛、动产、金钱与得失 |
| 6 | `horary-house-3-brethren` | 第三宫：兄弟、短途与消息 | Book II·第三宫 | 兄弟姐妹、近亲、短途、消息与谣言 |
| 7 | `horary-house-4-parents-lands` | 第四宫：父母、土地与家宅 | Book II·第四宫 | 父母、田产、房屋、城市、矿藏与结局 |
| 8 | `horary-house-5-children` | 第五宫：子女、使者与宴乐 | Book II·第五宫 | 子女、孕产、使者、消息、宴乐 |
| 9 | `horary-house-6-sickness` | 第六宫：疾病、仆役与小牲畜 | Book II·第六宫 | 疾病、仆役、小牲畜与劳作 |
| 10 | `horary-house-7-marriage` | 第七宫：婚姻、诉讼与对手 | Book II·第七宫 | 婚姻、诉讼、战争、偷盗与对手 |
| 11 | `horary-house-8-death-dowry` | 第八宫：死亡、嫁妆与债务 | Book II·第八宫 | 死亡、嫁妆、债务与他人物品 |
| 12 | `horary-house-9-journeys` | 第九宫：长途、宗教与梦 | Book II·第九宫 | 长途旅行、宗教、学问、梦境 |
| 13 | `horary-house-10-preferment` | 第十宫：官禄、名誉与升迁 | Book II·第十宫 | 官禄、名誉、职位、王国与升迁 |
| 14 | `horary-house-11-friends` | 第十一宫：朋友、希望与议会 | Book II·第十一宫 | 朋友、希望、议会与支持者 |
| 15 | `horary-house-12-imprisonment` | 第十二宫：监禁、隐藏敌人与大牲畜 | Book II·第十二宫 | 监禁、隐藏敌人、大牲畜、巫术 |
| 16 | `horary-hub` | 卜卦占星总入口 | 全篇 | 硬闸门、输入检查、路由与边界；建骨架后按下方设计填全 |

## 二、入口 hub 设计

- **硬闸门**：只在用户显式要「卜卦占星、卜卦盘、问事盘、时占盘、卜卦星盘」时进入；术语问句算显式。泛化词（占星、星盘、星座、运势、出生信息）单独出现不算；闸门没过整行不显示。
- **输入**：所问之事、提问时刻（公历/农历、时区）、地点；已有星盘（上升、宫位、行星位置）一并给出。缺项先说明缺什么，不硬起盘。
- **范围**：Book 1 基础 + Book 2 问卦（十二宫）；Book 3 本命法不与托勒密星盘重复蒸馏，只作互译参考。
- **输出**：按象征星、宫位主星、相位/接纳/尊贵给「成事/不成事/条件不足」的倾向 + 原书依据 + 一条可核对的行动；不承诺结果、不替用户做决定。

## 三、引文回书核对清单（每个 skill 3 条候选；写 R 节时逐条回书核，未命中就改引文）

| # | skill | 候选原句（源行号） |
|---:|---|---|
| 1 | `horary-fundamentals` | L25891「the bodies or afpeCts of the good or ill Planets, or to their onsmop forc^」；L183「unfolds the nature of the Houfes, of the Planets, of the Signes of the」；L2454「In the Zodiack he hath two of the twelve Signs for his Hou- zj ur s'」 |
| 2 | `horary-dignities-significators` | L11715「Reception of the difpofition of the Significators, viz. of the」；L11450「where they are Significator-s’ without reception, they put forward the」；L14718「was no Reception betwixt the fignificatorSytherefore that appli¬」 |
| 3 | `horary-judgement-method` | L15572「man. The querent is ftill fignified by the Lord of the afcendant」；L7123「IT’* firft tiecefTary for more exa& judgement in this queftion,」；L12636「venth be in the afcendant, tlie querent is Thief; this will hold J father and」 |
| 4 | `horary-house-1-life` | L15520「or fhortnefie of the querents life if time give you leave * fee if」；L11741「bereave the querent of Life ere the Marriage, or the qutfiled hath」；L15496「the firft doth (ignifie the life and body of the querent, and not」 |
| 5 | `horary-house-2-riches` | L438「vet not an eft tte 3 give freely to the poor both money and judgment. kt no worldly」；L12225「pdy concerns- nor m the fecond houfe, the. thing loft or miicarricd fhalJ not」；L14656「of money,'if they are ill dignified,8cc. and fo doc in. all the refh, *」 |
| 6 | `horary-house-3-brethren` | L673「Of the third houfe3 viz. of Brethren3Sifters3Kinred3fliort Journeys.」；L1725「third houfe, . In thefeventh little column over againft the former number」；L20346「not help full, rather enemies: SI. or zs in the firft, the Brethren」 |
| 7 | `horary-house-4-parents-lands` | L8117「.. If you find in the fourth houfe the two Infer tunes, very pd- Houfe or land」；L14025「A4'Flatlet in If'both the Lords, viz. of the iiril and feventh, be in the」；L11580「third, from Kinred • in the fourth? from Father? or by Lands, &c. in the」 |
| 8 | `horary-house-5-children` | L21731「Native will dye without having Children, [or if any be borne, . they dye」；L21783「eighth, or in a bad afield of the In fort urns, fils the Children, &c.」；L20006「Children male and female. Gifts y curious dpfarell, Banquets, Playes,」 |
| 9 | `horary-house-6-sickness` | L736「Of the fixt Houfe, and its queftions, viz. of SicknefTe, Servants^」；L5326「twelfth her Sickneffe and'Servants, the firft Houfe her Sweet¬」；L21075「ed Signet, the Natives Servants f tove jfbeeves, unfaithfnlly&c. a for*」 |
| 10 | `horary-house-7-marriage` | L12678「lord of the feventh houfe. then hath the party Jofl the thing or」；L5142「the feventh houfe generally hath fignification of the Artift.」；L8935「d* in the Signe of the feventh Houfe, (he is newly conceived to other tefii-」 |
| 11 | `horary-house-8-death-dowry` | L20018「Death of people, Dowry or Joynture of the Wife, ESiate of Women,」；L23222「afflitted befiaes, &c. (hewes violent death: But if he be not naturally a- ■」；L18834「your Significators, and not pronounce death rafhly. If the 3) be befieged」 |
| 12 | `horary-house-9-journeys` | L20021「Religion,ot Godlineffe, Se3s of Religion, Dreames, long Journeys」；L22054「' $ in the ninthy converts the Native from one Religion to another.」；L3480「k peregrine or anc^ malice,litt-le caring for theChurch or Religion 5 its a foule」 |
| 13 | `horary-house-10-preferment` | L24335「generall Bufineffe, gives Preferment and Honour by Learning,」；L20032「profit arifing by Office or Preferment y Hope yCom forty Promotion by com¬」；L16647「Of Government, Office, Dignity, Preferment, or any place of Command」 |
| 14 | `horary-house-11-friends` | L1030「Eleventh Houfe, viz. Houle of Friends, Hope, Subftance of Kings.」；L22836「bnt indifferency or moderate F riendfhip, or littie hope or ex¬」；L23828「encreafe of Eftate, new and eminent Friends of great account, of ® .」 |
| 15 | `horary-house-12-imprisonment` | L1035「Of the twelft Houfe, viz. Imprifonment, Great Cattle, Witchery,」；L12354「in the twelfth houfe, the Lord of the feventh in the twelfth, reUraint.」；L23086「will be afflitted with perpetuall Sickneffe or Imprifonment. ^」 |
| 16 | `horary-hub` | 入口引文由 hub 自身 R 节选定；至少 3 条，全部回书核。 |

**回书核对**：`python tools/verify_citations.py`（新族需确认 `family()` 已映射到源文件；未映射则第二项静默跳过）。

## 四、边界与红线

1. 象征层只给倾向，不写「一定/必然/注定」；不承诺吉凶结果。
2. 不接：不批终身、不判寿夭疾病生育、不替用户做婚姻/职业/投资/医疗决定；不做改运/化解。
3. 输入不足（所问之事、提问时刻/地点）先说明缺项；不猜盘。
4. 不给确定应期；原书问卦例子只作书里的例子。
5. 不混入本命占星（托勒密）、八字、紫微、奇门、六壬等其他体系结论；Book 3 仅作互译引用。
6. 原文为 1647 年英译 OCR 文本：R 引文必须按 `sources/christian-astrology.txt` 逐字回核，不凭记忆改写。

## 五、收尾顺序（不可颠倒）

1. 16 个 skill 的 `SKILL.md` + `test-prompts.json` 写完；硬闸门落点写全。
2. 注册表 `| 顺序 | 卜卦占星 | 象征 | `horary-*` | … | … | 来源 | 16 |`；hub 概览计数、H 节分组计数与名单 = 16；hub STEP 4 互译表补行；README/AGENTS 同步。
3. `python tools/install_deps.py` → `python tools/dim_check.py`（0 错）→ `$env:STRICT_SKELETON="1"; python tools/dim_check.py` → `python tools/verify_citations.py`（三项全 0）。
4. `distill/horary/eval/prompts.json` 已备全量 **16 skill × 2 题 = 32 条**；全维完成后跑 Darwin 全量基线与 99→100 归一评分；批均分目标 **≥95**；每轮按 `docs/Darwin95分验收细则-v3.md` 模板汇报。
5. 通过 G0–G5 后提交；未过 95 不收口。
