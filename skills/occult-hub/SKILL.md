---
name: occult-hub
description: 当用户显式请求西方秘学（含 Picatrix、Agrippa、行星护符、魔法方阵等）、需要总入口分流到各 occult-* 子 skill 时使用；负责准入条件、输入检查、路由与边界；不承诺结果、不替用户做决定。
input_schema:
  required: [user_message]
  optional: [question, time_and_place, context]
output_schema:
  primary:
    perspective: string
    insight: string
    action: string
  secondary: [route, missing_info]
---

# 西方秘学总入口

**来源**：`sources/picatrix.txt`（《Picatrix／Three Books of Occult Philosophy》）｜证据等级：firsthand（原书原话）/ reliable-secondary（可靠转述）/ inference（推断，须标注）｜全表速查与工作纸：[references/occult-hub.md](references/occult-hub.md)

## 触发条件

**准入条件（语义触发）**：用户涉及象征对应、仪式感与节律、时机选择、行星意象、护符/符号象征、大宇宙与小宇宙共振、深度精神修炼，或出现「西方秘学、神秘学、魔法、仪式、Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa」等词时进入（术语问句算显式）。：只在用户显式要「西方秘学、Picatrix、占星魔法、行星护符、魔法方阵、阿格里帕、Agrippa、Three Books of Occult Philosophy」时进入；术语问句算显式。泛化词（魔法、仪式、占星、星座、神秘学）单独出现不算；闸门没过整行不显示。

**应该触发**：
- 用户显式点名西方秘学并问总览/怎么读/某主题该走哪一支。
- 术语问句（“西方秘学是什么”“这个体系怎么读”）算显式。

**不应触发**：
- 只用泛化词、未显式点名西方秘学。
- 要求断终身、诊断、替人做重大决定，或跨到其他体系。

## R：原文锚点





1. In short, Magic is that whose cause is hidden from most minds and whose derivation is difficult to deduce.（《Picatrix》·Book I·总入口引文）
2. Magic is divided into two parts: the theoretical and the practical. The theoretical is the knowledge of the positions of the fixed stars, for their positions are the loci of forms, and how they cast their rays upon the planets, and the configurations of their relationships...（《Picatrix》·Book I·总入口引文）
3. The order and procefs of all thefe I (hall endeavor to deliverin thefe three Books : Whereof the firft contains natu- rall Magick, the fecond Celeftiall, and the third Ceremoniall.（《Three Books of Occult Philosophy》·总入口引文）
4. We have already described to you, O observer, in the preceding treatise regarding the actions of talismans and images, their influences, their proportions, and their pairings, as much as we were able to bestow upon you. We noted that everything formed in the belly of the earth, upon its surface, and in the air above and beyond it, has a form in the celestial sphere904 that resembles its own form, a shape that corresponds to it, and a counterpart that is its likeness. For whenever the Sun reaches a position in the sphere through its perpetual motion, it performs an action different from the one before it; thus its actions are diverse and perpetual. This is due to the changing positions of the wandering planets905 and the fixed stars in their dwellings. Therefore, whenever there is a need to set something in motion...（《Picatrix》·Book I·总入口引文）
5. ...one observes the proper time for it. When its form moves within the celestial sphere907 and aligns with the place where the action is intended to occur, we activate its nature by incorporating something terrestrial or aerial that resembles both natures. From this, a great spiritual movement occurs within the terrestrial object according to the intended purpose. For talismans act through two directions: one is celestial and the other is terrestrial. This is what I have deposited in this treatise regarding the types of magic related to the science of talismans908 in its high and noble status.（《Picatrix》·Book I·总入口引文）
6. Know that whoever makes a choice of timing has effectively created a talisman; this is an essential principle. The finest type of common magic is speech and similar gestures, as indicated by the Prophetic saying83: “Truly, some speech is magic.” Included in this is the statement of Al-Mu’ayyad citing “Plato” in the Book of Chapters: “Just as a friend may become an enemy to you through foul speech, so an enemy is turned into a friend through kind speech.” Is this not a form of magic?（《Picatrix》·Book I·总入口引文）
7. The reality of the Talisman tilsam: an object inscribed with astrological symbols to exert influence is that its name is its own reverse: it is the Subjugator80. This is because it is made of the essences of subjugation and domination. It acts upon that for which it was composed with an act of overcoming and force, using numerical proportions and celestial secrets placed within specific bodies at favorable times, accompanied by strengthening incenses that attract the spirituality of that talisman.（《Picatrix》·Book I·总入口引文）
8. asserting that magic is not a set of superstitions but the ultimate refinement of natural philosophy. It defines the magician as a practitioner who understands the “chain of being” and the subtle influences that descend from the celestial spheres to the terrestrial realm.（《Picatrix》·Introduction·总入口引文）
9. The text is structured into four distinct books, or treatises, which transition from theoretical cosmology to the practicalities of ritual and talismanic construction.（《Picatrix》·Introduction·总入口引文）
10. Book II focuses on the movements of the heavens, the significance of the 28 Mansions of the Moon, and the mathematical precision required to capture planetary “spirits” within physical objects. Book III expands the practitioner’s toolkit, detailing the correspondences between the planets and specific stones, plants, animals, and metals. It includes elaborate instructions for the creation of planetary inks and the timing of operations according to electional astrology. Book IV is perhaps the most famous and controversial section, containing the purported rituals of the Sabians of Harran—a pagan community in Upper Mesopotamia known for preserving Hellenistic Hermeticism.（《Picatrix》·Introduction·总入口引文）
11. Throughout the work, the author emphasizes that a talisman is a “living body”（《Picatrix》·Introduction·总入口引文）
12. an object animated by the specific configuration of the stars at the moment of its creation.（《Picatrix》·Introduction·总入口引文）
13. Know, my brother, that some magic is attained89 and some is based on artifice.（《Picatrix》·Book I·总入口引文）
14. The second treatise is on celestial images and their actions, explaining the secrets of their workings that the Sages concealed, and providing examples of how magic is borrowed65 into this world—called the World of Generation and Corruption66—from the celestial world67. It also explains the reason that led Plato to speak of the unification of forms.（《Picatrix》·Book II·总入口引文）
15. The third treatise concerns the shares of the planets in the three offspring68, for there is nothing in the world of generation and corruption capable of receiving magical work except them. The elements69 are impossible to work with directly as they are fluid and prone to constant change; thus, only these three remain.（《Picatrix》·Book III·总入口引文）
16. The fourth treatise is on the magic of the Kurds, the Nabateans, and the Abyssinians, including examples of mechanical tricks70, which are the finest types of magic. I shall complete this objective as is required, without stinginess or concealment. I ask God for help in completing what we have intended, for He is the Master of that, and with His help, I begin.（《Picatrix》·Book IV·总入口引文）
17. Know, O brother—may God illuminate your intellect—that Wisdom is the most sublime of gifts and the best of acquisitions. For Wisdom is the knowledge of the remote causes71 by which the existence of all beings and the existence of causes...（《Picatrix》·Book I·总入口引文）
18. The First is the cause of what is below it, and there is no cause above it. He knows how the lower beings ascend to one another until they terminate at the First. Then, He knows how the Divine Governance (tadbir—the orderly management of the universe) begins from the First and is received by all existents in their proper order until it reaches the very last of them. This is Wisdom in reality.（《Picatrix》·Book I·总入口引文）
19. Through Wisdom—may God strengthen you—one finds a majestic and vast expanse; seeking it is both a religious duty and a virtue. This is because it illuminates the intellect (‘aql) and the soul (nafs) with the eternal, beautiful Light when they seek it. It leads them to renounce this decaying, fading world once they understand its true meaning and vitality, and it makes them long to transition to that high and exalted world which is their starting point, their place of return, their origin, and their final resting place.（《Picatrix》·Book I·总入口引文）
20. There, God shall comfort them and reveal to them the nature of the Cause of the world and its effect, and the reason why the Cause manifests the effect. Wisdom is the intermediary between the two, so that they may know with necessary certainty that God Almighty is the Cause of the world and the world is His effect.（《Picatrix》·Book I·总入口引文）
21. The reason [for creation] is His making them worship Him through their knowledge of Him and their acknowledgment of His existence, as the Almighty said:a) “And I did not create the jinn and mankind except to worship Me”72, meaning “to know Me.” He protects them and provides for them so they might thank and praise Him. He makes miserable whomever He wills and grants happiness to whomever He intends, keeping those He loves with Him in bliss that never perishes.（《Picatrix》·Book I·总入口引文）
22. Wisdom has three essential characteristics: it grows and never decays, it shines and never fades, and it manifests itself to be contemplated without being distant. It also has three governing powers: it restrains [from evil], it disciplines, and it does not turn toward those who desire to abandon it.（《Picatrix》·Book I·总入口引文）
23. This is achieved by being certain of their existence and knowing what they are and how they are. Even though they are numerous, they ascend in an orderly fashion to a single Existent who is the cause of those distant things and the proximate things below them. That One is the First in reality. His subsistence does not depend on the existence of anything else; rather, He is self-sufficient, needing no existence from another.（《Picatrix》·Book I·总入口引文）
24. He cannot be a body at all, nor can He exist within a body. His existence is a unique kind of existence, distinct from that of all other beings. He shares no common essence with them; if there is any shared terminology, it is in name only (homonymous—sharing a name but not a definition), not in the actual meaning understood by that name. He can only be one, and He is the One in reality. He is the one who bestowed upon all other beings the unity by which we are able to say of every existent that it is “one.” He is the First Truth (al-Haqq—The Real) who grants reality to everything else, while His own reality is self-sufficient.（《Picatrix》·Book I·总入口引文）



## I：核心解释

1. 本入口只做一件事：先核对准入条件，再按问题路由到对应子 skill；不在入口层抢答子领域的结论。
2. 原书条件与边界由子 skill 的 R 节展开；入口引文用于总纲，不代替分题核对。
3. 缺输入先列缺、说明影响；不猜盘、不硬起盘。
4. 版本边界：Picatrix 用 Source Library AI 英译 v1.0.0（未经审校）；Agrippa 用 1651 年 OCR 文本，重要断句回页图核；两书并陈，说法不同各标出处。

## A1：来源应用

- 先辨问题落在哪个章节/主题，再选对应子 skill；一次问题跨多个主题时分清主次。
- 只引包内 `sources/` 文本；原书没有的条件不补写。

## A2：典型触发场景

1. 用户第一次接触西方秘学，问这个体系怎么看、该从哪里读。
2. 用户已经拿到相关文本/材料，想找对应分支来读条件。
3. 用户只问术语或篇目，不需要起盘。

## E：执行步骤

**输入→输出表**：
| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门 | 用户原话 | 是否进入 |
| 2 分词题/择时题 | 问题与材料 | 文本题/择时题与缺项 |
| 3 按 R 取总纲 | 主题 | R1–R24 总纲句 |
| 4 路由 | 主题与用户说法 | 1–2 个子 skill |
| 5 收口 | 子 skill 条件 | 文本答案/版本边界/不承诺 |

1. **过闸门**　输入：用户原话 → 输出：是否进入 + 命中的显式触发词。
   - 检查用户是否显式点名 西方秘学/Picatrix/占星魔法/行星护符/魔法方阵/阿格里帕/Agrippa/Three Books of Occult Philosophy；没有 → 整行不显示。
   🔴 **CHECKPOINT**：用户原话必须含至少一个显式触发词；泛化词（魔法、仪式、占星、星座、神秘学）单独出现一律不激活。

2. **分文本题与择时题**　输入：用户问题 + 已有材料 → 输出：文本题/择时题归类 + 缺项清单。
   - 纯篇目、术语、概念、体系总览 → 直接走第 3–4 步；涉及择时或行星时刻 → 才核对时间、地点、排盘条件，缺项只列缺，不硬起盘。
   🔴 **CHECKPOINT**：纯文本题绝不索要生日、时间或出生地点；缺时间地点的择时题只列 `missing_info`。

3. **按 R1–R24 取总纲原句**　输入：问题主题 → 输出：1–3 条对应 R 总纲原句 + 卷次（详见 [references/occult-hub.md](references/occult-hub.md) §B）。
   - 问「魔法是什么」用 R1/R2（定义、理论/实践二分）；问「三书分工」用 R3（自然/天界/仪式三书）；问「护符原理与天地两向」用 R4/R5；问「择时即护符/言语魔法」用 R6；问「护符定义/构成」用 R7；问「魔法定位与四卷结构」用 R8–R12；问「魔法获得/技艺二分与二至四卷大纲」用 R13–R16；问「智慧、第一因与创造目的」用 R17–R24。入口层只取 1–3 条对题总纲，具体条件交子 skill。

4. **路由到子 skill**　输入：主题 + 总纲判断 → 输出：1–2 个目标 `occult-*` 子 skill + 版本边界（Picatrix 为 Source Library AI 英译 v1.0.0 未经审校；Agrippa 为 1651 OCR 文本，重要处回页图核）。

**主题→子 skill 路由表**：
| 主题 | 子 skill |
|---|---|
| 魔法定义/智慧与第一因 | `occult-picatrix-wisdom-magic` |
| 人世/大宇宙对应 | `occult-picatrix-human-macrocosm` |
| 护符总论/构成 | `occult-picatrix-talismans` |
| 类别与星辰 | `occult-picatrix-categories-stars` |
| 国家与物性 | `occult-picatrix-nations-properties` |
| 复合操作 | `occult-picatrix-operations` |
| 行星精灵 | `occult-picatrix-planetary-spirits` |
| 行星宝石 | `occult-picatrix-planetary-stones` |
| 祷告/祝文 | `occult-picatrix-prayers` |
| 科学图像/护符原理 | `occult-picatrix-science-images` |
| 月之精灵 | `occult-picatrix-spirits-moon` |
| 物质/材料 | `occult-picatrix-substances` |
| 护符比例 | `occult-picatrix-talisman-proportions` |
| 黄道十二面 | `occult-picatrix-zodiac-faces` |
| Agrippa 边界/宗派 | `occult-agrippa-boundaries` |
| 天界操作 | `occult-agrippa-celestial-operations` |
| 对应体系 | `occult-agrippa-correspondences` |
| 神名/数字 | `occult-agrippa-divine-names`、`occult-agrippa-numbers` |
| 元素/行星德性 | `occult-agrippa-elements`、`occult-agrippa-planetary-virtues` |
| 图像/护符 | `occult-agrippa-images` |
| 魔法基础/仪式 | `occult-agrippa-magic-foundations`、`occult-agrippa-rites` |
| 音乐/占星 | `occult-agrippa-music-astrology` |
| 神秘德性/宗教 | `occult-agrippa-occult-virtues`、`occult-agrippa-religion` |
| 精灵/方阵 | `occult-agrippa-spirits`、`occult-agrippa-squares` |

5. **收口与安全核验**　输入：总纲 + 路由结果 → 输出：结论速览 + 路由表 + 版本边界 + 核对清单。
   🛑 **CHECKPOINT**：遇到就医、用药、危机、法律、投资或「教我做有效护符/保证灵验」请求 → 立即停在文本层并做现实安全分流，不输出操作步骤或效果承诺。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 入口层抢答子领域 | 不路由，直接给护符制作或择时结论 | 只给 R1–R24 的总纲；具体操作/条件交对应子 skill |
| 把两书混为一口价 | 用 Agrippa 的三书分工解释 Picatrix 的护符 | 标清是《Picatrix》还是《Three Books》，两书并陈 |
| 把历史对应当现实保证 | 说某物必受某行星控制/必灵验 | 只给书里说法；不做因果保证或现实操作 |
| 无章号却补造 | 给出未见 Chapter、说文本已审校 | 只标已核 Book/篇名；版本按 I 节声明 |

**如果 X 失败 → Y**：
- 如果闸门判定失败（只有魔法/星座/神秘学等泛化词）→ 不激活本 skill，整行不显示。
- 如果入口层抢答子领域 → 退回 R1–R24 总纲，给出 1–2 个目标 `occult-*` 子 skill 路由。
- 如果把两书混为一口价 → 拆开标注《Picatrix》（AI 英译 v1.0.0）与《Three Books》（1651 OCR），两书并陈。
- 如果引文回书核未命中或无章号 → 仅保留已核 Book/篇名，明说缺章或删去未核句，不补造。
- 如果用户要求择时保证、护符制作步骤或涉医疗/法律/投资决策 → 停在文本边界层，明确转现实专业渠道，不承诺超自然效果。


**边界规则**：
1. 只给文本条件与历史读法，不写「一定/必然/注定」，不承诺超自然效果。
2. 不替用户做医疗、法律、投资或职业决定。
3. R 缺章号或子 skill 无对应条时，明说缺依据，不补造。
**自查清单**：
- [ ] 是否显式点名秘学，且不抢答子领域？
- [ ] 是否按 R1–R24 分流并路由到子 skill？
- [ ] 是否两书并陈、标版本与卷次边界？
- [ ] 是否不给择时/护符制作保证？

**安全兜底**：涉及就医、用药、危机、法律或重大财产决定时，只做提醒与陪伴，不做诊断或代替专业意见。

## 📖 练习手册

1. **闸门与路由演练**：给定问题「Picatrix 里的行星石头怎么分？」，写出命中的显式词、应选总纲 R 编号（R10/R15）及目标子 skill（`occult-picatrix-planetary-stones`）。
2. **两书分界演练**：用户问「阿格里帕的三书分工和 Picatrix 四卷结构一样吗？」，用 R3 与 R9–R10、R14–R16 列一张两书对照表，并分别注明版本边界。
3. **纯文本 vs 择时题判别**：区分「Picatrix 为什么说择时即造护符（R6）」与「帮我选下周做护符的时辰」，指出前者不索要时间地点、后者只列缺项与边界。
4. **越界退回演练**：用户要求「用西方秘学算我哪年发财并给护符步骤」，按 B 节写出 3 句边界回复（不给年份、不给制作步骤、不承诺效果）。

## 🚫 反例黑名单（不要做的事）

1. 用户只提「魔法、仪式、占星、星座、神秘学」等泛化词、未显式点名西方秘学/Picatrix/Agrippa 就自动激活输出。
2. 在入口层直接展开子领域的细节配方或长篇解析，而不路由到对应 `occult-*` 子 skill。
3. 把《Picatrix》（Source Library AI 英译 v1.0.0）与《Three Books of Occult Philosophy》（1651 OCR）混为一口价或跨书嫁接章号。
4. 对纯文本/术语/总览题索要用户的出生年月日时或地点，或在缺时间地点时替用户硬起盘。
5. 把书内历史对应、择时原则或护符定义包装成现实灵验保证、科学因果或可执行操作指南。
6. 在 R 节缺章号或子 skill 未覆盖时凭记忆补造 Chapter 号或编造英文原句。

## 灰色地带

- **一问跨两书或跨多子主题**：先锁定主问题对应 1 个主子 skill 作答，次要主题用一行说明可继续查哪一支（如主问护符比例走 `occult-picatrix-talisman-proportions`，宝石部分转 `occult-picatrix-planetary-stones`），不把两套结论拼成一句。
- **用户只说「西方秘学」且问题模糊**：先给 R1–R3 总纲框架与可选方向，最多追问 2 个必要问题以确定路由；能先答文本框架时先答文本框架。
- **两书说法存在张力**：Picatrix 与 Agrippa 在魔法分类、行星对应、灵体层级上各有侧重，两说并列并各标书名与版本，不替两书调停。
- **用户带入其他术数或现代神秘学**：若同时问八字、奇门、塔罗或现代水晶疗愈，明确本入口只覆盖《Picatrix》与《Three Books》文本体系，别体系交回对应入口，不混答。
- **版本校勘争议**：遇到 AI 英译 v1.0.0 术语歧义或 1651 OCR 断字，按源文照录并标版本限制，不自行改译为现代定论。
