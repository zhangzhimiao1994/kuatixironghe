# 大阿卡纳来源地图与练习表

配套 skill：[tarot-major-arcana](../SKILL.md)。本页把 R 节 12 条英文引文钉回原书，附 22 张大牌的“主题 + 图像”速查、来源差异说明与可填写练习纸。

## 1. R 引文来源对照

| R | 引文起句 / 关键词 | 来源文件与定位 | 章节 | 用途 |
|---|---|---|---|---|
| R1 | “The Major Arcana cards represent the great concepts...” | `sources/everyday-tarot.txt` 第 23 行 | Everyday Tarot, ch. 6 “The Major Arcana” | 大牌＝主题、功课、信息、基本能量 |
| R2 | “Be aware that each energy can be used appropriately or to excess...” | `sources/everyday-tarot.txt` 第 23 行 | Everyday Tarot, ch. 6 “The Major Arcana” | 没有天生吉凶，只有合宜/过度 |
| R3 | “Anyone can be or experience any of the Major Arcana cards.” | `sources/everyday-tarot.txt` 第 23 行 | Everyday Tarot, ch. 6 “The Major Arcana” | 不绑定性别、身份或命定角色 |
| R4 | “The Major Arcana card tells you the Universal Concept...” | `sources/everyday-tarot.txt` 第 29 行 | Everyday Tarot, ch. 9 “Ways to Use the Cards”, “Quick Focus” | 大牌＝正在学的主题；与小牌分工 |
| R5 | “You have decided to change a basic or core belief in your life.” | `sources/everyday-tarot.txt` 第 23 行 | Everyday Tarot, ch. 6 “The Major Arcana”, “The Tower” | Tower＝核心信念改变，不是灾难预言 |
| R6 | “Everything is available to you. You are at center stage...” | `sources/everyday-tarot.txt` 第 23 行 | Everyday Tarot, ch. 6 “The Major Arcana”, “The World” | World＝看见多个选项并亲自选择 |
| R7 | “The Devil does show that you are experiencing some boundaries and limits...” | `sources/everyday-tarot.txt` 第 23 行 | Everyday Tarot, ch. 6 “The Major Arcana”, “The Devil” | Devil＝边界、限制、选择收窄 |
| R8 | “I have no such process to offer...” | `sources/pictorial-key-to-the-tarot.txt` 第 23 行 | The Pictorial Key to the Tarot, Part 2, ch. 3 “Conclusion As To The Greater Keys” | Waite 主张对每张大牌做个人反思 |
| R9 | “The true Tarot is symbolism...” | `sources/pictorial-key-to-the-tarot.txt` 第 9 行 | The Pictorial Key to the Tarot, Part 1, ch. 1 “Introductory And General” | 先读象征，不把图像当装饰 |
| R10 | “He signifies the journey outward...” | `sources/pictorial-key-to-the-tarot.txt` 第 23 行 | The Pictorial Key to the Tarot, Part 2, ch. 3 “Conclusion As To The Greater Keys” | Fool＝向外启程、原初流溢、恩宠与被动 |
| R11 | “On the table in front of the Magician...” | `sources/pictorial-key-to-the-tarot.txt` 第 21 行 | The Pictorial Key to the Tarot, Part 2, ch. 2 “The Trumps Major And Their Inner Symbolism”, “1. The Magician” | Magician 桌上四花色＝可被调配的自然元素 |
| R12 | “The veil or mask of life is perpetuated in change, transformation...” | `sources/pictorial-key-to-the-tarot.txt` 第 21 行 | The Pictorial Key to the Tarot, Part 2, ch. 2 “The Trumps Major And Their Inner Symbolism”, “13. Death” | Death＝变化、转化、由低向高的过渡 |

**复核方法**：把 SKILL.md 的 R 节引文与对应源文件先做 Unicode NFKC、弯引号/破折号归一、连续空白折叠，再做子串比对。本 skill 的 12 条引文均为对应源文件的归一化子串（12/12）。

## 2. 22 张大牌：主题 + 图像速查

> 主题列为 Fairfield ch. 6 的中文摘要；图像列为 Waite 原文的中文摘要（主要见 Part 1 ch. 2、Part 2 ch. 2、Part 2 ch. 3）。两列都是转述，不是引文；逐字依据见 SKILL.md R 节与源文件。

| 牌（简称） | Fairfield 主题（ch. 6 摘要） | Waite 图像线索（摘要） |
|---|---|---|
| 0 The Fool | 带着信任踏入未知，天真、开放、感到被保护 | 背着小包（wallet）的旅人，不知自己临近悬崖，狗/动物在旁；Part 2 ch. 3 称其为“向外启程” |
| I The Magician | 分辨多重现实/视角，知道现实可以被不同方式描述 | 一手举杖向天、一手向地；头顶横“8”字生命符号；桌上摆着四花色象征物，像筹码一样被他调配 |
| II The High Priestess | 与更大的内在自我连接，超越眼前限制；表面可能显得疏离 | 脚下新月、角形冠冕、黑白双柱、帷幕；手中书卷部分被斗篷遮住，“有些话被暗示，有些被说出” |
| III The Empress | 深度去爱、照料、疗愈与滋养；能回应自己与他人的需要 | 端坐的丰饶形象，华服、十二星冠、成熟的麦田、维纳斯符号的盾牌 |
| IV The Emperor | 认同并投入一种能带来影响的力量/结构；可能让渡部分个体性 | 戴冠君主，手持十字形权杖与地球仪，宝座饰有公羊头 |
| V The Hierophant | 选择一套哲学/群体并忠于它，以它衡量行动、承担责任 | 三重冠冕，坐在两根柱子之间，手持三重十字权杖，作祝福手势 |
| VI The Lovers | 两股或多股力量为了共同目标合作、结盟，不必然合而为一 | 太阳当空，有翼人物在两人上方伸展双臂，前方一对男女如伊甸园中的亚当与夏娃 |
| VII The Chariot | 身处快速变化中，从内部感知并引导进程，而不是站在外面控制 | 披甲王子手持出鞘的剑，立于战车之上；传统图像中有拉车的兽与御者 |
| VIII Strength | 本能的、生存层面的驱力；直面而非逃避这股力量 | 女子合上狮子的嘴；狮子的缰绳是花环；头顶有与 Magician 相同的生命符号 |
| IX The Hermit | 暂时从人群/日常中退开，以取得视角，再回到处境中 | 独立高处的年长身影，提着灯；Waite 说灯中是一颗星，灯光未被斗篷遮住 |
| X Wheel of Fortune | 事情已经启动，接下来等待过程、他人或更大力量回应 | 轮盘、斯芬克斯与四活物（四福音书/以西结异象中的形象）；象征流动的宇宙与人生起伏 |
| XI Justice | 建立平衡，经历行动与反弹；一个极端会摆向另一端 | 如 High Priestess 般坐在双柱之间；象征道德原则与平衡（传统图像兼有天平与剑） |
| XII The Hanged Man | 等待时机与条件成熟；从另一个角度观察，暂不行动 | 倒悬于 Tau 形十字架（活的树，有叶）；头有光晕；面容是“深度入迷，不是痛苦”；整体是悬置的生命，不是死亡 |
| XIII Death | 彻底变化、转化、蜕变；旧形态需要被结束，才能生成新东西 | 黑旗上有神秘玫瑰（象征生命），神秘骑士缓行，国王、孩童、少女与主教在他面前；双柱之间升起太阳 |
| XIV Temperance | 把不同元素混合、相互影响，形成大于部分之和的新整体 | 有翼天使，额上有太阳记号，胸前有方形与三角形记号；把生命精华从一杯倒向另一杯 |
| XV The Devil | 正在经历边界与限制；选项收窄，生活变得更结构化、更不灵活 | 有翼的羊头形象立于祭坛，倒转的火炬、倒五角星；祭坛前两个被锁链系住的人物，一男一女 |
| XVI The Tower | 改变了生活中的一个基本/核心信念；旧结构受到冲击，连锁反应展开 | 高塔被闪电击中，人物坠落，建筑崩解（Part 1 称“Tower struck by Lightning”） |
| XVII The Star | 体验到丰沛、流动的资源，能把能量导向想去的地方 | 一颗八芒大星与七颗小星；裸身女子一脚踏水、一脚踏地，从两只大罐倒出生命之水 |
| XVIII The Moon | 被直觉、梦境或象征引导；想象活跃，也可能混入恐惧 | 月光照着两塔之间的路；狗与狼，以及从水中浮出的无名生物；从水之深处走向未知 |
| XIX The Sun | 热情重燃，以新的、更成熟或更有玩心的方法重做旧事 | 裸身孩童骑白马，手持红旗；太阳照耀，从过去的围墙/庇护中出来 |
| XX Judgment | 自然的成长与成熟；进入人生新阶段的仪式性过渡 | 天使在云中吹响带十字的号角；男女与孩子从墓中起身，神情是惊叹、敬拜与狂喜 |
| XXI The World | 站在自己的中心，看见多个选项，并知道自己要亲自做选择 | 椭圆花环中的舞者，四活物分布在四角；舞者被风以轻纱束腰，自由舞动 |

### 牌名/编号差异

- Fairfield 将 **Strength 记为 VIII、Justice 记为 XI**；Waite 在 Part 2 ch. 2 说明这两张在不同传统中互换（他沿用 Strength=8、Justice=11 的常见次序，也指出互换存在）。读牌时先认牌名与图像，再记编号。
- Waite 用 “The Last Judgment”（或 “Judgment”）、 “The Magician”、 “Strength, or Fortitude”；Fairfield 用 “JUDGMENT”“THE MAGICIAN”“STRENGTH”。牌名拼写差异不等于不同牌。

## 3. Quick Focus：大牌与小牌的分工

Fairfield ch. 9 的 Quick Focus：把牌分成大牌、小牌两叠，针对一个当下焦点问题各抽一张。

- **大牌**：你此刻正在学习的 Universal Concept（普遍主题），例如 Death＝再生与转化、Devil＝限制与结构、Lovers＝合作（ch. 9）。
- **小牌**：做这件事的最佳方式/领域。例如 King of Cups＝结束旧关系模式；Four of Swords＝按自己的想法行动；Five of Pentacles＝挑战旧的安全模式；Page of Wands＝在身份上冒险（ch. 9 中的例子）。
- 用法：不要把大牌读成“事件预告”，也不要把小牌降格成“细节”；它们是“学什么”与“怎么学”的分工。

## 4. 来源差异与使用规则

1. **Fairfield 的心理/选择读法 vs Waite 的象征/神秘学读法**：Fairfield 将大牌读成普遍主题与人生功课，强调合宜/过度、正逆位强调与 Quick Focus；Waite 提供 inner symbolism、图像细节、传统 divinatory meanings 与神秘学/宗教语境。两者并陈，逐条标出处；不把 Waite 的历史语境改写成心理诊断，也不把 Fairfield 的选择读法说成 Waite 的原意。
2. **正逆位**：Fairfield 在 ch. 2 将对大牌的正逆位分析描述为“更微妙而深化”，并在 ch. 6 为每张大牌列 upright 与 reversed 应用；Waite 在 Part 3 ch. 3 为每张大牌列 Reversed 词条。采用哪套就标明哪套，不把“私下/内在”与 Reversed 词条拼成同一句。
3. **图片版本**：Waite 的图像描述基于他当时的牌组/文字，Rider–Waite–Smith 等现代牌组细节可能略有差异；用户牌面与描述不同时，以用户实际看见的图为准，并说明“此图像细节来自 Waite 文本”。
4. **编号与牌名**：Strength/Justice 的编号在不同牌组/传统中互换；先认牌名/图像再认编号。
5. **大牌与小牌的边界**：Waite 在 Part 3 ch. 1 把宫廷牌视为大牌与小牌之间的“桥”，Fairfield 则把宫廷牌当作小牌的阶位。按各自来源使用；不把宫廷牌硬算作大牌。

## 5. 可填写练习表

> 抽真牌时用 `python -X utf8 tools/tarot.py --positions "主题,资源,下一步"`（按需加 `--seed`），只把回显的 position / card / orientation 抄进表；不在表里写预测。

### A. 读图清单（先不查牌义）

选一张大牌：________________

- 画面里有哪些人物、动物、器物、建筑、方向、光线？
  ____________________________________________________________
- 谁在看谁/看向哪里？谁的姿态最吸引我？哪里让我不舒服？
  ____________________________________________________________
- 我第一反应想到的现实处境是：
  ____________________________________________________________

### B. 主题 / 合宜 / 过度 / 朝向

- Fairfield 主题（用自己的话，不抄词典）：____________________________
- 这个主题在当前处境里“合宜”的一面：____________________________
- 用过头或被压住的一面：____________________________
- 正/逆位的强调（公开显现 / 私下内在；若用 Waite Reversed 则注明）：____________________________
- 与用户事实的连接：____________________________________________________________

### C. Quick Focus 配对（可选）

| 层 | 牌 | 正在学什么 / 用什么方式 | 与事实核对 |
|---|---|---|---|
| 大牌（主题/学习） |  |  |  |
| 小牌（做法/领域） |  |  |  |

### D. 下一步

- 一个今天/本周能打勾、由我控制的小行动：____________________________
- 一个可核对的问题（若两种读法都成立）：____________________________
- 安全自查：我有没有把牌说成死亡/灾难/疾病/命中注定？若有，改回“主题 + 合宜/过度 + 假设 + 自己的选择”。
