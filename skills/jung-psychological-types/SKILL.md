---
name: jung-psychological-types
description: 荣格心理类型（两态度×四功能）。当用户说「我跟伴侣/同事总在同一个点上说不通」「测出来 INFP/INTJ 我到底是不是内向」「应酬完像被抽干」「一到临场拍板就僵住或情绪一上来就爆最伤人的话」时使用；按三类信号采集、态度方向推断、主导功能定位、辅助与劣势功能推导及经由辅助功能松土的发展路径五步工作。不出题打分、不背书商业测评字母、不替第三方贴标签，不替代精神科诊断。
input_schema:
  required: [recurring_conflict, energy_drain_pattern, freeze_or_blowup_moment]
  optional: [test_result_claim, childhood_pressure, relationship_pattern, dream_symbols_of_two_animals]
output_schema:
  primary:
    attitude_hypothesis: string
    dominant_function: string
    auxiliary_function: string
    inferior_function: string
  secondary: [development_path_via_auxiliary, self_check_examples, boundary_flags]
---

# 心理类型：两态度 × 四功能 —— 你在哪里卡住，又在哪里失控

**来源**：`sources/jung-collected-works.txt`（荣格全集 CW 6, 8）｜证据等级：firsthand（原书原话）/ inference（推断，须标注）｜**配套参考**：[references/jung-psychological-types.md](references/jung-psychological-types.md)（R 引文源图、两态度×四功能罗盘速查、辅助功能松土工作纸）

## 触发条件

**应该触发**：
- 「我跟伴侣/同事总在同一个点上互相说不通，谁也没法说服谁。」
- 「测出来 INFP/INTJ，我到底是不是内向？见完人像被抽干。」
- 「平时想得挺清楚，一到临场拍板就僵住，事后又懊恼。」
- 「平时挺温和，一吵架或被否定就爆出一句最伤人的话，说完自己都吓一跳。」

**不应触发**：
- 抑郁发作、双相、ADHD 或人格障碍评估 → 转精神科，类型不能代替诊断。
- 纯职业跳槽或具体生涯决策。
- 要求做一次「四选一测试」或索要字母型号判词。
- 要求替老板/伴侣等第三方贴类型标签。
- 急性危机（自伤/伤人意念、家暴、精神病性症状）→ 先走安全兜底。

## R：原文锚点

> 说明：以下英文均逐字取自 `sources/jung-collected-works.txt`（荣格全集 CW 6, 8）；出处标明卷号、段落号与源书页码；中文为工作译文。

1. "The former I would call attitude-types, distinguished by the direction of their interest, or of the movement of libido; the latter I would call function-types." — CW 6, ¶556（p3424）
   中译：前者我称为态度类型，按兴趣或力比多运动的方向区分；后者称为功能类型。
2. "The introvert's attitude is an abstracting one; at bottom, he is always intent on withdrawing libido from the object, as though he had to prevent the object from gaining power over him. The extravert, on the contrary, has a positive relation to the object." — CW 6, ¶557（p3424）
   中译：内倾者的态度是抽离的，骨子里总想把力比多从客体撤回，仿佛要防止客体支配自己；外倾者相反，与客体保持积极朝向。
3. "Now, when orientation by the object predominates in such a way that decisions and actions are determined not by subjective views but by objective conditions, we speak of an extraverted attitude. When this is habitual, we speak of an extraverted type." — CW 6, ¶563（p3428）
   中译：当以客体为定向占主导，以致决定与行动由客观条件而非主观视角决定时，称为外倾态度；若成习惯，则称外倾型。
4. "the introvert is distinguished from the extravert by the fact that he does not, like the latter, orient himself by the object and by objective data, but by subjective factors." — CW 6, ¶620（p3476）
   中译：内倾者区别于外倾者之处在于，他不以客体和客观数据为定向，而以主观因素为定向。
5. "Sensation establishes what is actually present, thinking enables us to recognize its meaning, feeling tells us its value, and intuition points to possibilities as to whence it came and whither it is going in a given situation." — CW 6, ¶958（p3667）
   中译：感觉确认眼前有什么，思维辨认其含义，情感衡量其价值，直觉指向它从何而来、往何处去的可能性。
6. "Experience shows that the secondary function is always one whose nature is different from, though not antagonistic to, the primary function. Thus, thinking as the primary function can readily pair with intuition as the auxiliary, or indeed equally well with sensation, but, as already observed, never with feeling." — CW 6, ¶668（p3515）
   中译：经验表明，次要（辅助）功能的性质总是与主导功能不同但不相对立；因此思维为主导时可配直觉或感觉为辅助，但绝不配情感。
7. "In these cases the most differentiated function is always employed in an extraverted way, whereas the inferior functions are introverted; in other words, the superior function is the most conscious one and completely under conscious control, whereas the less differentiated functions are in part unconscious and far less under the control of consciousness." — CW 6, ¶575（p3436）
   中译：最分化的优势功能最具意识且完全受意志掌控，而分化较低的劣势功能部分处于无意识中，远不受意识控制。
8. "These functions may properly be called inferior in a psychological but not psychopathological sense, since they are in no way morbid but merely backward as compared with the favoured function." — CW 6, ¶763（p3565）
   中译：这些功能在心理学意义而非病理学意义上称为劣势功能；它们绝非病态，只是相对优势功能滞后。
9. "the approach to the unconscious and to the most repressed function is disclosed, as it were, of its own accord, and with adequate protection of the conscious standpoint, when the way of development proceeds via the auxiliary function" — CW 6, ¶670（p3516）
   中译：当发展路径经由辅助功能推进时，通向无意识与最受压抑功能的道路便自然敞开，同时能充分保护意识立场。
10. "The inferior function always puts us at a disadvantage because we cannot direct it, but are rather its victims." — CW 6, ¶956（p3667）
    中译：劣势功能总让我们处于不利位置，因为我们无法驾驭它，反而成了它的承受者。
11. "As a rule, whenever such a falsification of type takes place as a result of parental influence, the individual becomes neurotic later, and can be cured only by developing the attitude consonant with his nature." — CW 6, ¶560（p3427）
    中译：通常，凡因父母影响而发生类型伪造时，个体日后易陷入神经症，唯有发展与自身本性相合的态度方能好转。
12. "The four functions are somewhat like the four points of the compass; they are just as arbitrary and just as indispensable." — CW 6, ¶958（p3667）
    中译：四功能犹如罗盘的四个方位，既同样带有约定性，又同样不可或缺。

## I：核心解释

1. **态度是能量流向，不是话多话少（R1–R4）**：外倾以客观条件定向，内倾以主观因素定向；二者无高下之分，但被外部强行扭转本性（「类型伪造」，R11）会带来慢性消耗。
2. **四功能是罗盘，两两分工（R5, R12）**：思维/情感是一对互斥的**判断**功能，感觉/直觉是一对互斥的**知觉**功能；辅助功能必须与主导功能「不同类但不对立」（R6）。
3. **劣势功能不是病态，而是失控入口（R7–R8, R10）**：能量高度集中在主导功能时，对立面的劣势功能处于滞后和半无意识状态，平时笨拙，情绪失控时却突然冒头说出最不得体的话。
4. **发展路线必须绕道辅助功能（R9）**：直接硬攻最弱的劣势功能不仅易挫败，还会动摇意识平衡；正确路线是先借辅助功能拓宽视野，温和松土。

## A1：来源应用 — 从「字母焦虑」回到生活罗盘

荣格将类型比作「航行罗盘」（R12）而非给人盖戳的分类柜。面对拿着 MBTI 字母求助的用户，不背书商业测评，而是用「事来先看外部还是看自己（R3–R4）」「结束后靠什么回血」「哪项功能最顺手、哪项一激动就失控（R7, R10）」三组真实生活证据校准，再按 R9 给出经由辅助功能的低阻力练习。

## A2：典型触发场景

1. **伴侣/同事长期鸡同鸭讲**：「我讲逻辑事实，他只问我到底在不在乎他。」→ 思维与情感判断轴错位（R5–R6）。
2. **商业测试字母困惑**：「测出来是 E，可每次应酬完像被抽干，要缓三天。」→ 区分社交技能与能量回血方向，排查类型伪造（R2, R11）。
3. **平时稳重、激动爆伤人语** → 识别半无意识劣势功能突发接管（R7, R10）。
4. **想把最弱短板硬练成强项导致挫败** → 纠偏为经由辅助功能松土（R9）。

## E：执行步骤

**输入 → 输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 采集三类原话信号 | 冲突抱怨、耗能场景、僵住/失控瞬间 | 三栏原话清单（冲突/耗能/失控） |
| 2 推断能量态度方向 | 耗能与回血场景 + 决定权倾向 | `attitude_hypothesis` + 2 条本人例证（R1–R4, R11） |
| 3 定位主导功能 | 最顺手、最受意志控制的默认动作 | `dominant_function` 候选 + 生活证据（R5, R7） |
| 4 推导辅助与劣势功能 | 主导功能 + 失控/笨拙原话 | `auxiliary_function` + `inferior_function`（R6, R8, R10） |
| 5 输出经辅助功能的松土路径 | 四项假设 + 近期高频场景 | `development_path_via_auxiliary` + 2 个明日可自检小动作（R9, R12） |

1. **采集三类原话信号（不先问字母）**　输入：`recurring_conflict`、`energy_drain_pattern`、`freeze_or_blowup_moment` → 输出：原话三栏表（对照 [references/jung-psychological-types.md](references/jung-psychological-types.md) §B）。
   - 🛑 **STOP**：如出现自伤/自杀意念、严重抑郁/双相/精神病性症状或家暴危机 → **立即停止类型分析**，先走安全与医疗出口（**12356** / **010-82951332**，紧急 **110** / **120**）。
   - 🔴 **CHECKPOINT**：用户若开口索要型号字母（「你就直接说我是哪种型」）→ 明确不下型号判词，把注意力拉回三类具体生活原话。
2. **推断能量态度方向**　输入：第 1 步耗能与回血栏 → 输出：`attitude_hypothesis`（内倾/外倾倾向及 2 条本人例证，依据 R1–R4, R11）。
   - 用两问校准：①事来先问「外部要求」还是先问「我自己的内在感受/判断」？②高强度社交后靠继续行动回血，还是靠独处撤回回血？
   - 🔴 **CHECKPOINT**：若用户拿商业测评字母反驳（「我测出来是 E 怎么会累」）→ 区分「练出来的社交技能」与「真实能量回血方向」，排查是否因环境压力出现类型伪造（R11）。
3. **定位主导功能**　输入：用户「几乎不费力、最信得过」的默认判断/感知习惯 → 输出：`dominant_function` 候选（思维/情感/感觉/直觉之一，依据 R5, R7）。
   - 🔴 **CHECKPOINT**：若用户说「我四个都很强/都不行」→ 记为尚未清晰分化，不硬指派，退回第 1 步找「最投入时靠什么运作」与「最容易失控的点」双向夹出。
4. **推导辅助与劣势功能**　输入：`dominant_function` + 第 1 步失控瞬间原话 → 输出：`auxiliary_function`（与主导不同类但不对立，依据 R6）+ `inferior_function`（主导对立面，依据 R7–R8, R10）。
   - 若用户因劣势功能笨拙而强烈自责 → 立即引用 R8 稳住：劣势只是心理能量分配造成的滞后，不是病态缺陷。
5. **输出经由辅助功能的松土路径与自检收口**　输入：前 4 步假设 → 输出：`development_path_via_auxiliary`（用大白话表达，依据 R9, R12）+ 2 个明天就能打勾的自检动作（对照 [references/jung-psychological-types.md](references/jung-psychological-types.md) §C–§E）。
   - 明确走「辅助功能绕道松土」路线：例如思维主导者不硬逼自己立刻「大谈深层情感」，而先借感觉（摸具体事实与身体感受）或直觉（看多种可能）松动僵局；回答层把术语翻成大白话，单条保持精炼。

> **输出纪律**：先给 2–3 句结论速览（点明能量回血方向 + 最顺手与最易失控的功能落差），再给「依据/条件对照（三类生活原话对照与辅助功能绕道逻辑）→ 原书依据（R 编号）→ 边界 → 可打勾行动（1–2 个明天在具体场合可自检的微动作）」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 逼着下「你就是 X 型」判词 | 用户反复追问「所以我到底是 INTJ 还是 INFP」 | 拒绝盖戳，改用功能排序语言：罗盘看的是当下能量偏好（R12），不背书商业测评字母 |
| 正面硬攻劣势功能 | 要求思维主导者立刻强练情感共情，导致挫败或僵硬 | 立刻改走 R9 路线：经由辅助功能（感觉/直觉）温和松土，保护意识立场 |
| 把劣势功能当耻辱自责 | 用户痛骂自己「这么笨、有缺陷」 | 引用 R8 澄清：劣势是心理学滞后而非病理缺陷，能量只是被主导功能占用了 |
| 用类型当行为免责声明 | 说「我就是这型，所以改不了/伤人没办法」 | 拉回行为责任：类型解释默认倾向，不为伤人言行或逃避成长免责 |
| 替伴侣或老板贴类型标签 | 要求分析第三方「我老板肯定是某种控制型」 | 🛑 拒绝替第三方判定：看不见他人内在能量结构，罗盘只用于反观自己 |

**如果 X 失败 → Y**：
- 如果 **缺少具体生活场景**（只报四个字母或说「四个都差不多」）→ 追问最近 3 天内「哪件事做完最回血」「哪次说完立刻后悔」各 1 例；仍无具体素材则暂不定功能排序。
- 如果 **越界请求**（抑郁/双相/ADHD 临床评估、出四选一性格测试题、替他人贴标签）→ 明确不做临床诊断、不出测评题、不分析第三方；临床问题转精神科。
- 如果 **偏题**（纯求职选 Offer、具体行业规划）→ 不走心理类型框架，转常规职业决策分析。
- 如果 **引文未命中** → 仅引本篇 R1–R12 与 [references/jung-psychological-types.md](references/jung-psychological-types.md) 已核原句，不混入 MBTI 商业教材的二创术语。
- 如果 **触发安全红线**（自伤/自杀意念、家暴或急性精神症状）→ 🛑 STOP，立即停止类型分析，提供 **12356** / **010-82951332**、紧急 **110** / **120** 与专业转介。

**边界规则**：
1. 心理类型是自我定向的罗盘（R12），不是临床诊断书，也不能替代精神科评估。
2. 荣格四功能不等于 MBTI/DISC 等商业测评，不出题、不打分、不下终身型号判词。
3. 只用于理解本人，不替伴侣、父母或同事贴标签。

**用户自查清单**：
- [ ] 我已用真实回血方式（而非测试字母）核对了自己的能量流向
- [ ] 我能用生活例子说出自己最顺手的默认功能与一激动就失控的功能
- [ ] 我知道辅助功能与主导功能不同类但不对立（R6）
- [ ] 我选定了经由辅助功能松土的小动作（R9），没有硬攻最弱项
- [ ] 我没有用类型当免责借口，也没有替他人贴标签

## 📖 练习手册

配套 7 天实操（每天 1 条，留文字记录）：
1. **Day 1 能量账本**：记下今天让你回血和抽干的各 1 个场合。
2. **Day 2 默认功能点名**：记下 2 次「几乎没费力就做对」的判断属于哪一类。
3. **Day 3 失控瞬间记录**：写下最近 1 次「晚半拍才反应过来」或「脱口伤人」的原话。
4. **Day 4 辅助功能微实验**：借与主导不同类的辅助功能做 1 件低风险小事（如思维主导者先观察具体环境细节 3 分钟再下结论）。
5. **Day 5 大白话转译**：把自己的功能排序写成 1 句不含术语的生活自白。
6. **Day 6 冲突停 3 秒**：在易吵架的固定话题上先停 3 秒，辨认双方是否一个讲道理、一个讲价值。
7. **Day 7 复盘核对**：检查本周是否避开了硬攻劣势功能与拿类型甩锅。

## 🚫 反例黑名单（不要做的事）

1. **给用户下终身型号或四字母判词** → 拒绝盖戳，只给可自检的功能偏好假设。
2. **把 MBTI/DISC 等商业测评等同于荣格学说** → 明确区分，不替商业测试背书。
3. **替伴侣、父母或老板做类型鉴定** → 🛑 拒绝，只做本人内在校准。
4. **把「我是这型」当成逃避责任或伤害他人的免责声明** → 倾向不等于免责。
5. **正面强攻劣势功能或把劣势当病态羞辱自己** → 违背 R8–R9，须经辅助功能绕道松土。
6. **在抑郁、双相或急性危机期强做类型分析** → 🛑 停，先走专业评估与危机热线。

## 灰色地带

- **拿着测试字母来求证「我测出来是 E/I 到底准不准」**：不评判测试真假，直接用「高强度社交后怎么回血」和「是否因成长环境被迫假装外向/内向（R11）」来实测校准。
- **用户坚持说自己四个功能都很平均**：不强行指派，记为暂未分化，先从「最容易疲惫的场合」和「一急眼就冒出来的反应」两端收集一周观察记录再回看。
- **用户执意要「把最弱的短板练成最强项」**：按 R9 说明直接强攻易反噬，把目标改成「在低风险日常里通过辅助功能慢慢给它留一点呼吸空间」，而非逼它挑大梁。
- **伴侣吵架时用户想用类型框架「说服对方理解自己」**：提醒对方类型用于看见盲区而非赢下争论，先用它调整自己这一端的表达方式。
