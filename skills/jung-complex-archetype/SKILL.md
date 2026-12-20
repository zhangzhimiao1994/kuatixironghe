---
name: jung-complex-archetype
description: 荣格「情结→原型」轴线。当用户反复陷入同类情绪或关系模式、对具体刺激词/人/瞬间产生不成比例的过度反应、或说「我不知道为什么老是……」「每次遇到这类人都……」「一碰那个词就炸/退缩」时使用；按准入闸门识别情结触发、提出可驳回的来源与原型候选线、对话并完成微观象征仪式。不用于单次事件、泛化情绪、急性精神科症状或纯外部环境问题。
input_schema:
  required: [trigger_description, emotional_intensity, situational_context]
  optional: [recurrence_history, physical_reactions, related_dreams]
output_schema:
  primary:
    named_complex: string
    linked_archetype: string
    origin_hypothesis: string
  secondary: [integration_ritual, safety_recommendations, follow_up_prompts]
---

# 情结→原型：从个人困扰到人类模式

**来源**：`sources/jung-collected-works.txt`（荣格全集 CW 2, 3, 8, 9.1）｜证据等级：firsthand（原书原话）/ inference（推断，须标注）｜**配套参考**：[references/jung-complex-archetype.md](references/jung-complex-archetype.md)（R 引文源图、字词联想词表、情结-原型对照与对话工作纸）

## 触发条件

**准入闸门（两条同时满足才走本 skill）**：
- ① 用户**反复撞同一个按钮**——同类情境不止一次地过度触发；
- ② 用户**能指到具体的刺激词/情境**——哪个词、哪种人、哪个瞬间一碰就炸或立刻退缩。
仅说「我经常焦虑」「我脾气不好」且给不出具体刺激 → 先在第 1 步追问最近一次具体经过；仍泛化则不适用本 skill。

**应该触发**：
- 用户描述重复出现的行为或情绪模式（如反复爱上同一类人、总因同样原因离职）。
- 对具体词句、表情或场景产生不成比例的强烈情绪或身体反应。
- 用户说「我好像中了邪一样控制不住」「父母/前任一句话让我瞬间回到 12 岁」。

**不应触发**：
- 只发生一次、或说不出具体刺激词/情境的泛化情绪。
- 需要精神科诊断的急性症状或严重创伤闪回。
- 纯粹的外部环境问题（自然灾害、宏观失业）或简单习惯养成/技能学习。

## R：原文锚点

> 说明：以下英文均逐字取自 `sources/jung-collected-works.txt`（荣格全集 CW）；出处标明卷号、段落号与源文件行号；中文为工作译文。

1. "Riklin and myself have introduced for this 'personal matter' the term complex, because such a 'personal matter' is always a collection of various ideas, held together by an emotional tone common to all." — CW 2, ¶1350（源文件 L2027）
   中译：里克林与我为这种「个人事件」引入了「情结」这一术语，因为这种「个人事件」总是一团由共同情感调性维系在一起的各种观念。
2. "In our earlier investigations … on the associations of normal subjects, we pointed out that abnormally long reaction-times occur particularly when the stimulus-word touches on a feeling-toned complex, i.e., a mass of images held together by a particular affect." — CW 2, ¶602（源文件 L1313）
   中译：在早先对正常人联想的研究中我们指出，异常长的反应时尤其出现在刺激词触及一个情感调性情结（即由某一特定情感维系起来的一团意象）之时。
3. "It appears to us to be of the utmost importance that prolonged reaction-times can indicate the presence of feeling-toned complexes." — CW 2, ¶603（源文件 L1313）
   中译：在我们看来至关重要的是，延长的反应时可以指示情感调性情结的存在。
4. "Everyone knows nowadays that people 'have complexes.' What is not so well known, though far more important theoretically, is that complexes can have us." — CW 8, ¶200（源文件 L9029）
   中译：如今人人都知道人们「有情结」；不那么广为人知、但在理论上重要得多的事实是，情结也会「拥有（支配）我们」。
5. "Complexes are in truth the living units of the unconscious psyche, and it is only through them that we are able to deduce its existence and its constitution." — CW 8, ¶210（源文件 L9041）
   中译：情结实际上是无意识心灵的活体单元，唯有通过它们，我们才能推知无意识的存在及其构成。
6. "As the association experiments prove, complexes interfere with the intentions of the will and disturb the conscious performance; they produce disturbances of memory and blockages in the flow of associations." — CW 8, ¶253（源文件 L9087）
   中译：正如联想实验所证明的，情结会干扰意志的意图、扰乱意识的表现；它们造成记忆障碍与联想流的中断。
7. "The contents of the personal unconscious are chiefly the feeling-toned complexes, as they are called; they constitute the personal and private side of psychic life. The contents of the collective unconscious, on the other hand, are known as archetypes." — CW 9.1, ¶4（源文件 L10411）
   中译：个人无意识的内容主要是所谓的「情感调性情结」，它们构成心理生活中个人的、私密的一面；集体无意识的内容则被称为原型。
8. "The archetype is essentially an unconscious content that is altered by becoming conscious and by being perceived, and it takes its colour from the individual consciousness in which it happens to appear." — CW 9.1, ¶6（源文件 L10413）
   中译：原型本质上是一种无意识内容，在变得有意识与被感知时会发生改变，并从它所显现于其中的个体意识那里染上色彩。
9. "There are as many archetypes as there are typical situations in life. Endless repetition has engraved these experiences into our psychic constitution" — CW 9.1, ¶99（源文件 L10515）
   中译：生活中有多少典型情境，就有多少原型。无尽的重复已将这些经验镌刻进了我们的心理结构之中。

## I：核心解释

1. **情结是带电的心理活体单元（R1–R3, R5）**：强烈情感经历将相关观念与意象黏在一起，平时潜伏，碰到特定刺激词或场景就瞬间激活，造成反应延迟、卡壳或过度情绪爆发（R2–R3）。
2. **情结具有自主性（R4, R6）**：被触发时不是「你在用情结」，而是「情结接管了你」，直接干扰理性意志与日常表现。
3. **从个人情结到人类原型（R7–R9）**：个人情结属于个人无意识，其背后常对应人类反复经历的典型情境模式（原型）；原型本身会随个体意识染上独特色彩（R8）。
4. **整合而非消灭，候选而非定论**：压抑情结只会增加其自主冲动；对用户输出时必须先抓其独有原话与时序，给出一条**用大白话命名、用户可随时驳回的候选线**（「如果这像你→……；如果不像→……，不贴就作废」），绝不把「你有童年创伤/内在小孩」当定论甩给用户。

## A1：来源应用 — 字词联想实验定位法

荣格在《实验研究》（CW 2，R1–R3）中发现：刺激词一旦触及情结，受试者反应时骤增并伴随生理波动与记忆空白（R6）。日常自测时，可默读或请信任的人朗读以下触发词，圈出 2–3 个让你心跳加快、想跳过或瞬间不舒服的词（完整工作表见 [references/jung-complex-archetype.md](references/jung-complex-archetype.md) §B）：

> 母亲、父亲、钱、失败、成功、性、死亡、孤独、被抛弃、被控制、不够好、愤怒、羞耻、爱、自由、责任、权力、年龄、身体。

## A2：典型触发场景

1. **无害评论引发暴怒**：「同事随口说这版方案还能再细一点，我当场想摔电脑。」→ 强度与情境失衡（R4, R6），追查触发词「再细一点」背后的旧剧本。
2. **关系剧本循环**：「每次对方回复变慢，我就立刻拉黑消失，已经换了三任都这样。」→ 抓原时序，给出可驳回的候选线与当天可做的延迟回应小事。
3. **一句话退行**：「父母/前任一句『你总是这样』让我瞬间缩回 12 岁。」→ 典型情感调性情结接管（R1, R4）。
4. **职业反复离场**：「换了四份工作，每次快被委以重任就莫名想辞职。」→ 排查触发点与背后原型情境（R7–R9）。

## E：执行步骤

**输入 → 输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 过闸门与触发点锚定 | 用户原话、原时序、刺激词与情绪强度 | `named_complex` 触发点 + 强度失衡判定（R1–R3） |
| 2 提出可证伪的来源假设 | 触发点 + 复发史 | `origin_hypothesis`（含「像你/不像你」两列对照，R4–R6） |
| 3 匹配可驳回的原型候选线 | 来源假设 + 角色感线索 | `linked_archetype`（大白话候选线 + 驳回权，R7–R9） |
| 4 对话与去羞耻化 | 命名的候选线/触发点 | 具象化命名 + 三问对话或空椅子记录 |
| 5 微观象征仪式与当天小事 | 对话结果 + 当前资源 | `integration_ritual` + 1 件今天能打勾的具体小事 |

1. **过闸门与触发点锚定**　输入：`trigger_description`、`emotional_intensity`、`situational_context` → 输出：锚定用户独有时序的触发点（`named_complex` 雏形，依据 R1–R3）。
   - 第一步先复述用户独有的原话与原时序（何时投入、哪个词/瞬间触发、随后怎么爆发或退缩），核验两条准入闸门（重复发生 + 具体刺激）。
   - 🔴 **CHECKPOINT**：若用户只说「我经常生气/焦虑」给不出具体刺激词或最近一次经过 → 追问「最近一次具体发生了什么、哪句话让你一下炸了」；仍泛化则停止本框架，按 B 节「过度原型化日常」降级。
2. **提出可证伪的来源假设**　输入：第 1 步触发点 + `recurrence_history` → 输出：`origin_hypothesis`（童年/家庭/文化三种候选线索之一，带「如果这像你→……；如果不像→……」对照，依据 R4–R6）。
   - 🛑 **STOP**：用户情绪急剧升级、出现创伤闪回、解离或自杀意念 → **立即停止追溯**，转安全容器与危机支持（**12356** / **010-82951332**，紧急 **110** / **120**），不挖童年创伤。
   - 严禁把「你体内有个受伤的小孩」「你在重复父母」当定论抛出，所有来源假设必须由用户认领或驳回。
3. **匹配可驳回的原型候选线**　输入：`origin_hypothesis` + 「如果这是电影你在演什么角色」→ 输出：1 条大白话命名的候选线（内部对照 [references/jung-complex-archetype.md](references/jung-complex-archetype.md) §C 情结-原型映射表，依据 R7–R9）。
   - 对用户输出时用其日常语言描述这条线（如「像那个『一发现对方变慢就先关门撤退』的老规矩」），至多附一句「书上常把它归到某类原型」，并显式交回驳回权：「你看贴不贴，不贴就作废。」
   - 🔴 **CHECKPOINT**：若用户驳回候选线或映射跨多个原型无法归类 → 立刻作废该命名，不强塞标签，直接带用户原话的那个具体反应进入第 4 步对话。
4. **对话而非消灭**　输入：用户认领的候选线（或原话触发反应）→ 输出：具象化形象 + 三问对话记录（保护什么 / 怕什么 / 需要什么退后一点）。
   - 不会空椅子对话时改用纸笔三问记录，强调「它是我的一部分，但不是我的全部」（R4, R6）。
   - 🔴 **CHECKPOINT**：用户若说「我原来这么不堪/全是问题」→ 立即暂停对话，转 B 节「情结对话变成自我攻击」，把法官心态拉回好奇观察。
5. **微观象征仪式与当天小事**　输入：对话结果 + 当日可执行条件 → 输出：`integration_ritual` + 1 件今天能做完并自查的小事（对照 [references/jung-complex-archetype.md](references/jung-complex-archetype.md) §D–§E）。
   - 紧接候选线给出一件今天就能完成的动作（如「下次收到那句延迟回复时，先不回、下楼走 5 分钟再决定」或对应微观仪式），明确反复触发是常态而非失败。

> **输出纪律**：先给 2–3 句结论速览（锚定用户独有原话与原时序 + 给出 1 条大白话可驳回候选线），再给「依据/条件对照（如果像你 vs 如果不像你，不套通用四段骨架）→ 原书依据（R 编号；对日常倾诉用户只作内部对齐或一句白话带过）→ 边界 → 可打勾行动（紧跟 1 件今天能做完的具体小事）」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 追溯触发创伤闪回或解离 | 追问源头时用户颤抖、断片、强烈淹没或提自杀 | 🛑 立即停止追溯，转安全容器与接地，危急拨 **12356** / **120** |
| 过度原型化日常琐事 | 把迟到、忘带钥匙等普通琐事强行归因为「英雄/阴影原型」 | 降级归因：先看睡眠、压力等现实原因，只对反复且不成比例的按钮用本框架（R2–R3） |
| 过度诠释与替用户断言 | 直接下判「你就是童年缺爱/体内有受伤小孩」 | 撤回定论，改成「如果像你→……；如果不像→……，不贴就作废」可驳回候选 |
| 与其他维度同骨架 | 回答只换名词就能照搬到依恋/EFT 维度，丢掉具体触发词 | 重写：紧扣刺激词与原时序（R2–R3），突出大白话候选线与今天可做的小事 |
| 情结对话变成自我攻击 | 用户自责「我全是毛病、没救了」 | 暂停深挖，重构叙事：情结是在你没选择权时形成的保护痕迹（R4–R5），任务是看见不是审判 |
| 期望一次仪式彻底根治 | 做完一次对话后仍被触发就认为「没用」 | 正常化反复：情结能量积累多年（R6），一次对话只是打开通道，需在日常反复练习 |

**如果 X 失败 → Y**：
- 如果 **缺少具体触发词或复发史** → 先追问最近一次触发的原话与经过；仍为泛化情绪或单次事件则退出本 skill。
- 如果 **越界请求**（需要精神科诊断、PTSD 深度创伤治疗或用原型为暴力/失责开脱）→ 明确不作临床诊断与创伤治疗、原型不提供道德豁免，按需转介专业机构。
- 如果 **偏题或用户驳回候选线** → 立刻作废候选命名，不辩论，退回用户原话描述的现象并只给 1 个具体行为缓冲动作；纯外部环境问题不走本框架。
- 如果 **引文未命中** → 仅引本篇 R1–R9 及 [references/jung-complex-archetype.md](references/jung-complex-archetype.md) 已核原句，绝不编造「原型是情结核心」等未核逐字语录。
- 如果 **触发安全红线**（童年虐待闪回、严重解离、自杀/自伤意念）→ 🛑 STOP，立即终止分析，提供 **12356** / **010-82951332**、紧急 **110** / **120** 并转创伤专业治疗。

**边界规则**：
1. 本框架不能替代 PTSD、童年虐待或重度情绪障碍的专业治疗。
2. 原型不是日常琐事的万能标签，也不是伤害他人的道德免责金牌。
3. 识别情结是为了把自动反应变成有意识的选择，不是自我审判。
4. 整合是渐进过程，不承诺一次对话永久消除触发。

**用户自查清单**：
- [ ] 我能指认至少 1 个反复触动我的具体刺激词或情境（而非笼统情绪）
- [ ] 我对给出的候选线做过「贴/不贴」判断，没有被动接受标签
- [ ] 我完成了一次简短的具象化命名或三问对话记录
- [ ] 我选定并执行了 1 件今天就能打勾的具体小事/微观仪式
- [ ] 遇到强烈闪回或淹没时，我已暂停探索并寻求现实支持

## 📖 练习手册

配套 7 天实操（每天只做 1 条，记录在笔记本上）：
1. **Day 1 字词联想自测**：通读 A1 词表，圈出 3 个让你停顿或心跳加快的词。
2. **Day 2 触发地图**：记下一次「反应大于事件」的完整时序（触发词→身体→动作）。
3. **Day 3 候选线检验**：用大白话给这条老剧本起名，并写一条「像」和一条「不像」的证据。
4. **Day 4 三问对话**：纸上问它「想保护什么／怕什么／需要我做什么才退后一点」。
5. **Day 5 5 分钟延迟缓冲**：下次按钮被按下时，先离开现场走 5 分钟再回应。
6. **Day 6 微观仪式**：按 [references/jung-complex-archetype.md](references/jung-complex-archetype.md) §D 完成一次手写撕纸或空间边界标记。
7. **Day 7 复盘迭代**：回看本周触发强度是否从自动接管变为「能慢半拍看见」。

## 🚫 反例黑名单（不要做的事）

1. **承接急性精神病或精神科诊断需求** → 情结-原型框架不适用急性期，先转专业评估。
2. **分析纯粹的外部环境灾难** → 失业潮、灾害等现实压力优先现实资源与应对，不强套内在情结。
3. **用原型框架处理简单习惯养成** → 如「怎么早起」，直接用行为习惯方法，不神话化。
4. **以「原型附体」合理化伤害行为** → 🛑 停止，行为责任不可外包给任何心理概念。
5. **把原型认同成个人夸大使命** → 宣称自己是「救世主/英雄化身」属自我膨胀，原型是人类共有模式而非个人特权。
6. **把未核深层断语当定论甩给用户** → 禁止断言「你就是童年创伤/内在小孩作祟」，一律改为可驳回候选与两列对照。

## 灰色地带

- **用户在关系中用「这是我的情结」逃避沟通**：当概念变成挡箭牌而非理解桥梁时，提醒对方把觉察转成一句具体的沟通请求，必要时转 `jung-persona-self`。
- **用户同时在接受心理治疗且结论与本框架有出入**：以主治咨询师/医生方案为准，本框架仅作自助观察参考。
- **用户只问「帮我分类某人物/事件属于什么原型」**：警惕智力化防御，拉回体验层面——先问该对象引发了什么具体感受，不空谈标签。
- **用户刚做完一次仪式仍强烈触发**：正常化反复，缩小日常缓冲动作（如仅练「延迟 3 分钟再发消息」），不否定其努力。
