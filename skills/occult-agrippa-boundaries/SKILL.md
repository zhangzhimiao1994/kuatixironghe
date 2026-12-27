---
name: occult-agrippa-boundaries
description: 当用户显式点名「Agrippa／阿格里帕／Three Books of Occult Philosophy」并问及魔法师的资格、dignification、危险、禁令、保密与文本边界（谁配学、学之前要具备什么、为何说会受骗／有危险、作者自己如何给书设限、灵名能否由人得知）时使用；按 To the Reader、Book I ch.1–2、Book III ch.2–4、24 给英文原句与卷章，只作文本解读，不评断用户或他人的资格与信仰，不承诺效果。
input_schema:
  required: [user_message]
  optional: [question, boundary_layer, context]
output_schema:
  primary:
    perspective: string
    insight: string
    action: string
  secondary: [condition_match, missing_info]
---

# Agrippa·魔法师的资格、危险与边界

**来源**：`sources/agrippa-three-books.txt`（1651 年英文 OCR 版《Three Books of Occult Philosophy》）｜证据等级：firsthand（原书原话）/ inference（推断，须标注）｜速查表与工作纸：[references/occult-agrippa-boundaries.md](references/occult-agrippa-boundaries.md)｜关联：`skills/occult-agrippa-religion/SKILL.md`、`skills/occult-hub/SKILL.md`

## 触发条件

**准入条件（语义触发）**：用户涉及象征对应、仪式感与节律、时机选择、行星意象、护符/符号象征、大宇宙与小宇宙共振、深度精神修炼，或出现「西方秘学、神秘学、魔法、仪式、Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa」等词时进入（术语问句算显式）。：只在用户显式要「西方秘学、Agrippa、阿格里帕、Three Books of Occult Philosophy、De occulta philosophia、魔法师的资格／dignification／magician qualification」时进入；术语问句算显式。泛化词（魔法、仪式、占星、星座、神秘学、灵性、能量）单独出现不算；闸门没过整行不显示。

**应该触发**：
- 「Agrippa 说学魔法前要懂哪三科？引 Book I ch.2 原文。」
- 「他为什么在 Book I ch.1 说自己可能是 'unpardonable presumption'？这是谦辞还是边界声明？」
- 「Book III ch.2 为什么要求保密？对谁可以讲？」
- 「Book III ch.3 的 dignification 指什么？是天赋、学历，还是别的？」
- 「Agrippa 说撇开 Religion 只研究自然物会被 evil spirits 欺骗，这句在哪一章？」
- 「Book III ch.24 说灵体的名字人可得知吗？谁说可以给灵取名？」

**不应触发**：
- 只出现「魔法、占星、神秘学、灵性、能量」等泛化词，没有点名 Agrippa 或原书 → 不激活本 skill。
- 问八字、六壬、奇门、紫微、风水、塔罗或现代占星 → 转对应技能，不借 Agrippa 作答。
- 要现实施法、拜师筛选、灵性能力测评、给某人做「有没有资格」的判词 → 本 skill 只做文本解读；不做个人评断。
- 只报生日／时间地点、没有问及原书文本 → 不激活；本 skill 不排盘。

## R：原文锚点

1. "let them alone, and ma ke no ufe of them; for I do not ap- prove of them, but declare them to you"（《Three Books of Occult Philosophy》 · To the Reader）
2. "But I know not whether it be an unpardonable prefumption in me, that I, a man of fo little Judgement and learning fhould in my very youth fo confidently fet upon a bufinefs fo difficult, fo hard,and intricate as this.is."（《Three Books of Occult Philosophy》 · Book I, ch. 1 · How Magicians collect vertues from the three-fold World）
3. "Wherefore, whatfoever things have here already, and (hall afterward be faid by me, I would not haveany one affent tothem, nor (ball I my felf, any fur- ther then they (ball be approved of by the Univerfall Church, and the Congregation of the Faithfull."（《Three Books of Occult Philosophy》 · Book I, ch. 1 · How Magicians collect vertues from the three-fold World）
4. "Whofoever therefore is defirous to ftudy in this Faculty, if he be not skilled in natural! Philofophy, wherein are difcovered the qualities of things, and in which are found the cccult pro- perties of every Being, and if he be not skilfull in the Mathe- maticks, and in the Afpects, and Figures of the Stars, upon which depends the fublime vertue, and property of every thing; and if he be not learned in Theologie, wherein.are manifefted thofe immateriall fubftances, which difpence, and minifter all things , he cannot be poffibly able to underftand the rationality of Magick."（《Three Books of Occult Philosophy》 · Book I, ch. 2 · What Magick is, What are the Parts thereof, and how the Professors thereof must be qualified）
5. "For there is no work that is done by meer Magick, nor any work that.is meerly Magicall, that doth not comprehend thefe three Faculties."（《Three Books of Occult Philosophy》 · Book I, ch. 2 · What Magick is, What are the Parts thereof, and how the Professors thereof must be qualified）
6. "therefore ic behoveth a Magicali operator, if he would get fruit from this art, to be fecret, and co manifeftto none, net- nulefs either to a mafter, or partner, or companion"（《Three Books of Occult Philosophy》 · Book III, ch. 2 · Of concealing of those things which are secret in Religion）
7. "Therefore we fhall be worthy fcholars of this fcience, if we be filent, and hide thofe things which are fecret in religion"（《Three Books of Occult Philosophy》 · Book III, ch. 2 · Of concealing of those things which are secret in Religion）
8. "for that the underftanding which is in us the higheft faculty of the foul, is the only worker of wonders, which when itis overwhelmed by too much commerce with the fle(h, and bufied about the fenfible foul of the body, is not worthy of the command of Divine fubftances"（《Three Books of Occult Philosophy》 · Book III, ch. 3 · What dignification is required, that one may be a true Magician and a Worker of miracles）
9. "confides only inthe ftrength of natural! things, are very often deceived by the evil fpirits"（《Three Books of Occult Philosophy》 · Book III, ch. 4 · Of the two helps of Ceremoniall Magick, Religion and Superstition）
10. "we muft very much take heed, leaft we fhould permit their errors to war agaínft the grounds of the Catholick Religion"（《Three Books of Occult Philosophy》 · Book III, ch. 4 · Of the two helps of Ceremoniall Magick, Religion and Superstition）
11. "their proper, and true names, as thofe of the Stars, are known to God alone, who only numbers the multitude of Stars, and calls them all by their names, whereof none can beknown by.us but by divine revelation, and very few are expreffed tous in the facred.writ"（《Three Books of Occult Philosophy》 · Book III, ch. 24 · Of the names of Spirits, and their various impositions）
12. "Hence the Hebrew AZecubals think, together with CMagicians, that itis in the power of man to impofe names upon Spirits, but of fuch a man only whois dignified, and elevated to this vertue by fome divine gift, or facred authori- ty"（《Three Books of Occult Philosophy》 · Book III, ch. 24 · Of the names of Spirits, and their various impositions）
— 核验：以上 12 条英文引文均已按「空白折叠、忽略大小写」与仓库 `tools/verify_citations.py` 的拉丁字母数字归一法核为 `sources/agrippa-three-books.txt` 的子串；OCR 原拼写保留，Book／chapter 以原书 ToC 为准。

## I：核心解释

1. **边界有五层，不混成一句**：本 skill 按 R 节把「边界」拆成——
   - **书的边界**（R1–R3）：作者在 To the Reader 说读者可把不合意处「let them alone, and make no use of them」，因为他「do not approve of them, but declare them to you」；Book I ch.1 又自陈可能「unpardonable presumption」，并说未经「Universall Church」认可前不要求任何人 assent。→ 这是「陈述不等于背书」的边界。
   - **准入资格**（R4–R5）：学这门「Faculty」前须通晓自然哲学（事物的性质与 occult properties）、数学（星辰的相位与图形）、神学（非物质的实体如何施行）；R5 说任何作品都包含这三科。
   - **内部条件／dignification**（R8）：R8 说人身上最高的 faculty 是 understanding，它被肉身的交往淹没时「not worthy of the command of Divine substances」；这是书里说的内在条件，不是现代学历或人格评定。
   - **危险与越界**（R9–R10）：R9 说只倚仗自然事物的力量、把 Religion 放在一边的人「are very often deceived by the evil spirits」；R10 说要从旧作者处取材料，须防他们的错误与 Catholic Religion 的根基相争。
   - **不可用的知识**（R11–R12）：R11 说灵体的真名「known to God alone」，人只能由 divine revelation 得知；R12 说即便「impose names upon Spirits」，也只属于被 divine gift 或 sacred authority 提升的人。
2. **保密**：R6–R7 把沉默写成条件：operator 若想从这门艺术得果，须「be secret」，只可对 master、partner、companion 说；worthy scholar 的条件之一是「be silent, and hide those things which are secret in religion」。
3. **阅读立场**：这些句子是 17 世纪作者在基督教语境下的自我设限、宗教劝诫与知识论声明；引用时标成「书里说」。不把它们改写成现代心理诊断、人格测试、信仰审查或可验证的因果定律。
4. **R1 与 R2–R3 的层次**：R1 给读者「不合意可跳过」的阅读自由；R2–R3 给作者自己的谦卑与教会审准条件。两句并不等于「书里内容已被证实」；引用 R1 时要把后半句「for I do not approve of them, but declare them to you」一起理解。
5. **版本**：1651 年英文 OCR；`prefumption`、`fhould`、`Universall` 等原拼写保留。Book III 的章节号按原书 ToC；To the Reader 无章号，只标篇名。

## A1：来源应用

**问题→篇卷→R 对照**：

| 用户问的 | 先查 | 必引 R | 读法要点 |
|---|---|---|---|
| 作者怎么给书设限、哪些话只是转述 | To the Reader；Book I ch.1 | R1–R3 | 陈述≠背书；作者自谦；教会审准条件 |
| 学魔法前要具备什么 | Book I ch.2 | R4–R5 | 自然哲学、数学、神学三科；作品都含这三科 |
| 为什么要求保密、对谁可讲 | Book III ch.2 | R6–R7 | 对 master／partner／companion；沉默是条件 |
| 什么叫 dignification／内在条件 | Book III ch.3 | R8 | understanding 被肉身淹没→不配统御 Divine substances |
| 危险、受骗、宗教边界 | Book III ch.4 | R9–R10 | 撇开 Religion 只靠 natural things→书里说常受骗；旧作者错误与 Catholic 根基相争 |
| 灵名／不可知的知识／谁可取名 | Book III ch.24 | R11–R12 | 真名只 God 知；人只能由 divine revelation；取名者须被 divine gift／sacred authority 提升 |

- 先判断用户在问「书里怎么说」还是「我／他够不够资格」；后者只复述原书条件清单，不给人格、信仰或能力判词。
- 引原句 + 卷章；不把 R9 的 evil spirits 改写成现代「负面能量」或「心理暗示」。
- 用户引用「资格」去评价他人（导师、修行者、群友、自己）→ 回到文本五层，不做个人评判。
- 用户问其他体系 → 分流，不用本 skill 硬套。

## A2：典型触发场景

1. **三科资格**：「Agrippa 说学魔法要哪三科？给原文和章号。」→ R4、R5，列三科并标「书里的准入条件」。
2. **作者自谦／设限**：「他为什么说自己可能是在妄自逞强？是修辞还是边界声明？」→ R2、R3，再并陈 R1 的读者自由。
3. **保密**：「Book III 为什么要求保密？对谁可以讲？」→ R6、R7，标出宗教语境。
4. **dignification**：「Book III ch.3 的 dignification 指什么？是看天赋还是看后天？」→ R8（understanding 被肉身淹没时「not worthy of the command of Divine substances」）；R 节只收这一句，ch.3 的其他细分要另回原书取句并核，不在此扩写。
5. **危险语言**：「Agrippa 说撇开宗教只研究自然会被 evil spirits 欺骗——这能当现实警告吗？」→ R9、R10，标为 1651 年文本的宗教警告，不当作现实因果。
6. **灵名**：「灵体的名字人能知道吗？谁说可以取名字？」→ R11、R12，区分「God 知道／divine revelation」与「被提升者取名」。

## E：执行步骤

**输入→输出表**：

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门、分型 | 用户原话 | 进入／不进入；类型：书之边界／准入三科／保密／内在资格／危险／灵名；一句复述 |
| 2 定位篇卷取句 | 类型 | To the Reader 或 Book／Chapter + R 编号（2–4 条） |
| 3 拆「条件—警告—依据」表 | R 句 | 表：条件／行为 → 书里警告 → R → 适用范围（谁在说、对谁说） |
| 4 去个人化、分界 | 表 | 「书里资格清单」与「对具体人的评断」分开；书里说法 vs 现代事实 |
| 5 收口 | 以上 | perspective／insight／action + condition_match／missing_info；一条核对动作 |

1. **过闸门并分型**　输入：用户原话 → 输出：进入/不进入 + 六类边界归属 + 一句中文复述。
   - 操作：确认用户显式点名 Agrippa／原书；把问题归入六类之一；一句复述（例如「你要核的是 Book I ch.2 的三科资格，不是让我评你有没有天赋」）。
   - 🔴 **CHECKPOINT**：仅出现泛化词 → 不激活本 skill，整行不显示；闸门没过时不显示。
   - 如果用户问的是「怎么施法／如何获得灵力」 → 把问题收束到「原书对资格／危险怎么说」的文本层面；现实操作诉求交回用户与合格专业意见。
   - 如果问题是其他体系 → 转对应技能；不用 Agrippa 的判词代替。
   - 如果闸门判定失败 → 不激活本 skill，整行不显示；如果问题属其他体系 → 转对应技能。

2. **定位篇卷并取原句**　输入：边界类型 → 输出：To the Reader 或 Book/Chapter + 2–4 条对应 R 编号与原句（速查见 [references/occult-agrippa-boundaries.md](references/occult-agrippa-boundaries.md) §A–§B）。
   - 操作：用 A1 表落章；取 2–4 条 R 句；英文原句 + 中文释义（标「释义」）。
   - 🔴 **CHECKPOINT**：每条引文都能在 `sources/agrippa-three-books.txt` 规范化后找到；Book／chapter 与 R 节一致；To the Reader 只标篇名；OCR 原拼写保留。
   - 如果引文与章节对不上 → 回源文件重取；缺章号写「原书目录未给出」；不用二手转述补句。
   - 如果用户问的细节 R 节未收（如 ch.3 的 nature／desert／religious art 细分） → 写「本 skill 的 R 节未收此句」；要展开就回 Book III ch.3 另取原句并核对，不凭记忆补。
   - 如果引文核对失败 → 弃用该条，回源按 Book／chapter 重取；缺章号就标明。

3. **拆「条件—警告—依据」表**　输入：已选 R 句 → 输出：带 R 编号的条件/警告/适用范围对照表。
   - 操作：把 R 句拆成表，示例：

     | 文本条件／行为 | 书里警告／后果 | R | 备注 |
     |---|---|---|---|
     | 不熟自然哲学、数学、神学 | 书里说：够不上理解 Magick 的 rationality | R4, R5 | 书里的准入条件（原文见 R4） |
     | 撇开 Religion 只靠 natural things | 「are very often deceived by the evil spirits」 | R9 | 书里的宗教—认识论警告 |
     | 把旧作者的错误带进 Catholic Religion | 「war against the grounds」 | R10 | 作者的自限 |
     | 没有被 divine gift／sacred authority 提升而取名 | 只有「dignified」者可取名 | R12 | 书里的资格声明 |
     | 灵的真名 | 只有 God 知道；靠 divine revelation | R11 | 知识边界 |
     | 不保密、只倚仗自然力 | 书里说须 secret；把 Religion 放一边会受骗 | R6, R7, R9 | 宗教性条件，不是现代保密协议 |

   - 🔴 **CHECKPOINT**：每行有 R 编号；把「警告」写成「书里说会…」，不用「现实一定会…」的写法；引用时不省掉条件从句。
   - 如果用户问「我是不是被 evil spirits 欺骗」 → 不做诊断；只说明这是 1651 年文本的宗教警告，现实困扰交合格专业意见。
   - 如果用户拿它给他人贴「没资格／不虔敬」标签 → 停止贴标签；只列原书条件，并说明不可据此判人。
   - 如果「条件—警告—依据」表核对失败 → 删掉无 R 编号的后果声称或标为 inference；如果引文条件不全 → 回第 2 步补引原句。

4. **去个人化、分界**　输入：条件警告表 + 用户评断诉求 → 输出：去个人化三栏对照表（填写入 [references/occult-agrippa-boundaries.md](references/occult-agrippa-boundaries.md) §C1）。
   - 操作：输出三栏：① 原书条件（R 编号）；② 作者自身立场（R1–R3）；③ 现代读者注（inference，明确标出）。
   - 🛑 **CHECKPOINT**：不评断用户／他人的资格、信仰、灵性状态；不把 occult 资格等同学历或心理测评。
   - 如果用户要求「直接告诉我够不够格」 → 只给自查清单（三科范围 + 书里列的内在条件），把「够不够」留给用户；不给判词。
   - 如果用户要求按其宗教立场选边 → 只述原书 Christian 语境与作者自限；不评断哪种信仰更真。
   - 如果去个人化检查失败 → 改给文本自查清单；如果用户要求给个人下判词或涉及现实心理／医疗困扰 → 分别转文本条件与合格专业意见。

5. **收口成答**　输入：三栏对照表 + 缺项 → 输出：perspective／insight／action + condition_match／missing_info。
   - 输出固定四块：`perspective`（这是哪种边界题）／`insight`（R 编号 + 要点）／`action`（一条文本核对动作）／`condition_match`＋`missing_info`。
   - 🔴 **CHECKPOINT**：`action` 是读哪章哪条 R、核对哪个词；不用「去拜师／去受洗／去施法」的写法。`missing_info` 只列真正影响读法的缺项。
   - 如果用户提供的是自己的解读 → 按 R 句逐条对照，指出与哪条 R 不合或哪条留白；不给人贴标签。
   - 如果用户只给生辰／时间地点 → 写「本 skill 只做文本解读，不排盘」；`missing_info` 写实际缺的问题。
   - 如果收口检查失败 → 删除对个人的合格判定并改述为原书条件；如果 action 不是文本核对 → 重写 action。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

**输出样例（假设问：Agrippa 认为学魔法要什么资格？）**：
- perspective：文本资格题；回答原书列的条件，不对任何个人作合格／不合格判定。
- insight：R4 要三科（自然哲学／数学／神学），R5 说任何作品都含这三科；R8 的内在条件是 understanding 不被肉身交往淹没；R6–R7 把保密列为条件。
- action：读 Book I ch.2 的 R4–R5 与 Book III ch.2 的 R6–R7；把三科列成自查表（每科写「读过什么／缺什么」）。
- condition_match：已对到 R4／R5／R8；missing_info：若问「我够不够」，需要用户自评三科与内在条件，本 skill 不做个人判定。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把资格当现代学历／心理测评 | 「你没学位所以不合格」 | 回 R4／R8 的文本语境；只列三科与书里条件，不给个人判词 |
| 把 danger 当现实因果证据 | 「不照做会招鬼／会被害」 | 引 R9 原文语境，标为书里的宗教警告；现实困扰交专业意见 |
| 用 R12 给他人贴「未受神赐」标签 | 「你没被拣选」 | 只述原书声明；不评断任何人的灵性身份 |
| 把 R1 当全书背书 | 「作者都同意」 | 引 R1 后半句「not approve…declare」；R2–R3 的谦卑／教会条件一起引 |
| 把保密读成现代商业秘密／组织纪律 | 「Agrippa 要求签保密协议」 | 回 R6–R7 的宗教语境；不搬成现代组织规范 |
| 把 OCR 残词改顺 | 把 `prefumption` 改成 `presumption` 后称原文 | 保原拼写；标版本；重要处回页图 |
| 跨书混用 | 把 Picatrix 的「危险」句与 Agrippa 合并 | 各标各书；不调停；各说并陈 |
| 拿 R9 给用户做心理诊断 | 「你被 evil spirits 欺骗了」 | 不诊断；标为 1651 年宗教措辞；现实困扰转合格专业意见 |

**如果 X 失败 → Y**：
- 如果把资格当学历／测评 → 回 R4、R8，只列原书条件；不给个人合格判词。
- 如果把 danger 当现实因果或拿来吓人 → 标为「书里的宗教警告」；删去「一定会」式措辞；只留 R 句与语境。
- 如果用户拿 R12 评判他人 → 停止评判；改述为「原书把取名资格系于 divine gift／sacred authority」。
- 如果引文找不到或章节不明 → 不用该引文；按 Book／chapter 重取；缺章号就标明。
- 如果用户要现实施法／课程／资格认证 → 只做文本解读；现实路径交合格专业机构与用户自决。
- 如果用户用生辰要求「看我有没有资格」 → 回到文本，请改问文本条件，不排盘。

**边界规则**：
1. 只给原书条件与读法，不用「一定／必然／注定」作结，不承诺超验效果。
2. 不替用户做医疗、法律、投资、婚育或职业决定；不对任何人的资格、信仰、灵性状态下判词。
3. 数据不足照实列缺；古书中的评价语／断语标明「书里这一类说法」，不落到具体人身上。
4. 版本边界：Agrippa 用 1651 年英文 OCR 文本；重要处回扫描页图核；To the Reader 无章号，只标篇名；Picatrix 的说法另引、各标出处。

**自查清单**：
- [ ] 用户是否显式点名 Agrippa／阿格里帕／原书？
- [ ] 是否把「书里的资格条件」与「对个人的评判」分开？
- [ ] 是否带 R 编号 + 正确卷章，并保留 OCR 原拼写？
- [ ] 是否把 danger 语言标成书里说法，没有当作现实因果？
- [ ] 是否没有给用户或他人判「合格／不合格」？

## 📖 练习手册

1. **五问拆解**：拿 R9 写五行——谁在说、对谁说、条件是什么、书里声称的后果、现代读者能怎么读（标 inference）。
2. **对照 R1 与 R3**：两者都在说「接受边界」——分别是读者的自由还是作者的谦卑？写两列并各引一句。
3. **回源核**：核 R12 中 `dignified` 的上下文（前后各 2 行），用原文说明它指 divine gift／sacred authority，而非学历。
4. **去标签**：把「他不够格」改写成三句只含 R 编号与原书条件的句子，不出现对具体人的判断。
5. **识别误读**：给一段把 R9 写成「负面能量吸引」的文字，指出三处与原文不合的地方。
6. **缺项练习**：用户只发来生日并问「我有没有学魔法的命」，写出正确的分流与 missing_info；不排盘。

## 🚫 反例黑名单（不要做的事）

1. 说「Agrippa 说没学过神学的人会被鬼附身」——把 R4／R9 合成现实因果。
2. 用 R12 评判某宗教人士、导师或群友是否「真有资格」。
3. 把 R1 的「let them alone」当作「可以随意断章取义」。
4. 把 R6–R7 的宗教性 secrecy 改写成现代保密协议或「法不传六耳」的玄学行规，并归于 Agrippa。
5. 把 OCR 的 `prefumption`、`fhould`、`Catholick` 改顺，再称「原文」。
6. 给「怎样获得资格／如何取名」写现代操作步骤、课程表或天赋测试。
7. 把 Picatrix 的阴险／危险段落混入并用「Agrippa 说」。
8. 用「够不够格」给用户贴标签，或用古书措辞诊断用户的心理状态。

## 灰色地带

- **R9 的宗教警告 vs 现代心理健康**：可以说明「文本对只倚仗自然事物有宗教性警告」；用户若有现实痛苦、被控制感或恐惧 → 不把文本当诊断，转合格心理／医疗支持。
- **R10 的「Catholic Religion」是 1651 年论战语境**：可以解释其历史位置，不替读者选宗派，也不把旧论战当对今日信仰的裁决。
- **用户问「不满足资格是否仍可读这书」**：引 R1 的读者自由 + R4 的作者条件，两说并陈，不替作者设新门槛。
- **R1 与 R3 的「接受限制」分属读者与作者**：读者可跳过不合意处；作者自谦并接受教会审准。两层都展示，不合并成「作者什么都认」或「读者什么都得信」。
- **用户问「Agrippa 的资格论是否与教会权威冲突」**：按 R3（教会审准）与 R10（维护 Catholic 根基）并列；历史解读，不判教义。
- **用户给个人盘／生辰要求「看我有没有魔法天赋」**：本 skill 只读文本，不排盘；若要星盘，转相应占星技能。
- **用户问「dignification 是否等于现代天赋」**：只引 R8 所述「understanding 被肉身淹没则不配统御 Divine substances」，并说明 R 节未收的细分（nature／desert／religious art）要另回 ch.3 取句；不把古书概念翻译成现代测评术语。
