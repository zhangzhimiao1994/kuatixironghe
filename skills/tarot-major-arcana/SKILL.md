---
name: tarot-major-arcana
description: 当用户明确使用塔罗并询问 22 张大阿卡纳的主题、某张大牌（如死神、高塔、恶魔、世界）在具体处境中的含义、大牌与小牌如何配合、牌面图像象征或人生阶段的反思时使用；只做反思与选择，不作未来预测，不把牌面当死亡、疾病、灾难或命运的判决。
input_schema:
  required: ["user_message"]
  optional: ["context", "spread", "cards"]
output_schema:
  primary:
    perspective: string
    insight: string
    action: string
  secondary: [card_positions, reflection_questions, source_refs]
---

# 大阿卡纳：用原型主题看清正在经历的选择

**来源**：Everyday Tarot (Gail Fairfield)；The Pictorial Key to the Tarot (A. E. Waite) ｜ 证据等级：firsthand（原书原话）/ inference（推断，均标注）

> 配套：[大阿卡纳来源地图与练习表](references/tarot-major-arcana.md)（R 引文定位、22 张主题与读图速查、来源差异、可填写练习纸）。

**定位**：本 skill 只解“大阿卡纳的主题层读法”：牌面/图像象征、合宜与过度、正逆位强调，以及与小牌的分工。牌组结构清点、牌阵设计、整盘流程和小牌阶位分别交给 `tarot-deck-structure`、`tarot-layouts`、`tarot-reading-process`、`tarot-minor-arcana`。

**证据标注**：R 节为两书英文原句（逐字回源）；I 节与 A1 的机制来自 Fairfield ch. 2/6/9 与 Waite Part 1 ch. 1–2 / Part 2 ch. 2–3 / Part 3 ch. 3；E 节的表格、提问模板、动作与边界操作为落地做的编排（补充），不冒充原书原文。

## 触发条件

**显式语境门槛（先看这条）**：只在用户显式提到「塔罗、塔罗牌、大阿卡纳、大牌、抽牌、牌阵、牌义、读牌、正逆位」或具体大阿卡纳牌名（如愚人、魔术师、死神、高塔、恶魔、世界）时进入；泛化词（卡牌、抽卡、运势、占卜、算命）单独出现不算，不激活本 skill。

**应该触发**（用户会怎么说话）：
- “我抽到死神逆位和高塔，很害怕，是不是会发生不好的事？请用塔罗帮我理解这两张牌。”
- “大阿卡纳和小阿卡纳一起出现时怎么分工？我抽到恶魔和星币八。”
- “塔罗里的恶魔牌、星星牌、世界牌分别代表什么主题？我想用它们反思现在的工作选择。”
- “帮我理解 Waite 笔下 Tower 牌面的闪电、高塔和坠落人物在象征什么，并接到我现在的职业选择上。”
- “大阿卡纳 22 张牌可不可以串成人生阶段？我现在对愚人和隐士特别有感觉。”
- “《Pictorial Key to the Tarot》里 Magician 牌面上的手势和桌上四样东西是什么意思？请只做象征解读，不作预测。”

**不应触发**（看起来像但其实不是）：
- “小阿卡纳的星币侍从和权杖国王是什么阶段？”——走 `tarot-minor-arcana`。
- “权杖、圣杯、宝剑、星币四个花色分别代表什么领域？”——走 `tarot-four-suits`。
- “帮我设计一个五张牌的牌阵。”——走 `tarot-layouts`。
- “大阿卡纳为什么按 0–21 编号、牌组怎么清点、Strength 与 Justice 的编号为什么不同？”——纯结构/清点问题走 `tarot-deck-structure`；本 skill 只在读牌时核对牌名与编号，避免误读。
- “帮我算这次体检会不会有问题 / 该不该停药。”——身体问题先就医；塔罗不用于诊断或治疗决定，本 skill 不进入解读流程。
- “用八字看看我今年的运势。”——八字维度，不是塔罗。
- “帮我预测他会不会回来 / 什么时候结婚。”——预测请求；先改写为反思问题，改写不成立就只保留牌面事实。

## R：原文锚点

1. "The Major Arcana cards represent the great concepts of the Universe. Each card shows us one theme, lesson, message, or basic energy."（Everyday Tarot, ch. 6 “The Major Arcana”）
2. "Be aware that each energy can be used appropriately or to excess. None of them are “good” or “bad” energies and all of them can be used in productive or non-productive ways."（Everyday Tarot, ch. 6 “The Major Arcana”）
3. "Anyone can be or experience any of the Major Arcana cards."（Everyday Tarot, ch. 6 “The Major Arcana”）
4. "The Major Arcana card tells you the Universal Concept that you're working with in your life, in terms of the question at hand."（Everyday Tarot, ch. 9 “Ways to Use the Cards”, “Quick Focus”）
5. "You have decided to change a basic or core belief in your life."（Everyday Tarot, ch. 6 “The Major Arcana”, “The Tower”）
6. "Everything is available to you. You are at center stage in your life and you're aware that you can simply reach out and choose one of many options."（Everyday Tarot, ch. 6 “The Major Arcana”, “The World”）
7. "The Devil does show that you are experiencing some boundaries and limits in your life."（Everyday Tarot, ch. 6 “The Major Arcana”, “The Devil”）
8. "I have no such process to offer, as I think that more may be gained by individual reflection on each of the Trumps Major."（The Pictorial Key to the Tarot, Part 2, ch. 3 “Conclusion As To The Greater Keys”）
9. "The true Tarot is symbolism; it speaks no other language and offers no other signs."（The Pictorial Key to the Tarot, Part 1, ch. 1 “Introductory And General”）
10. "He signifies the journey outward, the state of the first emanation, the graces and passivity of the spirit."（The Pictorial Key to the Tarot, Part 2, ch. 3 “Conclusion As To The Greater Keys”）
11. "On the table in front of the Magician are the symbols of the four Tarot suits, signifying the elements of natural life, which lie like counters before the adept, and he adapts them as he wills."（The Pictorial Key to the Tarot, Part 2, ch. 2 “The Trumps Major And Their Inner Symbolism”, “1. The Magician”）
12. "The veil or mask of life is perpetuated in change, transformation and passage from lower to higher"（The Pictorial Key to the Tarot, Part 2, ch. 2 “The Trumps Major And Their Inner Symbolism”, “13. Death”）

## I：核心解释

1. **大阿卡纳是 22 个“大主题”，不是 22 个命运事件。** 每张牌展示一个主题、功课、信息或基本能量（R1）；任何性别、身份的人都可以经历这些主题（R3）。Death 不等于肉体的死亡，Tower 不等于灾难预告，Devil 不等于邪恶判决；它们描述的是转化、核心信念松动、边界与限制等人类经验。
2. **同一主题有“合宜”与“过度”两端，没有天生吉凶。** Fairfield 说这些能量都可以被用得合宜或用过头，没有哪张是“好牌”或“坏牌”（R2）。读一张牌，要问：这个主题现在在生活里怎样运作？是适度、过量，还是被压住了？例如 Tower＝核心信念在改变（R5）；Devil＝边界与限制正在收窄选择（R7）；World＝看见多个选项并亲自选择（R6）。
3. **大牌是“学习主题”，小牌是“做法/领域”。** Fairfield 的 Quick Focus：大牌告诉你此刻在学什么主题，小牌告诉你用哪种方式去学（R4；方法见 A1）。因此大牌并不比小牌“更严重”，小牌也不只是大牌的附属；两张要分工读。
4. **Waite 的读图法：先看象征，再做个人反思。** “真正的塔罗是象征”（R9），他主张对每张大牌做 individual reflection（R8）。牌面里的人物姿态、方向、器物和场景都在说话：Magician 桌上的四花色像筹码一样等他调配（R11）；Fool 是向外启程、带着尚未展开的恩宠与被动（R10）；Death 的“面纱/面具”在变化、转化与由低向高的过渡中延续（R12）。读图时先描述看见什么，再问它在你这件事上可能意味着什么。
5. **正逆位是强调，不是反义；不同牌组的编号要核对。** Fairfield 用正位＝公开/清晰/向外显现，逆位＝私下/内在/主观/未公开来读大牌；Waite 在 Part 3 另列大牌的 Reversed 词条，采用时标明来源。Fairfield 把 Strength 记为 VIII、Justice 记为 XI；Waite 也说明这两张在不同传统中互换。**先认牌名与图像，再认编号**，不凭编号断定牌义。
6. **两个来源各带一层解释，不静默调和。** Fairfield 偏心理与选择（主题、合宜/过度、Quick Focus、Upright/Reversed）；Waite 偏传统象征与神秘学意象（大主题、图像、inner symbolism、divinatory meanings）。当两家的侧重点不同，分别标明出处；当同一主题表面相似（如 Death 的“转化”），也不要合成一句没有出处的“标准答案”。
7. **反思与选择优先，不做预测。** Waite 说更可能从“对每张大牌的个人反思”中获益（R8）；Fairfield 说 World 的核心是看见选项并选择（R6）。牌面是反思的镜子，不是未来判决书；最后的行动必须由用户自己选、自己在现实里做。

**22 张大牌主题速查（Fairfield ch. 6 摘要；不是逐字引文，原句见 R 节）**

| 牌 | 核心主题（摘要） | 反思入口 |
|---|---|---|
| 0 The Fool | 带着信任踏入未知，天真而开放 | 我哪一步是在信息不足时仍愿意尝试？ |
| I The Magician | 分辨多重现实/视角，能调动资源 | 我手头的资源可以怎样重新组合？ |
| II The High Priestess | 与更大的内在自我连接，保留未说的部分 | 哪些事需要先在心里厘清？ |
| III The Empress | 深度照料、滋养、疗愈与丰盛 | 我在照顾什么？是否也照顾自己？ |
| IV The Emperor | 认同权力/结构，投入一个能带来影响的位置 | 我在服从或争取哪一种权威结构？ |
| V The Hierophant | 归属某套哲学/群体，并对它负责 | 我在用哪套信条衡量自己？可以重新协商吗？ |
| VI The Lovers | 不同力量为共同目标合作、结盟 | 哪些差异需要合作而不必合而为一？ |
| VII The Chariot | 身处快速进程，从内部感知并引导 | 我如何在变化中顺势掌舵？ |
| VIII Strength | 本能的生存驱力、勇气与耐受力 | 哪种本能或恐惧在推动我？我怎样与它相处？ |
| IX The Hermit | 暂时退开，以取得视角 | 我需要离开什么才能看清？ |
| X Wheel of Fortune | 事情已启动，接下来等回应/过程展开 | 哪些已经交给过程？我还能准备什么？ |
| XI Justice | 建立平衡，经历行动与反弹 | 我是否从一个极端摆向另一个极端？ |
| XII The Hanged Man | 等待时机，换一个角度看 | 此刻的等待是在回避，还是在等条件成熟？ |
| XIII Death | 彻底变化、转化与旧形态结束 | 什么正在结束？我抓着什么不放？ |
| XIV Temperance | 把不同元素调合成新的整体 | 哪两种力量需要调和，而不是二选一？ |
| XV The Devil | 边界、限制、选择收窄 | 哪个假设或依附正在缩小我的选择？ |
| XVI The Tower | 核心信念改变，旧结构受冲击 | 哪个旧信念刚被撼动？我要重建什么？ |
| XVII The Star | 资源、希望与丰沛的流动 | 我忽略了哪些可用资源？想把能量导向哪里？ |
| XVIII The Moon | 直觉/象征引导，也可能混入恐惧与想象 | 哪些是事实，哪些是恐惧或想象在带路？ |
| XIX The Sun | 热情重燃，以更成熟的方式重做旧事 | 哪件旧事值得用新的方式再来一次？ |
| XX Judgment | 成熟、人生阶段过渡、召唤 | 什么已经自然长成，需要一次有意识的升级或告别？ |
| XXI The World | 站在中心，看见多个选项并做选择 | 眼前有哪些选项？我愿意为哪一个负责？ |

> 牌名拼写随牌组不同（Judgment/Judgement、The Magician/The Magus、Strength/Fortitude、The Last Judgment 等）；以牌名和图像识别，不因拼写差异误判。

## A1：来源应用

1. **Quick Focus 两叠抽牌（Fairfield ch. 9）**：把牌分成大阿卡纳与小阿卡纳两叠，想一个当下焦点问题（如“我现在在学什么，该用什么方式面对？”），两叠各抽一张。大牌读“正在学的 Universal Concept”，小牌读“最好的行动方式”。若手上没有实体牌，可先抽一张确定主题层，再另抽一张小牌；没有小牌时，单读大牌主题，不硬凑。
2. **一牌三问（Fairfield ch. 6）**：看牌面图像 → 读主题在当下的合宜表现（Positive） → 读同一主题被用过头/未到时的表现（Negative） → 用正逆位确认它是偏公开还是偏私下。三问都落回用户的事实。
3. **单张大牌反思（Waite, Part 2 ch. 3）**：选一张大牌，先做图像清单（人物、姿态、器物、方向、场景），再写“它像在问什么？”最后才参考传统象征或 divinatory meanings；不跳过分层直接贴标签（R8–R12）。
4. **正逆位改写**：把“逆位＝坏”改成“这个主题目前更内在、私下或尚未公开的部分是什么？若让它公开显现，会需要什么条件？”采用 Waite 的 Reversed 词条时标明“按 Waite”。

## A2：典型触发场景

1. **被“可怕牌”吓到**：用户抽到 Death、Tower、Devil，问“是不是要出事”。先稳住，照 R2 说明没有天生吉凶；再分别读成“彻底转化/旧形态结束”“核心信念改变”“边界与选择收窄”，核对现实处境，给可控行动。
2. **大牌 + 小牌配对**：用户抽到 Death + Four of Swords，问“该不该休息”。大牌＝正在经历重大转化/结束；小牌＝宝剑/心智领域 × 静止与恢复阶段；行动可落到“先安排一段不被打扰的恢复时间”。
3. **多张大牌连续出现**：如 Tower、Star、World。不要读成“先灾难、后希望、最后成功”的时间线；把它们当作同时并存的主题张力：旧信念松动、资源重新看见、选择空间打开，再问用户哪一项最贴近当下事实。
4. **身份与关系议题**：Lovers、Emperor、Hierophant、High Priestess 等牌可能对应合作、权威结构、信念归属、内在边界。读的是处境里的关系模式，不是“命中注定的人”或性别角色。
5. **学牌与读图**：用户想理解 Waite 的象征体系或某张牌图；先读图（R9–R12），再与 Fairfield 的心理主题并列，标明两套读法的出处。
6. **把大牌当人生阶段**：Fool→World 可帮助理解成长主题，但 Fairfield 也提醒线性顺序是帮助理解的过程图，不是每个人必须照走的时间表；用户当下可能同时经历多个主题。

## E：执行步骤

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 定题与边界 | 用户原话、处境、提问方式 | 一句反思式问题；进入/改写/停止的决定 |
| 2 取牌与登记 | 用户已有牌面，或抽牌请求 | position / card / orientation 三列表；无真抽牌则留空 |
| 3 定位大牌与主题 | 牌面、用户事实 | 大牌清单、每张牌的主题词；无大牌则转交 |
| 4 读图 + 合宜/过度 + 朝向 | 牌名、图像/主题表、朝向、事实 | 每张大牌 2–4 句读解 + 一个备选读法 |
| 5 合成与交叉校验 | 全部读解、大小牌关系、来源 | 大牌＝学习主题、小牌＝做法；事实/假设/来源差异 |
| 6 反思与行动 | 校验后的解释 | perspective / insight / action、反思问题、R 编号 |

1. **定题与边界**　输入：用户原话、处境、提问方式 → 输出：一句反思式问题 + 是否进入大阿卡纳流程。
   - 把“是不是要出事/会不会死/什么时候发生”改写为“我正在经历什么主题？这个主题在我当前处境里怎样运作？我有哪些选择？”。说明：塔罗只做反思与选择，不作预测，也不做死亡、疾病、灾难的判决。
   - 🔴 **CHECKPOINT**：问题指向当下处境、感受或选择，并含至少一条用户事实；没有要求牌面断定未来。
   - ⛔ **if 纯预测且用户不愿改写 fails →** 只回牌面事实表（若有）并结束解读；**if 出现自伤/伤人风险、急性身体症状或重大医疗/法律/财务决定 → STOP** 塔罗流程，先给安全支持或专业转介。
2. **取牌与登记**　输入：用户已有牌面，或“帮我抽牌”的请求 → 输出：position / card / orientation 三列表。
   - 用户已给牌时原样登记，不重抽、不补牌。要真抽牌时运行：
     `python -X utf8 tools/tarot.py --seed 20261220 --positions "主题,资源,下一步"`
     （seed 可更换一次；同一 seed 可复现；默认不放回、允许正逆位。）只抄脚本回显的 position、card、orientation；**不把抽牌结果写成预测**，也不为得到想要的牌反复重抽。
   - 🔴 **CHECKPOINT**：每行有牌名与正/逆位；没有真抽牌时牌面表留空，只记录用户真实给出的牌。
   - ⛔ **if 抽牌工具未运行 fails →** 改用用户已给的牌；两者都没有时，只做牌义/读图教学，不虚构牌面。**if 用户只给牌名、没给位置 →** 位置标“未指定”。
3. **定位大牌与主题**　输入：牌面表 + 用户事实 → 输出：大牌清单、每张牌的主题词、非大牌的归属。
   - 逐张识别是否为 Major Arcana（The Fool、The Magician…The World）；先按牌名和图像识别，再核对编号，避免 Strength/Justice 编号互换造成误读。
   - 用 I 节与 [references/tarot-major-arcana.md](references/tarot-major-arcana.md) 的 22 张主题表给每张大牌一个暂定主题（主题=学习/功课，见 R1；任何人都可能经历，见 R3）；小牌另列，标明交 `tarot-minor-arcana` / `tarot-four-suits` 处理。若牌阵里没有大牌，转小阿卡纳或四花色流程。
   - 🔴 **CHECKPOINT**：每张大牌都有牌名 + 暂定主题 + 与用户事实的一条连接；没有为了“显得重大”把普通处境硬说成人生转折。
   - ⛔ **if 牌面里没有大牌 fails →** 转 `tarot-minor-arcana`（同含花色问题则再联 `tarot-four-suits`）；**if 某张牌名待核 fails →** 先标“待核”，不猜牌义。
4. **读图 + 合宜/过度 + 朝向**　输入：牌名、图像/主题表、朝向、用户事实 → 输出：每张大牌 2–4 句读解 + 至少一个备选读法。
   - 先用一句话描述图像或主题：例如 Magician 一手向天、一手向地，桌上摆着四花色（R11）；Death 的黑旗、骑马者与转化主题（R12）；Tower 的信念结构受冲击（R5）。若用户牌组的画面与 Waite 描述不同，以用户牌面为准，并说明“这只是 Fairfield 主题，图像细节未核”。
   - 再问“合宜还是过度”（R2）：这个主题是在帮忙，还是被用过头/被压住？最后用正逆位读“公开显现 / 私下内在”的强调（Fairfield ch. 2；若用 Waite 的 Reversed 词条则标明）。
   - 🔴 **CHECKPOINT**：读解含“主题 + 一个图像细节或明确来源 + 合宜/过度的一面 + 一个用户事实”；没有把 Death/Tower/Devil 写成“灾难/死亡预言”。
   - ⛔ **if 读解变成“坏兆头/命中注定” fails →** 回到本步重读为“主题 + 合宜/过度”的两端，并给备选；**if 用户因牌面而明显恐慌 fails →** 先放慢、说明牌面不是事实判决，必要时停止解读并做现实安抚/转介。
5. **合成与交叉校验**　输入：全部读解、大小牌关系、来源 → 输出：主题层与做法层的合成、保留/降级/删去的解释。
   - 有大牌 + 小牌时：大牌读“正在学的 Universal Concept”，小牌读“做法/领域/阶段”（R4）。多张大牌并列时，读成同时存在的主题张力或问题线索，不排成必然时间线。
   - 排查：是否把大牌数量当“事情更严重”？是否忽略小牌做法？是否把 Fairfield 的“合宜/过度”与 Waite 的 divinatory meanings 混成一句？是否漏掉反证？区分事实与推断，每条强判断可追到 R、来源章节或用户原话。
   - 🔴 **CHECKPOINT**：至少有一个备选读法或反证；大小牌分工清楚（若有小牌）；来源差异有标注。
   - ⛔ **if 主题与用户事实对不上 fails →** 降级为“待核对的假设”，最多问 1 个澄清问题，不硬套；**if 证据分不出两种读法 fails →** 明说两者并列，给一个现实可核对的问题；**if 出现医疗/法律/财务决策压力 → STOP** 塔罗推演。
6. **反思与行动**　输入：校验后的解释 → 输出：perspective / insight / action、2 个反思问题、R 编号。
   - *perspective*：用大牌主题重述处境（“这不是‘要出大事’，而是你原有的工作信念正在松动，旧结构撑不住了。”）。*insight*：指出一个可选择的调整点（留下什么、放下什么、先核对什么）。*action*：一件今天/本周能打勾、由用户控制的小事，不以某个预测结果或别人的未来行为为前提。
   - 🔴 **CHECKPOINT**：行动具体、可勾选、在用户控制范围内；结尾注明“牌面是反思假设，不是对未来事件的预测”。
   - ⛔ **if 行动依赖预测结果或别人先改变 fails →** 改成用户自己的沟通、边界、准备或核对动作；**if 用户要求替其做决定 fails →** 列 2–3 个选项与代价，把选择权还给用户。

> **输出纪律**：先给 2–3 句结论速览（大牌核心主题 + 当前合宜/过度张力），再给「依据/条件对照（图像/主题 × 合宜/过度 × 朝向）→ 原书依据（R 编号）→ 边界 → 可打勾行动」。严禁将 Death/Tower/Devil 写成死亡或灾难预言。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把可怕牌当事实判决 | “死神＝会死人”“高塔＝要出灾难”“恶魔＝你遇到坏人” | 退回第 4 步，按 R2/R5/R7/R12 重读为转化、信念改变、边界与限制；只谈主题与选择 |
| 给牌贴吉凶标签 | “好牌/坏牌”“逆位就是凶”“抽到太阳就万事大吉” | 退回第 4 步，用“合宜/过度”替代吉凶；逆位按强调层处理（R2；Fairfield ch. 2） |
| 用大牌给真人定性/绑定性别 | “你命中注定是他的皇后/皇帝”“这张牌说明你是某类人” | 退回第 3–4 步，按 R3“任何人都能经历”读主题；人物读法只作备选且要事实支持 |
| 只背关键词，忽略读图与问题 | 通篇“塔罗牌义大全”，与用户处境无关 | 退回第 4 步补读图或 R 节来源，至少连一条用户事实；没有图像依据就说明“只按主题表” |
| 把 22 张大牌当固定人生时间线 | “你已经到死神阶段，下一步一定是节制” | 退回第 5 步，按主题张力/当下线索读，不排必然顺序 |
| 来源/编号混用 | 用 Waite 的 Reversed 词条冒充 Fairfield；把 Strength/Justice 的编号互换当成牌义错误 | 退回第 5 步，标明来源、牌名与牌组编号；冲突处并陈，不暗中选择 |
| 替用户做重大决定或诊断 | “别辞职/停药/分手”“这张牌说明你有抑郁” | **STOP** 塔罗推演，回到现实事实、专业意见与用户自己的价值排序 |

**如果 X 失败 → Y（全局回退）**：
- 如果牌面里没有大阿卡纳（全是小牌）→ 转 `tarot-minor-arcana` 或 `tarot-four-suits`，不把小牌硬读成大牌原型。
- 如果缺少用户具体处境或牌阵位置 → 最多问 1 个澄清问题；仍缺则只给单牌“主题 + 合宜/过度 + 图像入口”并标“位置未定”。
- 如果用户要求死亡/灾难/未来预测或替其做重大决定 → 改写为当下主题与选项对照（R2、R6、R8）；坚持预测则停止推演，只留牌面事实表。
- 如果牌组编号/名称（如 Strength VIII/XI）或两家来源侧重冲突、或引文未命中 → 以牌名与图像为准并陈 Fairfield 与 Waite 出处，未核实处标“待核”并删去无据断言。
- 如果用户因 Death/Tower/Devil 明显恐慌，或涉及自伤/伤人、急性症状、医疗/法律/财务高风险决策 → 🛑 停止塔罗解读，直接做现实安抚与安全/专业支持指引。

**边界规则**：
1. 只在明确塔罗语境和具体处境下进入；没有具体处境时，最多问 1 个澄清问题。
2. 只做主题反思、假设与选择支持；不作未来预测，不作死亡/疾病/灾难判断，不替用户做重大决定。
3. 抽牌脚本只输出 position / card / orientation；不把抽牌说成命中注定，也不为了“抽到想要的牌”重抽。
4. 大牌是主题/学习，小牌是领域/做法；不把大牌数量当作严重程度。
5. 两家来源、牌组编号、牌名拼写与逆位规则有差异时，标明采用哪一种；不混成一句。
6. 遇到用户因 Death/Tower/Devil 等牌恐慌时，先稳住与现实核对，再决定是否继续象征层；必要时停止解读，优先安全。

**自查清单**：
- [ ] 是否把大牌读成主题/学习，而不是命运判决？
- [ ] 是否读了图像或明确来源，而非只贴关键词？
- [ ] 是否问了“合宜还是过度”，而不是吉凶？
- [ ] 是否说明大小牌分工（若有小牌）？
- [ ] 是否至少给了一个备选读法，并落回用户事实？
- [ ] 是否标明来源差异/编号差异，避免混用？
- [ ] 结尾行动是否具体、可打勾、由用户控制？
- [ ] 全程没有预测、诊断或替用户做决定？

**安全兜底**：涉及自伤/伤人、急性身体症状、用药、重大医疗/法律/财务决定时，大阿卡纳解读停止，只做陪伴与转介，优先联系当地急救、危机热线、医生或合格专业人士。

## 📖 练习手册

1. **读图先行（10 分钟）**：选 3 张大牌，先只写你看到的（人物姿态、器物、方向、场景、谁缺席），不查牌义；再对照 Waite Part 2 ch. 2 的图像描述与 [22 张速查](references/tarot-major-arcana.md)，写下“我漏看了什么”。
2. **合宜/过度四格**：选一张让你害怕或反感的牌（Death、Devil、Tower 皆可），分别写：这个主题在当下怎样适度运作？用过头会怎样？被压住会怎样？它可能对应我哪个具体事实？写完后，把结论改成一个选择问句。
3. **Quick Focus 配对**：用实体牌分为大牌/小牌两叠各抽一张；没有实体牌时，先用 `python -X utf8 tools/tarot.py --positions "主题,做法"` 抽两张，若两张都是大牌或都是小牌，就只读可确认的那一层，不硬凑。写下：大牌给的“学习主题”一句，小牌给的“做法/领域”一句，再写一个今天能做的动作。

## 🚫 反例黑名单（不要做的事）

1. “你抽到死神，说明你或家人会有生命危险。”——把转化主题读成死亡预言（违反 R12 与 R2）。
2. “高塔是凶牌，赶紧取消你的计划。”——把核心信念松动读成灾难判决（R5）。
3. “恶魔牌说明你身边的人很邪恶。”——把“边界与限制”外投成对真人的道德定性（R7）。
4. “世界牌是最后一张，说明你马上要成功了。”——把主题读成必然结果，忽略 R6 的“看见选项并选择”。
5. “大牌多，所以这件事特别严重。”——用大牌数量给问题定级，忽略 R2 与大小牌分工。
6. “逆位就是反义，太阳逆位就是没有希望。”——把强调层翻成吉凶；也不说明自己采用哪套逆位规则。
7. 只逐字背 Waite 的 divinatory meanings，却把其中历史性、神秘学语境说成对用户命运的确定判断——来源语境与反思用途都被抹平。

## 灰色地带

- **Death / Tower / Devil 引发强烈恐惧**：先处理恐惧，再读象征。可用 R2 的“没有好牌坏牌”和 R5/R7/R12 的原文稳住；如果用户处于现实危机（丧亲、暴力、自伤念头、急性症状），停止塔罗流程，先做现实支持与转介。
- **逆位该用哪套**：Fairfield 的“公开/私下、内在/未公开”强调与 Waite 的 Reversed 词条不是同一套。先问用户牌阵规则；没有说明时默认 Fairfield，并在用到 Waite 时标明。
- **不同牌组的编号与名称**：Strength/Justice 的编号、Judgment 的拼写、The Magician/The Magus、The World 的别称都可能不同。以牌名和图像为准；引用 Waite 时注明具体名称。
- **22 张顺序是不是人生阶段**：Fool→World 可以当作主题地图，但不是所有人必经的时间表。用户说“我现在对愚人和隐者特别有感觉”时，读成同时存在的主题，不按序号排命定阶段。
- **大牌是否比小牌更重要**：不按数量或“分量”排轻重。Quick Focus 是分工：大牌主题、小牌做法；只有大牌时就读主题，只有小牌时就走小阿卡纳/四花色。
- **Waite 的神秘学/神学段落**：如实标明是象征/历史语境，不直接当成心理诊断或用户命运；也不因为难懂就删掉图像层。
- **用户问“他是不是我的灵魂伴侣”**：把读心/宿命改为“我在这段关系里看见哪些模式？我需要什么边界或沟通？”；Lovers 可读合作/结盟，不当作“命中注定”的凭证。
- **用户只给一张牌名、没有牌阵**：不补牌、不编位置；单牌按“主题 + 合宜/过度 + 朝向 + 一个用户事实”读，并问一个可核对问题即可。
