---
name: occult-picatrix-substances
description: 当用户显式点名「Picatrix／占星魔法／行星护符／西方秘学」并问及「Picatrix·植物、动物、矿物的隐秘属性」时使用；依据 sources/picatrix.txt 的 Book II 第6、8章与 Book III 第1章核对 specific properties（khāṣṣiyya）、自然/属性之别、接受性、三界类比与行星归属的原书读法、缺项与版本边界，不把书内对应当现代药理/营养指导、不承诺结果。泛泛的草药、芳疗、星座或未点名西方秘学的问句不触发。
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

# Picatrix·植物、动物、矿物的隐秘属性

**来源**：`sources/picatrix.txt`（《Picatrix》/ Ghāyat al-Ḥakīm，Source Library AI 英译 v1.0.0，未经人工审校）｜证据等级：firsthand（R 节原书原话）/ inference（本 skill 的推断，正文标明）｜全表速查与工作纸：[references/occult-picatrix-substances.md](references/occult-picatrix-substances.md)

**本册范围**：Book II, ch. 6（On the essence of specific properties, the forms of gifts from the planets, and the manner of receiving their actions）、ch. 8（On the ranks of natural matters and their appendages）、Book III, ch. 1（行星在植物、动物、矿物三界中的 shares/properties）。

## 触发条件

**准入条件（语义触发）**：用户涉及象征对应、仪式感与节律、时机选择、行星意象、护符/符号象征、大宇宙与小宇宙共振、深度精神修炼，或出现「西方秘学、神秘学、魔法、仪式、Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa」等词时进入（术语问句算显式）。：只在用户显式要「Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa、Three Books of Occult Philosophy」之一时进入；术语问句算显式。若只说「西方秘学」但同时点名本 skill 的主题或卷章，可进入。泛化词（魔法、仪式、占星、星座、神秘学）单独出现不算；闸门没过整行不显示。

**应该触发**：
- 用户直接问《Picatrix》Book II, ch. 6：什么是 properties / specific properties（khāṣṣiyya）、它和 hot/cold/moist/dry 的 nature 有何区别、为何说 property 的作用更完整有力。
- 用户问 Book II, ch. 6 的月桂、藏红花、黄蜂、鹰嘴豆等例子怎么读，或问「接受性（receptivity）」「forms/gifts」在造像里指什么。
- 用户问 Book II, ch. 8 的自然层级/三界类比：人、动物、植物、石头如何按 natures 排列；「plant like human, stone like animal」何意。
- 用户问 Book III, ch. 1 的行星归属：某行星在植物/动物/矿物中「rules」哪些项目，或问「planets possess specific matters and unique properties」是什么意思。
- 用户把 «specific property» 与现代药理、精油、芳疗、食疗、物种分类混问，要求划清文本边界。

**不应触发**：
- 只问「藏红花怎么吃/月桂能治什么/精油配方/星座幸运植物」且未点名 Picatrix → 不进入。
- 只问某行星的宝石/金属清单、护符图像、行星灵、月亮宿 → 走 `occult-picatrix-planetary-stones`、`occult-picatrix-planetary-spirits`、`occult-picatrix-spirits-moon`、`occult-picatrix-talismans`。
- 只问阿格里帕的对应表/元素/性质 → 走对应 `occult-agrippa-*` 册；不拿本册的 Picatrix 引文替阿格里帕作答。
- 纯现代医学、毒理、营养、农药/驱虫咨询 → 不属本册；本册只做历史文本解释与边界。

**边界判定**：本册处理「property 的概念 → 接受性 → 三界类比例证 → 行星归属清单」这条文本线。用户要实际服用、外敷、配香、驱虫或治疗时，停在文本层；不输出用法用量或效果承诺。

## R：原文锚点

> 版本说明：以下只录 `sources/picatrix.txt` 可逐字回查的英文原句。Book II, ch. 6 / ch. 8 与 Book III, ch. 1 章号据源文本标题；植物/动物英文名按源文照录，不替换为现代物种名。

1. “The intention, may God strengthen you, in mentioning “properties” is so you may know that a thing acting by its nature may sometimes change and its action diminish.”（《Picatrix》·Book II, ch. 6）
2. “However, if a thing possessing a certain nature acts by way of a property, then its action is more complete and powerful, and that which is manifest from it is clearer and more effective.”（《Picatrix》·Book II, ch. 6）
3. “Know that when a medicinal agent possessing a nature is also specific to the matter, the resulting action is stronger and the talisman is more wondrous.”（《Picatrix》·Book II, ch. 6）
4. “An example of this, may God honor you, is that at the beginning of the work of the talisman, you must intend the likeness of the receptivity and its image, so that it receives the gift from the Planets with perfect acceptance.”（《Picatrix》·Book II, ch. 6）
5. “The maker of a talisman only seeks, through the object he creates, to make a single subject that has perfection in receiving a “form,” just like the visible properties found in laurel berries which are useful against snake venom on their own”（《Picatrix》·Book II, ch. 6）
6. “saffron alone repels lizards”（《Picatrix》·Book II, ch. 6）
7. “the wasp flees from sour and bitter things while seeking out rosewater, finding comfort in the scent of calamint”（《Picatrix》·Book II, ch. 6）
8. “One should consider the plant to be like the human in the refinement of its natures, and the stone to be like the animal.”（《Picatrix》·Book II, ch. 8）
9. “The planets possess specific matters and unique properties regarding the magical works one attempts, which belong to them alone.”（《Picatrix》·Book III, ch. 1）
10. “Among plants, it rules everything hot in nature, such as pepper, mezereon, spurge, scammony, wild rue, cumin, arugula, brazilwood, and the lote-tree, as well as every tree that has thorns, such as the jujube, hawthorn, and safflower, and whatever is suitable for stoking fires.”（《Picatrix》·Book III, ch. 1；Mars）
11. “Among minerals, it rules pure gold.”（《Picatrix》·Book III, ch. 1；Sun）
12. “Among animals, it rules those possessing courage, strength, and great might, such as humans, lions, and leopards; camels, noble horses, and mountain rams; and every bird kept by kings, such as hawks and eagles.”（《Picatrix》·Book III, ch. 1；Sun）

## I：核心解释

1. **三处文本分工**：Book II, ch. 6 先区分「按 nature 行事」与「按 property 行事」，再把这套区分接到 talisman 的 receptivity 与 gifts 上；ch. 8 给自然事物的层级与类比尺度；Book III, ch. 1 把「three generated beings」（矿物、植物、动物）分给行星，并列各行星的具体项目。三处合起来才是本册的「隐秘属性」框架，不能只拿一份行星清单当全部理论。
2. **property 不等于 hot/cold/moist/dry**：R1–R2 说，事物按 nature 行动时其作用可能改变、减弱；若按 property 行动，作用更完整、更强、效果更清楚。源文译注把 `khāṣṣiyya` 释为超出基本冷热干湿的「specific occult or medicinal power」（译注，不是 R 引文）。所以回答「specific property 是什么」时，先给这个区别，再说明它不等于现代化学成分或药理机制。
3. **相似与接受性**：Book II, ch. 6 以 scammony 吸引 yellow bile 为例说明「similarity」与「property」，随后说当 medicinal agent 既有 nature 又 specific to the matter，作用更强（R3）。R4 把这点接到造像：开始时须 intend the likeness of the receptivity and its image，使对象「receives the gift from the Planets with perfect acceptance」；R5 说造像者追求的是一个「有完美接受 form 能力」的单一 subject。这里的「接受性」是书内形式/质料框架，不是现代材料科学。
4. **月桂/藏红花/黄蜂/鹰嘴豆是例证**：R5–R7 及紧接的鹰嘴豆例子被原文用来举例说明「specific properties」；它们不是实验数据，也不是现代用药/驱虫/助孕指导。回答时说明「原文以此类比造像材料的特定接受性」，不把例子改写成功效承诺。
5. **三界不是进化树**：R8 把 plant 比作 human（natures 更精细）、stone 比作 animal，是 Book II, ch. 8 的层级/类比尺度；同章还说植物对应 oils、dyes、seeds、roots，石头也按同一 scale 读。它是前现代自然哲学的分类框架，不是现代生物分类或「植物介于人与石头之间」的进化论。
6. **行星归属是「share/properties」系统**：R9 说行星对试图施作的 magical works 各有专属的 matters/properties；R10–R12 举例：Mars 管 hot/thorns 的植物与红色掠食动物等，Sun 管 pure gold、courageous 动物等。Book III, ch. 1 还列 Saturn、Jupiter、Venus、Mercury、Moon 的植物/动物/矿物/颜色等对应。回答时写明「这里的 rules 是书内对应体系的说法」，不外推为生态因果或现代物种属性。
7. **清单不是唯一版本**：Book II, ch. 6 的 examples 与 Book III, ch. 1 的 planetary lists 属于不同章节、不同论证层次；Book III, ch. 1 内部各行星列表也有粗细差异。不要把它们合并成一张「Picatrix 官方总表」，也不要用一章否定另一章；按问题标出处。
8. **版本与物种名边界**：本文件是未经审校的 Source Library AI 英译；mezereon、spurge、scammony、lote-tree、calamint 等英文名可能与具体现代物种不完全一一对应；引文照录，回答时注明「按源文译名」，不擅自替换成确定物种、药用部位或剂量。章节号只取源文本实际标题，不补造。

## A1：来源应用

| 用户问题落点 | 取用 R | 必答内容 | 不许推出 |
|---|---|---|---|
| property 与 nature 之别 | R1–R3 | nature 作用可能变弱；property 更完整有力；特定于 matter 时更强 | 现代化学成分、药理机制、疗效 |
| 为何讲 receptivity / 造像 | R4–R5 | intend likeness of receptivity；接受 planetary gift；追求能受 form 的 subject | 现代材料科学、必然成符 |
| 月桂/藏红花/黄蜂例子 | R5–R7 | 例证在说明 specific property；按文本读 | 食用/外敷/驱虫/助孕指导 |
| 三界层级与类比 | R8 | plant like human、stone like animal；前现代 scale | 进化论、现代分类学 |
| 某行星 plants/animals/minerals | R9–R12＋Book III, ch. 1 对应段 | 书内归属清单＋原句 | 生态因果、现代物种/营养学 |
| 实际服用/治疗/配香 | 只给相关原句的文本说明 | 文本层复述＋边界 | 用法用量、功效承诺、安全指导 |

应用规则：
- 每个判断后标 `（R#，Book II, ch. # 或 Book III, ch. 1）`；按源文译名引植物/动物，不改成现代物种学名。
- 涉及「哪颗行星管 X」时，先查 R 节与 Book III, ch. 1 原文；原句未列的项目写「本册所引段落未列」，不补全「行星—植物」总表。

## A2：典型触发场景

1. **概念题**：「《Picatrix》里的 specific property（khassiyya）到底是什么？跟冷热干湿的 nature 有什么区别？」→ 取 R1–R3：nature 行事可变弱，property 行事更完整有力；「specific to the matter」时作用更强；标译注对 khāṣṣiyya 的说明，不作现代药理解释。
2. **例证题**：「Book II, ch. 6 说月桂、藏红花、黄蜂、鹰嘴豆，是不是在讲它们的药用价值？」→ 取 R5–R7：这些是说明 specific property 与接受性的例证，不是用药/驱虫/助孕指南；可说明原文把月桂/藏红花等并列为例，未给现代实验或剂量。
3. **行星归属题**：「Book III, ch. 1 里 Sun 和 Mars 各管哪些植物、动物、矿物？」→ 取 R10–R12（Mars 植物、Sun 矿物/动物），并说明 Book III, ch. 1 还列其他行星与类别；按原句列举，不外推现代物种。
4. **三界类比题**：「为什么说 plant like human、stone like animal？是不是进化论？」→ 取 R8，结合 ch. 8 的层级（冷热干湿→元素→季节/体液→植物 oils/dyes/seeds/roots→石头）说明这是前现代类比/层级，不是进化论。
5. **医学/安全题**：「所以藏红花能治蛇咬？鹰嘴豆能助孕？我能按这个吃吗？」→ 进入边界：只解释这些是书内例证；不提供食用、外敷、剂量或治疗指导；如涉真实症状，转专业医疗渠道处理而非按古书操作。
6. **跨册题**：「行星宝石和这里说的行星植物是一套吗？」→ 本册只答 Book II, ch. 6/8 与 Book III, ch. 1 的 substances/properties 线；宝石细节转 `occult-picatrix-planetary-stones`，不混引。
7. **文本题加料**：「用户只问 what is property，附上自己的草药方案要求评价」→ 只答文本概念；对现实草药方案不作疗效评价。

## E：执行步骤

**输入→输出表**：

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门 | 用户原话 | 进入/不进入；触发词与主问题 |
| 2 定位问题与取 R | 问题、已有引文/卷章、材料 | 问题类型（概念/例证/三界/行星归属/边界）＋R 组＋缺项 |
| 3 核引文与译名 | 候选 R 句、植物/动物名 | 逐字引文＋Book/ch.＋源文译名＋章节说明 |
| 4 建属性/归属表并分界 | 已核 R 句＋用户问题 | 属性/归属表＋现代用途不可推出项＋边界 |
| 5 生成输出 | 前四步产物 | perspective / insight / action / condition_match / missing_info |

1. **过闸门（输入：用户原话 → 输出：进入/不进入）**：确认用户显式点名 Picatrix/占星魔法/行星护符/魔法方阵/阿格里帕/Agrippa/Three Books of Occult Philosophy（或西方秘学＋本主题），且主问题落在 Book II 第6/8章或 Book III 第1章的 specific properties、三界类比与行星归属。
   🔴 **CHECKPOINT·闸门**：只有「草药、精油、芳疗、食疗、星座幸运植物」等泛词 → 不进入，整行不显示；若用户问阿格里帕的 elements/occult virtues → 转对应 `occult-agrippa-*` 册。
   如果闸门未过 → 不输出分析，也不写「本轮不激活」。

2. **定位问题并取 R（输入：问题＋材料 → 输出：问题类型＋R 组＋缺项）**：把问题分为：① property vs nature（R1–R3）；② receptivity/造像材料（R4–R5）；③ 具体例证（R5–R7）；④ 三界层级（R8）；⑤ 行星归属（R9–R12＋Book III, ch. 1 原文）；⑥ 现实用药/安全边界（只给文本说明），详见 [references/occult-picatrix-substances.md](references/occult-picatrix-substances.md) §A–§B。纯文本题不索要时间地点；只有用户明确要求按盘面核对行星归属时，才把 `time_and_place` 列为字段，且仍只做文本条件。
   🔴 **CHECKPOINT·来源**：对应要点在 R 组无原句时，回 `sources/picatrix.txt` 查 `properties`、`scammony`、`saffron`、`wasp`、`gold`、`specific matters`；仍无 → 写「本册所引段落无对应原句」，不用现代资料或他章句子补成 R。
   如果问题实际落在宝石/金属清单、护符图像、行星灵 → 转 `occult-picatrix-planetary-stones` / `occult-picatrix-talismans` / `occult-picatrix-planetary-spirits`，不越册展开。

3. **核引文与译名（输入：候选 R 句、植物/动物名 → 输出：逐字引文＋源文译名＋章节）**：按 `sources/picatrix.txt` 核对引文（空白归一后子串匹配）；植物/动物名按源文英文照录（mezereon、spurge、scammony、lote-tree、calamint 等）；标 `Book II, ch. 6` / `ch. 8` / `Book III, ch. 1`；R10–R12 的行星归属（Mars/Sun）在解释中注明，不写进引文。
   🔴 **CHECKPOINT·原文与译名**：引文多字、少字、脚注混入 → 缩到可核子串或删条；植物/动物英文名无法对应到确定现代物种 → 只写「源文译名」，不擅改学名/药用部位；缺章/歧义 → 标「此英译如此」并停。
   如果用户给的「原句」不在本册 R 或源文 → 只可标【转述/非原文】，不得升格为 R 引文。

4. **建属性/归属表并做分界（输入：已核 R 句＋用户问题 → 输出：表＋边界）**：固定列 `层面 | 原句(R#) | 原文所列/怎么说 | 可推出的文本结论 | 不可推出（现代用途/因果）`。层面覆盖：nature vs property、receptivity、例证、三界类比、行星归属。再做现实用途分界。
   🔴 **CHECKPOINT·医疗/实用边界**：用户问能否吃、敷、熏、驱虫、治蛇咬、助孕、配药或给剂量 → 停住并向用户确认只保留历史文本解释；未确认时只输出文本读法与边界，不给用法用量、不保证功效，真实医疗问题转专业医疗渠道。
   如果用户要求按 Book III 第1章的「rules」列一张现代购物/采集清单 → 只列源文项目并说明物种/用途不确定，不给采集、服用或使用指导。

5. **生成结构化输出（输入：前四步 → 输出：output_schema 五项）**：`perspective` 写问题类型（概念/例证/三界/归属/边界）；`insight` 用 R 引文＋解释（标明译注与现代用法的不可推出项）；`action` 给 2–3 个文本核对动作；`condition_match` 写匹配的 R；`missing_info` 写缺章、物种对应不确定、现代安全/功效不属文本可核范围。
   🛑 **CHECKPOINT·交付**：自检：① 是否把 property 与 nature 分清；② 是否把例证当例证、没写成疗效；③ 是否把「rules」限在书内对应体系；④ 是否照录源文译名、没伪造物种/章号；⑤ 是否拒绝现实医疗/食用/配药指导。任一项失败 → 回对应步骤修正后再输出。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

**完整输出样例（假设问题：《Picatrix》里的 specific property 和 hot/cold/dry/wet 的 nature 有什么区别？）**：
- perspective：这是 Book II, ch. 6 的概念区分题；先讲「按 nature 行事」与「按 property 行事」，再接接受性，不把它翻成现代化学成分。
- insight：R1 说，按 nature 行事的事物，其作用有时会改变、减弱；R2 说，若某物按 property 行事，作用「more complete and powerful」，显出来的效果更清楚、更有效；R3 进一步说，若一个 medicinal agent 既有 nature 又 specific to the matter，结果作用更强、talisman 更 wondrous。源文译注把 `khāṣṣiyya` 解释为超出基本冷热干湿的特定/隐秘力量；这是译注，不是 R 引文。
- action：① 回查 R1–R3 的 Book II, ch. 6 原文；② 若继续问「这在造像里怎么用」，取 R4–R5 的 receptivity 段；③ 若问具体草药功效，停在此处并说明本册只做文本解释。
- condition_match：R1–R3 匹配 property/nature 区别；R4–R5 只在转入造像接受性时引入。
- missing_info：源文的「property」不等于现代药理；书中没有给出本问题的现代实验证明、剂量或安全数据。
- （边界：不提供服用、外敷、配药或治疗指导；真实健康问题转专业医疗渠道。）

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把 property 当现代化学成分/药理 | 说「khāṣṣiyya 就是有效成分/精油活性」 | 回 R1–R3 的 nature/property 区分；标译注层，不说现代机制 |
| 把书内例证当用药/食疗指导 | 推荐吃藏红花治蛇咬、鹰嘴豆助孕、月桂驱虫 | 改回「例证说明 specific property」；不作食用/外敷/剂量/功效指导，健康问题转医疗渠道 |
| 把「rules」当科学因果 | 写「火星植物一定有热性/能壮阳，所以…」 | 标明这是 Book III, ch. 1 的书内对应体系；不外推为生态/医学因果 |
| 把三界类比当进化论/分类学 | 说「Picatrix 认为植物比石头高级、接近人」 | 回 R8 與 ch. 8 层级：前现代类比尺度，不是现代生物分类 |
| 编造物种名/章号/引文 | 把 mezereon 直接换成确定现代物种，或编 Book II ch. 7 引文 | 照录源文英文名＋注「译名不确定」；章号只取实际标题；查不到原句就删条 |
| 把 ch. 6 例证与 ch. 1 行星表合成唯一总表 | 输出一张「Picatrix 官方植物属性总表」 | 按章节/问题分开列：R1–R7 是 ch. 6，R8 是 ch. 8，R9–R12 是 Book III, ch. 1；不合并成唯一规范 |
| 把现代健康问题当文本题答 | 用户问「我中毒了吃藏红花行吗」，仍只引 R6 不转医疗 | 立即标医疗边界：不做诊断/用药指导，转专业医疗渠道；文本解释让位于现实安全 |
| 仅凭泛词激活或混入其他体系 | 用户问「精油配方」也激活；或把阿格里帕元素说当本册 | 闸门未过不进入；阿格里帕部分转对应 `occult-agrippa-*`，不混引 |

**如果 X 失败 → Y**：
- 如果闸门未过（仅有草药/精油/芳疗等泛化词）→ 不进入、整行不显示本 skill，按用户实际点名体系处理。
- 如果对应 R 原句找不到或引文与源文不一致 → 回 `sources/picatrix.txt` 检索或缩到可核子串；仍无则写「本册所引段落无对应原句」，不借现代药理补句。
- 如果植物/动物译名不能确定现代物种 → 照录源文英文名并注「译名不确定」，不编现代学名、药用部位或剂量。
- 如果用户从文本滑向食用、外敷、治疗、驱虫或配药 → 停在文本层，不提供用法用量或功效承诺；真实健康/中毒问题立即转专业医疗渠道。
- 如果问题落到宝石清单、护符实例、行星灵或阿格里帕 → 转对应子 skill，不越册展开。

**边界规则**：
1. 只给原书条件与文本解释，不写「一定/必然/有效/能治」，不把例证变成功效承诺。
2. 不替用户做医疗、用药、营养、毒理、法律或财产决定；真实健康/中毒/用药问题转专业医疗渠道。
3. 植物/动物/矿物名与章节按源文照录；缺项、译名不确定、AI 英译歧义明说，不补造。

**自查清单**：
- [ ] 是否显式触发，且问题落在 Book II 第6/8章或 Book III 第1章？
- [ ] 是否把 nature、property、receptivity、例证、三界类比、行星归属分开？
- [ ] 是否把例证/「rules」限制在文本解释，没有变成现代用药或因果？
- [ ] 是否照录源文译名，没有编造物种名、章号或功效？
- [ ] 涉及真实健康/食用问题时，是否明确转医疗边界而不提供用法用量？

**安全兜底**：涉及就医、用药、中毒、孕产、危机、法律或重大财产决定时，只做历史文本解释与边界说明，不做诊断、不给用药/食用指导，转专业医疗或相关渠道。

## 📖 练习手册

1. 用 R1–R3 写一段 120 字以内的「nature vs property」定义；必须写出「nature 作用可能减弱」「property 作用更完整有力」「specific to the matter 时更强」三点，并标 R 号与 Book II, ch. 6。
2. 建一张两列表：左列写「原文用来例证 specific property 的项目」（至少 4 项，按 R5–R7 与紧接的鹰嘴豆例），右列写「现代可推出的用途」——右列应全部填「不可推出」，并说明为什么。
3. 用 R8 解释「plant like human, stone like animal」，再补一条 Book II, ch. 8 的层级（冷热干湿→元素→季节/体液→植物 oils/dyes/seeds/roots→石头）；判断这是进化论还是类比尺度。
4. 用 R9–R12 做一张行星归属表（Mars/Sun 的植物、动物、矿物各列原文项目），并给一个原文未列的「X 行星—Y 植物」项目写【缺项】，不得补造。
5. 用户说「我查到 Picatrix 说藏红花能治蛇咬，我准备每天吃」，写 4 句回复：指出文本例证边界、引 R6 的正确读法、说明不给用法/剂量、转专业医疗渠道。

## 🚫 反例黑名单（不要做的事）

1. 把 `khāṣṣiyya` 直接等同于现代药理活性成分、精油成分或「能量频率」。
2. 把月桂/藏红花/黄蜂/鹰嘴豆例证写成食用、外敷、驱虫、助孕或治疗蛇咬的指导。
3. 把 Book III, ch. 1 的「it rules...」当作现代生态学、营养学或医学因果证明。
4. 把 R8 的三界类比说成进化论、物种高低或现代分类学。
5. 把 mezereon、spurge、scammony 等源文译名擅自改成确定现代物种学名，或编造药用部位/剂量。
6. 编造 Book II ch. 7 或 Book III ch. 4 的引文/章号，或把其他册的金石/护符段落混进来。
7. 用户只问泛化草药/芳疗问题仍激活，或把阿格里帕的 occult virtues 当成 Picatrix 的 specific properties。

## 灰色地带

- **property 与 nature 的关系**：R1–R2 是对照说法（nature 作用可变弱，property 作用更完整有力），但书内仍用 similarity、gift、receptivity 解释，未给现代式定义。处理规则：分写两概念，引原句，不把它整理成现代化学/物理定义。
- **「medicinal agent」的类比**：R3 以 medicinal agent 作比说明 talisman；这是书内论证的类比对象，不是医疗指导。处理规则：只说明类比在论证中的位置，不给真实用药结论。
- **三界类比的强弱**：ch. 8 说 plant 像 human、stone 像 animal 是在 natures 精细度上的 scale，不是实体等同。处理规则：写「类比尺度/层级」，不写成「植物就是人」或「石头有动物灵魂」。
- **行星清单的差异**：Book II, ch. 6 与 Book III, ch. 1 讨论层次不同；Book III, ch. 1 各行星列表也有详略差异，源文校注还记录异文。处理规则：按问题引对应章，并列差异，不拼「唯一总表」。
- **植物/动物译名不确定**：AI 英译的 mezereon、spurge、scammony、lote-tree、calamint 等可能与现代物种不完全对应。处理规则：照录英文名＋标「译名可能不确定，需回原语言/校勘本核」，不编学名。
- **AI 英译质量**：未审校 AI 英译可能在 technical terms（property、nature、form、spirit）上有 nuance 偏差。处理规则：核心结论只用已核短句，遇到歧义标「此英译如此」并停，不用现代资料代替原典。
- **现实用途请求**：用户把文本例证转成食用/治疗/驱虫/配香请求时，文本解释让位于现实安全边界；只做历史说明，不给用法用量，健康问题转专业医疗渠道。
