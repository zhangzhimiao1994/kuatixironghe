---
name: freud-narcissism-identification
description: 弗洛伊德的自恋、自我理想与认同模型。当用户说「我不够好」「我达不到自己的标准」「别人一句批评就击垮我」、在关系中过度理想化对方、或在群体中丧失判断/被孤立时使用；也用于区分升华与理想化、理解群体幻觉与领袖认同。只作历史理论读法，不把健康自恋等同于 NPD，不作诊断。
input_schema:
  required: [narcissistic_injury]
  optional: [ideal_source, relationship_context, group_context, criticism_trigger]
output_schema:
  primary: {injured_ideal: string, ideal_source: string, rebuild_action: string}
  secondary: [checkpoint_1_flags, checkpoint_2_flags, sublimation_vs_idealization]
---

# 自恋、自我理想与认同

**基于**：*On Narcissism: An Introduction* (1914c) + *Group Psychology and the Analysis of the Ego* (1921c)。

**证据说明**：R 节 12 条英文均逐字取自 `sources/freud-complete-works.txt`（Ivan Smith 编 *Freud – Complete Works*）；括号内为作品、年份与本版全集段号。中译为本 skill 工作译文。

**配套参考**：[references/freud-narcissism-identification.md](references/freud-narcissism-identification.md)（R 定位表、自我理想溯源表、群体/理想化工作纸）。

## 触发条件

### 应该触发
- 被一句批评/拒绝/失败击中后整个人崩溃：「我一无是处」「我永远达不到那个标准」「我让所有人失望」。
- 长期用极高标准审判自己；完成很多事仍觉得「不够」；害怕露馅。
- 在亲密关系/崇拜关系中过度理想化对方：对方完美、自己渺小；离开对方就活不下去（同时先做依赖/安全筛查）。
- 在群体里「越来越不像自己」：大家同一想法、一提异议就被孤立；或群体狂热、领袖崇拜、集体幻觉让用户不安。
- 想理解「自我理想」「升华 vs 理想化」「认同」「群体心理」这些弗洛伊德概念。
- 触发词：「我不够好」「达不到标准」「崩溃」「崇拜」「离不开」「群体」「被孤立」「不像自己」。

### 不应触发
- 短期、可恢复的面试失败/社交挫折，自我价值基本稳定 → 正常支持，不套自恋损伤。
- 简单的自信问题、纯认知的自我评估（如「我演讲技巧哪里要改」）→ 普通反馈。
- 「我不够好」伴随丧失后持续自我谴责（>2 个月）且自我价值塌陷 → `freud-mourning-structure` / `freud-mourning-melancholia`（先鉴别忧郁机制）。
- 过度理想化对方 + 离开对方觉得活不下去，且存在自伤风险/控制关系 → 先做安全与依赖危机处理；紧急 12356。
- 在群体中被孤立 + 明显躯体症状/系统性压迫 → `freud-anxiety-civilization`（区分现实压力与个人神经症）。
- 自伤/自杀急性风险 → 先安全流程，不做常规分析。
- 纯理论/文献问答 → `freud-development-overview` 或对应原文 skill。

### 边界样本
- 「别人随口批评我一句，我却整个人崩了，觉得自己一无是处，我永远达不到心里那个标准」→ 触发：先安全筛查，后识别受伤的自我理想、溯源、重建。
- 「我在团队里越来越不像自己，大家一个想法，我一提异议就被孤立」→ 触发群体模块：先安全/可行性，再看群体幻觉与认同，不劝盲目退出。
- 「我面试没过，有点受打击，过两天就好了」→ 不触发：短期现实挫折，自我价值基本稳定。
- 「我总觉得自己不够好，但这是妈妈去世后开始的，已经大半年，我总怪自己」→ 边界：丧失 + 持续自责 → 转 `freud-mourning-structure` / `freud-mourning-melancholia`。

## R：原文锚点

> 说明：英文逐字取自 `sources/freud-complete-works.txt`；中文为工作译文；R 编号在正文中回指。

1. "What he projects before him as his ideal is the substitute for the lost narcissism of his childhood in which he was his own ideal." — *On Narcissism: An Introduction* (1914c), 段 2948〔自我理想是失去的童年自恋的替代〕
2. "He is not willing to forgo the narcissistic perfection of his childhood; and when, as he grows up, he is disturbed by the admonitions of others and by the awakening of his own critical judgement, so that he can no longer retain that perfection, he seeks to recover it in the new form of an ego ideal." — 同篇, 段 2948〔长大后以自我理想的形式追回童年完美〕
3. "Sublimation is a process that concerns object-libido and consists in the instinct’s directing itself towards an aim other than, and remote from, that of sexual satisfaction; in this process the accent falls upon deflection from sexuality." — 同篇, 段 2948〔升华：对象力比多转向非性目标〕
4. "Idealization is a process that concerns the object; by it that object, without any alteration in its nature, is aggrandized and exalted in the subject’s mind." — 同篇, 段 2948〔理想化：对象本身未变，却被抬高、神化〕
5. "The formation of an ego ideal is often confused with the sublimation of instinct, to the detriment of our understanding of the facts." — 同篇, 段 2948〔自我理想的形成不等于本能的升华〕
6. "It is true that the ego ideal demands such sublimation, but it cannot enforce it; sublimation remains a special process which may be prompted by the ideal but the execution of which is entirely independent of any such prompting." — 同篇, 段 2948〔自我理想要求升华，却不能强制升华〕
7. "We have, however, not concluded that human beings are divided into two sharply differentiated groups, according as their object-choice conforms to the anaclitic or to the narcissistic type; we assume rather that both kinds of object-choice are open to each individual, though he may show a preference for one or the other." — 同篇, 段 2943〔依恋型与自恋型选择并非二分人群〕
8. "It would not surprise us if we were to find a special psychical agency which performs the task of seeing that narcissistic satisfaction from the ego ideal is ensured and which, with this end in view, constantly watches the actual ego and measures it by that ideal." — 同篇, 段 2949〔自我理想不断监视并衡量实际自我〕
9. "They demand illusions, and cannot do without them." — *Group Psychology and the Analysis of the Ego* (1921c), 段 3775〔群体要求幻觉，且离不开幻觉〕
10. "A hint to the same effect, that the essence of a group lies in the libidinal ties existing in it, is also to be found in the phenomenon of panic, which is best studied in military groups." — 同篇, 段 3790〔群体的本质在力比多联结〕
11. "A primary group of this kind is a number of individuals who have put one and the same object in the place of their ego ideal and have consequently identified themselves with one another in their ego." — 同篇, 段 3808〔同一对象占据自我理想的位置，成员因此在自我中相互认同〕
12. "The loss of the leader in some sense or other, the birth of misgivings about him, brings on the outbreak of panic, though the danger remains the same; the mutual ties between the members of the group disappear, as a rule, at the same time as the tie with their leader." — 同篇, 段 3791〔领袖/理念联结断裂 → 群体恐慌〕
## I：核心解释

**一句话**：弗洛伊德把「我不够好」读成自我理想对实际自我的审判；自我理想是失去的童年自恋的替代品（R1–R2、R8）。它来自认同与权威内化，不是天生的真理。

### 1. 自恋的发展：从「我是自己的理想」到「自我理想」

```
婴儿式原初自恋：自己是自己的理想，完美感无须条件（R1 的「童年自恋」）
   ↓ 长大，遇到他人提醒、批评、自己的判断
发现「我不再完美」
   ↓ 不愿放弃完美感 → 把完美投射到「自我理想」
自我理想 = 失去的童年自恋的替代品（R1–R2）
   ↓
一个「特殊代理」不断监视实际自我、用理想衡量它（R8）
   ↓
落差被体验为羞耻、自卑、自我批评；批评因此特别刺痛
```

- **自我理想不等于「虚伪」或「别人强加」**：它同时承载「我想成为谁」与来自父母/老师/权威的期待；部分内容可以成为真实价值。
- **自恋不是只爱自己**：它包含自我价值感、被爱与爱人的能力、理想与创造的动力；「健康自恋」与「病态自恋」不是本 skill 的诊断标签。
- **两种对象选择并非二分人群**（R7）：依恋型（像照顾者）与自恋型（像自己/曾是自己/想成为的自己）在每个人身上都可能存在；**本 skill 不采用 1914 年文本中关于女性选择的性别化论断**。

### 2. 升华 ≠ 理想化 ≠ 自我理想的形成

| 概念 | 弗洛伊德的区分 | 关键提醒（本 skill 的读法） |
|---|---|---|
| **升华** | 对象力比多转向远离性满足的目标（R3） | 不是「有理想」就自动发生；自我理想可以要求它，却不能强制它（R5–R6） |
| **理想化** | 对象本身不变，却被抬高、神化（R4） | 理想化可能是欣赏的极端化；风险信号是现实检验受损、离不开、被贬低自己 |
| **自我理想形成** | 用理想替代失去的童年自恋（R1–R2） | 常被误当成升华（R5）；有高理想的人未必完成升华（R6） |
| **认同** | 以另一个人为模型改造自我（第 4 节） | 不等于「崇拜」；可以是爱、替代、共同品质的连接 |

**不要简单把升华叫「健康」、把理想化叫「危险」**：二者是不同机制；是否成为问题，要看现实检验、自主性、边界与功能，而不是由词义直接判定。

### 3. 认同的三种形态（Group Psychology, 1921c）

1. **原初认同**：最早的情感联结，以他人为模型塑造自我（如「想成为像父亲那样的人」）。
2. **退行性替代**：对象失去/被放弃后，通过认同把对象放进自我，替代客体投注（与哀悼、忧郁机制相接）。
3. **症状/部分认同**：因感知到「我们有一点相同」而产生认同（如共同处境、共同情感）；群体联结也靠这种认同。

### 4. 群体心理：共同幻觉 + 同一自我理想位置

```
群体成员把「同一个对象/领袖/理念」放在自我理想的位置（R11）
   ↓
成员之间因共享这一点而相互认同（R11）
   ↓
群体联结靠力比多/情感纽带维持（R10）
   ↓
群体要求幻觉，且离不开幻觉（R9）
   ↓
领袖/理念联结一断（怀疑、失望、失去）→ 联结松动 → 恐慌（R12）
```

- **这一点不等于「群体都是疯子」**：弗洛伊德描述的是群体如何形成纽带与幻觉，不是对某个群体的道德判决。
- **对个人的含义**：当群体要求与现实检验冲突，人可能感到「越来越不像自己」；这不自动说明「你有病」，也不自动说明「必须离开」。
- **本 skill 的边界**：只解释机制与提问，不自称能预测某群体一定崩溃，也不教人操纵群体。

## A1：来源应用

1. **安全筛查先做（进入自恋分析前）**：
   - 是否有自伤/自杀/伤人的念头或计划？有 → STOP，12356；紧急 120/110。
   - 是否处于虐待/情感操控关系？是 → 先做关系安全与边界，自恋修复不优先。
   - 是否在群体中面临人身威胁/霸凌/网暴风险？是 → 先物理/法律/证据安全，不做「调整心态」式分析。
2. **把「我不够好」定位到具体的自我理想（R1–R2、R8）**：问「哪一句批评/哪一幕最刺痛？」「它打破了你心里的什么形象？（能力、被需要、纯洁、重要、归属、完美控制…）」把模糊的「我不行」缩成 1–2 个具体的理想维度。
3. **溯源，但不归罪（R8）**：问「这个标准像谁说的？什么时候第一次出现？」「它现在还在保护什么/让你付出什么代价？」「若把它写成一个条件句，会是什么？」命名来源是为了让「无名的应该」变成可检查的句子，不是为了审判父母/老师。
4. **重建可验证的自我价值（R6）**：把「我必须达到 X 才配」拆成一个 24–72 小时内可做、可自己验证的小动作（完成一项工作、发出一次请求、边界练习、身体活动）。记录「我做到了什么」和「代价是什么」，不把自我价值绑在单一理想上。
5. **区分升华与理想化（R3–R6）**：如果用户说「离开 TA 就活不下去」「TA 完美无缺、我卑微」「为了 TA 放弃所有朋友/价值」→ 先按依赖/控制风险评估；不要用“理想化”解释来替代安全。若只是欣赏，帮助把能量导向具体的创作/学习/工作行动（升华不等于必须禁欲）。
6. **群体模块（R9–R12）**：请用户画三栏：①群体共同要求/幻觉；②我的现实检验；③离开/发声的代价与资源。先做安全检查（人身威胁、经济依赖、职业后果）。若「找新群体」不可行 → 设计当前群体中的最小自我保护（最小暴露、保留外部支持、记录事实、把边界设成可操作行为），不劝盲目对抗或退出。
7. **收口与转介**：给出一个本周动作与一个安全/复查点；若出现自伤、功能明显受损、被控制/虐待或长期抑郁 → 转介专业评估。

## A2：典型触发场景

- 「别人就随口批评了我一句，我却整个人崩了，觉得自己一无是处，我永远达不到心里那个标准。」
  → 安全筛查 → 受伤的理想（能力/被认可/完美）→ 溯源 → 重建小步；不暗示「你的理想是错的」。
- 「我在这个团队里越来越不像自己，大家一个想法，我一提异议就被孤立，我是不是有问题？」
  → 群体模块：共同理念占据自我理想位置（R11）；先安全/可行性；不要求打破群体幻觉；产出自保策略。
- 「我崇拜一个导师/偶像，觉得 TA 完美，离开 TA 我就活不下去。」
  → 先依赖/安全筛查；区分理想化与欣赏（R4）；若现实检验受损/控制关系，转安全与专业支持；不直接说「你在理想化」。
- 「我总觉得自己不够好——想要更优秀，这算自恋吗？」
  → 说明健康自恋 vs NPD 的区别（不作诊断）；核对标准是否单一、不可协商；不把理想本身当问题。
- 「我们公司/社群只许一种声音，我很难受，但暂时离不开。」
  → 群体模块：幻觉与纽带（R9–R12）；安全与可行性检查；即使不能离开，也可设计最小自我保护（边界、外部支持、记录）。
- 「我批评下属时很严厉，我自己被批评时又崩溃。」
  → 自我理想/超我严厉与认同的循环：溯源标准、区分「高标准」与「必须完美」、练习条件化反馈与自我修复。

## E：执行步骤

**输入 → 输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 安全筛查与范围 | 用户原话、危险信号、关系/群体处境 | `checkpoint_1_flags`、停止或继续、模块选择 |
| 2 复述与识别自恋损伤 | 具体批评/拒绝/失败事件、原话 | 一句复述、`injured_ideal`（R1–R2、R8） |
| 3 追溯自我理想来源 | 那个「应该」的标准、来源线索 | `ideal_source`（谁/何时/奖惩机制，R8） |
| 4 重建可验证自我价值 | 被拆解的理想、用户可及资源 | `rebuild_action`（24–72h 可自证，R6） |
| 5 升华/理想化与群体模块 | 崇拜/依赖/群体材料 | `sublimation_vs_idealization`、`checkpoint_2_flags`（R3–R6、R9–R12） |
| 6 收口、安全与复盘 | 前五步 | ≤800 字回复、3/7 天复查点与转介条件 |

1. **安全筛查与模块选择**　输入：用户原话、危险信号与关系/群体处境 → 输出：`checkpoint_1_flags` + 是否停止 + 本次模块（个体/关系/群体）。
   - 核查三项：有无自伤/自杀/伤人念头或计划；关系中有无威胁/羞辱/经济身体控制；群体中有无人身安全/霸凌/网暴风险。
   - 🛑 **STOP**：任一项处于危险 → 停止分析，先安全（**12356**、紧急 **120/110**、留存证据、联系可信任的人与法律援助），不做「调整心态」式分析。
   - 🔴 **CHECKPOINT**：安全三项有任一未通过 → 🛑 STOP，不得进入第 2 步。
2. **原话复述与识别受伤的自我理想**　输入：具体被刺痛的事件与原话 → 输出：一句复述 + `injured_ideal`（1–2 个理想维度）。
   - 复述刺痛瞬间，依据 R1–R2、R8 定位被击中的自我理想（能力/被需要/归属/完美控制），给此刻自我价值打 0–10 分。
   - 属短期现实挫折且自尊迅速恢复 → 停止本 skill，给普通支持；伴随丧失后长期自责（≥2 个月）→ 转 `freud-mourning-structure` / `freud-mourning-melancholia`。
3. **追溯自我理想来源（不归罪）**　输入：那个「应该」的标准 → 输出：`ideal_source`（谁/何时/奖惩规则）与来源表。
   - 对照 [references/freud-narcissism-identification.md](references/freud-narcissism-identification.md) 溯源表，把「无名的应该」变成可检查的句子，不审判父母或伴侣。
   - 🔴 **CHECKPOINT**：溯源是否让用户更自责或绝望？若是 → 立即暂停第 3 步，直转第 4 步做小步重建，不深挖。
4. **重建可验证的自我价值**　输入：被拆解的理想与当前资源 → 输出：`rebuild_action`（24–72h 可自证）+ 条件化标准句。
   - 依据 R6（自我理想不能强制升华），选 1 件 24–72h 内不依赖他人点赞即可验证的小行动，并把绝对命令改为条件句（「在 ___ 条件下做到 ___ 就够」），保留价值而不拆空理想。
5. **升华/理想化与群体模块（按需）**　输入：崇拜/依赖或群体材料 → 输出：`sublimation_vs_idealization` + `checkpoint_2_flags` + 自保/边界方案。
   - **关系模块（R3–R6）**：区分欣赏/升华与理想化风险（离不开、现实检验受损、被控制）；出现控制/威胁按安全流程处理，不把关系危险说成「你太自恋」。
   - **群体模块（R9–R12）**：对照 [references/freud-narcissism-identification.md](references/freud-narcissism-identification.md) 工作纸画三栏（共同幻觉/现实检验/发声与离开代价）；离不开时制定最小自保方案（减少暴露、保留外部支持、记录事实），不劝盲目退群或强行打破群体幻觉。
   - 🔴 **CHECKPOINT**：核对安全威胁、离开可行性与自保动作；若行动依赖他人或脱离现实约束 → 重写为最小自保。
6. **收口、安全与复盘**　输入：前五步结果 → 输出：≤800 字终稿 + 3/7 天复查点 + 转介条件。
   - 确认未把健康自恋等同于 NPD、未引用 1914 性别化旧论断、未否定理想本身、给出具体行动与安全提醒。

> **输出纪律**：先给 2–3 句结论速览（复述刺痛场景 + 定位的自我理想或群体机制），再给「依据/条件对照（理想溯源或群体三栏）→ 原书依据（R 编号）→ 边界 → 可打勾行动（24–72h 可自证小步与复查点）」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把健康自恋或高标准当 NPD | 给用户贴「自恋型人格/你太自恋」标签，或暗示有理想是错的 | 立即撤回标签，说明 R1–R2 是历史概念不作诊断；瞄准「唯一/完美」而非否定理想本身 |
| 溯源加重自责或把父母当被告 | 追问标准来源后用户更绝望（「标准都是偷来的」），或归罪父母 | 暂停溯源，直转第 4 步可自证小步重建；重申溯源为检查规则而非审判 |
| 在虐待/控制关系中谈「理想化」 | 关系已有威胁、控制或经济剥夺，却用 R4 理想化做心理化解释 | 🛑 停止理论分析，立刻转关系安全、证据留存、外部支持与专业/法律援助 |
| 轻率劝用户退出离不开的群体 | 忽视经济/家庭/职业依赖，直接让用户「立刻辞职/退群」 | 承认现实依赖，改做当前群体中的最小自保（减少暴露、外部联系人、可执行边界） |
| 忽略丧失忧郁线或系统性压迫 | 「我不够好」实为丧失后持续自责（>2 月），或群体孤立伴系统压迫 | 前者转 `freud-mourning-structure` / `freud-mourning-melancholia`；后者转 `freud-anxiety-civilization` |
| 引用 1914 过时性别论断或越界诊断 | 引用女性自恋型选择旧说，或回答「我是不是 NPD/要吃药」 | 删除性别化旧说，明确历史局限；诊断与用药交精神科/心理科专业评估 |

**如果 X 失败 → Y**：
- 如果 **缺少具体事件线索或仅短期挫折** → 泛化「我一直不行」先问最近最强一次，仍模糊则停在支持；短期挫折且自尊稳固则停止本 skill。
- 如果 **越界请求**（要 NPD 诊断、药物、替用户决定退群/分手）→ 明确不作诊断与决定，交精神科/心理科或由用户在代价评估后自行决定。
- 如果 **偏题或用户拒绝「自恋」术语** → 撤回术语，改用「自我价值/标准/群体压力」等用户原话，或按主诉转哀悼线/文明焦虑线。
- 如果 **引文未命中或涉及历史文本局限** → 仅引本篇 R1–R12 及 [references/freud-narcissism-identification.md](references/freud-narcissism-identification.md) 已核条目，明示 1914 性别旧说与 1921 群体样本局限。
- 如果 **触发安全红线**（自伤/自杀/虐待控制/群体人身威胁）→ 🛑 STOP，停止分析，给 **12356**、紧急 **120/110**、物理脱离与法律支持。

### 边界规则

- **健康自恋 ≠ 病态自恋（NPD）**：所有人都有自我价值、被爱与理想的需要；本 skill 不诊断人格障碍。
- **历史文本的局限**：1914 年关于女性「自恋型选择」的论述带性别偏见，不作分析依据；1921c 的群体模型基于军队/教会，仅作提问工具。
- **群体不是病态**：不把成员说成愚蠢或疯狂；不教操纵群体；不预测某群体必然崩溃。
- **不把「理想化」等同「爱」**，也不把「升华」当道德命令；二者不是简单好/坏二分。
- **现实安全优先**：虐待、控制、霸凌、人身威胁优先于任何心理分析；不诊断、不给药、不替代治疗。

### 自查清单

- [ ] 是否先做了安全筛查（自伤/自杀、虐待/控制关系、群体人身威胁）？
- [ ] 第一段是否复述了用户原话与具体场景，并说明「历史理论、不作诊断；健康自恋 ≠ NPD」？
- [ ] 是否没有暗示「你的自我理想是错的」，且未使用 1914 年性别化旧论断？
- [ ] `rebuild_action` 是否具体、24–72h 可自证、不依赖他人点赞？
- [ ] 群体模块是否先看安全与离开可行性，未劝盲目退出或强行打破幻觉？
- [ ] 最终回复是否 ≤800 字，含下一步与安全/转介提醒？

## 📖 练习手册

1. **理想溯源表（10 分钟）**：写下 3 个「我应该成为的样子」，逐条标注「第一次像谁说的/什么时候/做到与没做到的后果」。只记录，不评价谁对谁错。
2. **小成功记录（5 分钟/天）**：每天写 1 件「我做到了」的可验证小事，附完成标准；不评价大小，不依赖他人点赞。
3. **标准条件化（10 分钟）**：把一句绝对标准（「我必须被所有人喜欢」）改写成「如果…则…；做不到时我会…」，保留 1 个仍愿选择的价值。
4. **欣赏 vs 理想化自检（10 分钟）**：对崇拜对象写两列：「具体可见的品质/行动」vs「我补出的完美」；再写「若 TA 让我失望，我会怎样」。
5. **批评拆解卡（5 分钟/次）**：被批评刺痛时，写「事实是什么 / 它击中了我的哪个理想 / 我下一步能改的一个点 / 我仍做得好的一个点」。
6. **群体三栏图（15 分钟）**：①群体共同要求/幻觉；②我的现实检验；③发声或离开的代价与资源。离不开时写 3 条最小自保动作。

## 🚫 反例黑名单（不要做的事）

1. **不要暗示「你的自我理想是错的」**：瞄准「唯一/完美/不可协商」，不瞄准「有理想」。
2. **不要把健康自恋与 NPD 混为一谈**：不诊断、不贴「你很自恋/自恋型人格」标签。
3. **不要在群体分析中轻率劝「你应该离开这个群体」**：先看经济/安全/可行性，再谈边界与最小自保。
4. **不要把「理想化」等同于「爱」或把「升华」当道德命令**：二者机制不同（R3–R6），不是好/坏二分。
5. **不要引用 1914 年性别化论断**：女性自恋型选择的旧说是时代局限，不作分析依据。
6. **不要在自伤/自杀/虐待/霸凌风险前继续分析自恋**：安全优先，先 STOP 并给资源。
7. **不要只讲理论不给动作，也不要在用户抗拒时强推**：每次至少给 1 个 24–72h 可自证行动；拒绝时尊重边界。

## 灰色地带

1. **健康自恋 vs 自恋型人格障碍**：没有本 skill 能判定的清晰分界；看功能、现实检验与是否可被反馈调节，而不是贴标签。
2. **理想化的灰色段**：欣赏、崇拜与理想化是连续谱；靠「是否丧失现实检验、是否离不开、是否被控制」划线。
3. **群体归属的两难**：既想保内核又离不开时，不逼用户在「留下=软弱 / 离开=勇敢」间二选一；先谈安全与最小自保。
4. **自我理想 vs 合理标准及溯源时机**：有些标准现实有益，先问是否可协商；自我强度不足时先重建、后溯源。
5. **群体模型的历史局限**：1921c 基于军队与教会，现代组织/网络群体各有差异，仅作提问工具。
6. **用户拒绝「自恋」这个词**：拒绝往往合理；改用「自我价值/标准/群体压力」等用户原话，不硬套术语。

**配套参考**：[references/freud-narcissism-identification.md](references/freud-narcissism-identification.md)（R 定位表、自我理想溯源表、群体/理想化工作纸）。
