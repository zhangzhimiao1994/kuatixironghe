---
name: freud-mourning-structure
description: 弗洛伊德的结构模型（本我-自我-超我）与哀悼忧郁模型。当用户说「我在纠结」「我应该但我做不到」「我控制不住自己」「我不知道自己想要什么」「我跟自己打架」，或丧失后持续自责、自我价值下降、「我不配好起来」时使用。先做入场鉴别，再选结构冲突线或哀悼忧郁线；只作历史理论读法，不作诊断。
input_schema:
  required: [presenting_conflict]
  optional: [self_worth_impaired, loss_clue, voices_heard, id_wish, reality_constraint]
output_schema:
  primary: {route: string, id_need: string, superego_source: string, reality_options: string, minimal_plan: string}
  secondary: [diagnosis_route, suicidal_ideation_flag, referral_needed]
---

# 结构模型与哀悼忧郁

**基于**：*Mourning and Melancholia* (1917e) + *The Ego and the Id* (1923b) + *New Introductory Lectures on Psycho-Analysis* (1933a) + *An Outline of Psycho-Analysis* (1940a [1938]) + *A Difficulty in the Path of Psycho-Analysis* (1917a)。

**证据说明**：R 节英文均逐字取自 `sources/freud-complete-works.txt`（Ivan Smith 编 *Freud – Complete Works*）；括号内为作品、年份与本版全集段号。中译为本 skill 工作译文。段号用于回查，不是标准版页码。

**配套参考**：[references/freud-mourning-structure.md](references/freud-mourning-structure.md)（R 定位表、三向拆解表、路线鉴别与工作纸）。

## 触发条件

### 应该触发
- **结构冲突线**：两个以上冲突需求把人撕扯（如父母期望 vs 自己想做的事）；说「我应该但我不想」「控制不住自己」「我不知道自己想要什么」「我跟自己打架」；反复拖延/刷手机后自责，且存在内部拉扯。
- **哀悼忧郁线**：丧失（人/关系/工作/地位/健康/理想/形象）后出现持续自责、低价值感、兴趣减退、说「我不配好起来」「一切都是我害的」。
- **混合线**：既在和自己打架，又在丧失后自我贬低、自我价值塌陷。
- 触发词：「纠结」「应该但不想」「控制不住」「我不配」「都是我害的」「和自己打架」「我应该听他们的」。

### 不应触发
- 只有一个简单偏好的二元选择（中午吃面还是吃饭）→ 普通决策，不套结构模型。
- 纯认知/信息不足的决策问题（没有情感冲突）。
- 情绪低落但自我价值完好、意识层面知道自己在哀悼 → 正常哀悼，陪伴即可。
- 有明确躯体/生物学原因的抑郁 → 先做医学评估。
- 焦虑、强迫检查、回避为主 → `freud-anxiety-defense`；系统性压力/文明压抑 → `freud-anxiety-civilization`。
- 自伤/自杀风险已到急性程度 → 先走安全流程，不做常规分析。
- 纯理论/文献问答 → `freud-development-overview` 或对应原文 skill。

### 边界样本
- 「我该按父母期望考公，可我想做设计；我知道应该听他们的，但我根本不想」→ 结构冲突线：三向拆解（本我/超我/现实）。
- 「跟恋人分手后天天自责，我不配好起来，一切都是我害的」→ 哀悼忧郁线：先丧失鉴别与安全，再反转/矛盾情感（两门槛齐备时）。
- 「我纠结今天中午吃面还是吃饭」→ 不触发：没有内部冲突与情感撕扯。
- 「我很低落，说不清是内心打架还是我不配，自我价值也塌了」→ 混合线：先哀悼忧郁线（风险更高），稳住后再做三向拆解。

## R：原文锚点

> 说明：英文逐字取自 `sources/freud-complete-works.txt`；中文为工作译文；R 编号在正文中回指。

1. "Thus the shadow of the object fell upon the ego, and the latter could henceforth be judged by a special agency, as though it were an object, the forsaken object." — *Mourning and Melancholia* (1917e), 段 3047〔对象阴影与批判性代理〕
2. "But this new discovery, which compels us, in spite of our better critical judgement, to speak of an ‘unconscious sense of guilt’, bewilders us far more than the other and sets us fresh problems, especially when we gradually come to see that in a great number of neuroses an unconscious sense of guilt of this kind plays a decisive economic part and puts the most powerful obstacles in the way of recovery." — *The Ego and the Id* (1923b), 段 3961〔潜意识罪疚感可能成为康复障碍〕
3. "We succeeded in explaining the painful disorder of melancholia by supposing that an object which was lost has been set up again inside the ego - that is, that an object-cathexis has been replaced by an identification." — 同篇, 段 3962〔丧失客体重新在自我内部设立〕
4. "Its relation to the ego is not exhausted by the precept: ‘You ought to be like this (like your father).’ It also comprises the prohibition: ‘You may not be like this (like your father) - that is, you may not do all that he does; some things are his prerogative.’" — 同篇, 段 3968〔超我/自我理想的双重命令：应像与不可像〕
5. "The super-ego retains the character of the father, while the more powerful the Oedipus complex was and the more rapidly it succumbed to repression (under the influence of authority, religious teaching, schooling and reading), the stricter will be the domination of the super-ego over the ego later on - in the form of conscience or perhaps of an unconscious sense of guilt." — 同篇, 段 3968〔超我的严厉与权威/宗教/学校/阅读的内化〕
6. "The ego ideal is therefore the heir of the Oedipus complex, and thus it is also the expression of the most powerful impulses and most important libidinal vicissitudes of the id." — 同篇, 段 3970〔自我理想是俄狄浦斯情结的继承者〕
7. "From the other point of view, however, we see this same ego as a poor creature owing service to three masters and consequently menaced by three dangers: from the external world, from the libido of the id, and from the severity of the super-ego." — 同篇, 段 3990〔自我同时服役于三方〕
8. "The ego’s relation to the id might be compared with that of a rider to his horse." — *New Introductory Lectures on Psycho-Analysis* (1933a), 段 4685〔骑手与马：自我并不拥有全部动力〕
9. "The poor ego has things even worse: it serves three severe masters and does what it can to bring their claims and demands into harmony with one another." — 同篇, 段 4686〔自我尽力调和三方要求〕
10. "But these two discoveries - that the life of our sexual instincts cannot be wholly tamed, and that mental processes are in themselves unconscious and only reach the ego and come under its control through incomplete and untrustworthy perceptions - these two discoveries amount to a statement that the ego is not master in its own house ." — *A Difficulty in the Path of Psycho-Analysis* (1917a), 段 3614〔自我不是自己家里的主人〕
11. "An action by the ego is as it should be if it satisfies simultaneously the demands of the id, of the super- ego and of reality - that is to say, if it is able to reconcile their demands with one another." — *An Outline of Psycho-Analysis* (1940a [1938]), 段 4958〔「恰当行动」的标准是三方同时被满足到可承受〕
## I：核心解释

**一句话**：结构模型把「我控制不住/我应该但不想」读成三方要求在一个自我里谈判；哀悼模型把「丧失后我不配」读成对象认同与批判性代理的分裂（R1、R7）。两者都是历史理论，不是诊断。

### 1. 结构模型：自我是中介者，不是主人

```
                 本我（Id）
        「我要，现在就要」——快乐原则
                    ↓ 压力
外部世界 ←—— 自我（Ego）——→ 超我 / 自我理想（Super-ego）
「不行，有后果」   ↑ 复述事实、找选项   「你应该 / 你不可以」
                    ↓
                 焦虑（三方拉扯的信号）
```

- **本我**：愿望与冲动的压力；不按逻辑、不只按现实行动。自我并不是「完全理性的主人」，它借来自本我的能量，并常用认同来讨本我欢心（R8、R10）。
- **自我**：面对现实、记忆、判断、协调；「行动恰当」不是消灭欲望或超我，而是同时满足本我、超我与现实到可承受的程度（R11）。
- **超我/自我理想**：不只是「道德警察」；它来自早期认同与俄狄浦斯情结的沉淀，带有「应像父亲/权威」与「不可像父亲/权威」的双重命令（R4–R6）；它的严厉可以进入潜意识，变成难以说清的罪疚感（R2、R5）。
- **「三个严厉的主人」**：外部世界、本我的力比多、超我的严厉（R7、R9）。冲突不是道德缺陷；是三方要求本来就不兼容。
- **健康不是「没有冲突」**：是能听见三方、能谈判、能暂时休战。症状/痛苦常是谈判失败或代价过高。

### 2. 哀悼模型：丧失如何变成自我贬值

```
丧失对象 → 现实检验：对象不在了 → 力比多不愿撤回
   ↓
认同：对象被设置进自我 → 「对象的阴影落在自我上」（R1、R3）
   ↓
自我的一部分成为批判性代理，对被对象染色的自我发难（R1）
   ↓
自责表面上骂自己，机制上可能骂的是被认同的客体
   ↓
矛盾情感（爱+恨） → 自杀风险不能只用「想开点」处理
```

### 3. 两条路线怎么分

| 观察点 | 结构冲突线（structure route） | 哀悼忧郁线（mourning route） |
|---|---|---|
| 主诉 | 「我应该但不想」「控制不住」「我不知道自己想要什么」 | 丧失后「我不配」「都怪我」「我走不出来」 |
| 自我价值 | 多数基本保留（但在自责时也可能下降） | 明显下降（本模型的关键鉴别点） |
| 核心机制 | 本我/超我/现实三方冲突；超我命令过严或过时 | 认同 + 批判性代理分裂 + 矛盾情感 |
| 首要处理 | 三向拆解、命名超我来源、重新分配权力、最小休战计划 | 安全、丧失鉴别、两门槛内的反转假设、矛盾情感、哀悼工作 |
| 风险 | 中低；若伴强烈绝望/自伤则升高 | 较高；自杀意念需立即安全处理 |
| 何时转线 | 出现丧失线索 + 自我价值塌陷 → 先走哀悼忧郁线 | 丧失线索不足或自尊完好 → 改走结构冲突线 |

**入场规则**：两者交织时，**先哀悼忧郁线**（风险更高），稳住后再回头做三向拆解。读法不确定时，先用三向拆解作为较通用的起点，但若发现丧失后显著自我价值塌陷，立即转哀悼线。

## A1：来源应用

1. **入场三问（R1–R11 的前置筛查）**：
   - 「最近有没有失去什么/什么开始变了？」（人/关系/工作/地位/健康/理想/形象）
   - 「你的自我价值感有没有明显塌下来？0–10 分，大概几分？」
   - 「现在有没有伤害自己的念头？是否安全？」
   答案决定路线与安全流程。
2. **结构线：三向拆解（R7–R11）**：
   - 本我：「如果完全不需要向任何人交代，你真正想要什么？」；若说不清，问身体反应、最近一次偷偷想做/做了什么的时刻。
   - 超我：「你听到哪些『应该/不可以/不配』的声音？第一次是谁说的？像谁的语气？」；命名来源，不急着审判来源。
   - 现实：「如果明天就行动，具体要面对什么约束/后果？有哪些可协商的选项？」
   输出三列，不追求立刻解决。
3. **结构线：重新分配权力（R11）**：
   - 本我：给安全出口（表达、运动、创作、延迟满足、写下愿望），不是全部满足或全部压抑。
   - 超我：区分「仍然现实有效的规则」与「已经过时/过严的旧命令」；把绝对句式（「必须/永远/不配」）改成可协商的条件句（「如果…则…」）。
   - 现实：与事实和约束谈判，找 1–3 个可逆的下一步。
4. **结构线：最小可行方案是「临时休战」**（R9、R11）：三方完全冲突时，先做基础生命维持（睡、吃、呼吸、按时起床、联系一个人），把「今天/24–72 小时内怎么活下来」写具体，不追求永久和平，也不作重大不可逆决定。
5. **哀悼线：先安全，再鉴别，再反转**：
   - 安全：直接问自杀/自伤意念；有则停止分析、给 12356。
   - 鉴别：自我价值是否明显受损（R4）；受损 → 忧郁机制读法；完好 → 正常哀悼，给空间。
   - 反转（R1、R3，两门槛齐备才用）：只作可证伪假设，配「符合/不符合」两列；不替用户断言。
   - 矛盾情感与哀悼工作：允许爱恨并存；每次处理一条记忆/期待，不设统一时间表。
6. **两线整合与转介**：若两条线都强（丧失 + 结构冲突），先做安全与哀悼鉴别；稳定后做三向拆解；若功能明显受损、症状持续加重、超过 2 个月无改善，或出现精神病性症状/现实检验失败 → 转介专业评估。

## A2：典型触发场景

- 「我在纠结：该按父母期望考公，可我自己想去做设计；我知道应该听他们的，但我根本不想，控制不住地跟自己打架。」
  → 结构冲突线；三向拆解 → 命名超我来源 → 重新分配权力 → 最小休战计划。
- 「自从跟恋人分手后，我天天自责，我不配好起来，一切都是我害的。」
  → 哀悼忧郁线；先安全；丧失对象 + 自我价值塌陷两门槛齐备时才可做反转假设；矛盾情感 → 哀悼工作。
- 「我控制不住刷手机到半夜，然后恨自己没出息。」
  → 结构冲突线：区分短期快感/逃避、超我指责、现实后果；不贴「自控力差」标签；产出可执行的替代与休战计划。
- 「我很低落，说不清是内心在打架还是我不配，两条好像都有，自我价值也塌了。」
  → 混合线：先哀悼忧郁线（安全 + 鉴别），稳定后再结构三向拆解。
- 「我不知道自己想要什么，只知道我不想现在这样。」
  → 结构线：从「不想怎样」与身体反应入场；若长期伴随空虚、自我价值塌陷、丧失 → 转哀悼/发展与专业评估。
- 「我只是想单纯二选一，中午吃饭还是吃面。」
  → 不触发：没有内部冲突与情感撕扯；直接帮选或列偏好即可。

## E：执行步骤

**输入 → 输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 安全与入场鉴别 | 用户原话、危险信号、丧失线索、自我价值 | `suicidal_ideation_flag`、路线初判、是否停止 |
| 2 复述与问题界定 | 具体事件、时间线、原话 | 一句复述、`route`（最终路线）、核心冲突/丧失 |
| 3 路线内拆解 | 路线 + 用户材料 | 结构线：三向诉求（R7–R11）；哀悼线：丧失与自尊（R1–R3） |
| 4 核心检验 | 上一步输出 | 结构线：过时命令条件化（R4–R6）；哀悼线：两门槛反转检验（R1、R3） |
| 5 方案/哀悼工作 | 检验结果 | 结构线：`minimal_plan`（24–72h 休战）；哀悼线：一条哀悼工作或转介 |
| 6 收口与复盘 | 前五步 | `diagnosis_route`（非诊断）、`referral_needed`、复查点（≤800 字） |

1. **安全与入场鉴别**　输入：用户原话、危险信号、丧失线索与自我价值 → 输出：`suicidal_ideation_flag` + 路线初判 + 是否停止。
   - 🛑 **STOP**：有自伤/自杀/伤人念头、计划或无法保证安全 → 停止分析，给 **12356**，紧急拨 **120/110**，联系可信任的人。
   - 核对丧失线索与自我价值（0–10 分）：丧失后自我价值明显下降 → **先哀悼忧郁线**；自我价值基本保留且为内心拉扯 → **结构冲突线**；两者并存 → **混合，先哀悼线**；简单偏好/纯信息选择 → 不适用，停止本 skill。
   - 🔴 **CHECKPOINT**：安全未通过 → 🛑 STOP；路线判为「不适用」→ 转普通决策，不得套模型。
2. **原话复述与问题界定**　输入：具体事件、时间线与原话 → 输出：一句复述 + `route` + 核心冲突/丧失点。
   - 用用户原话复述最纠结或最痛的一幕；不知道从哪说起则从最近一次具体场景切入；用户否定复述则请其改写并重核路线。
3. **路线内拆解**　输入：选定路线与用户材料 → 输出：三向诉求（结构线）或丧失/自尊/矛盾情感清单（哀悼线）。
   - **结构冲突线（R7–R11）**：对照 [references/freud-mourning-structure.md](references/freud-mourning-structure.md) 三向拆解表，分别写 `id_need`（本我愿望）、`superego_source`（应该/不配的声音与来源，不指控父母）、`reality_options`（至少 2 个现实选项）。若说不清想要什么，从「不想怎样」或身体反应入手，不硬填。
   - **哀悼忧郁线（R1–R3）**：列丧失清单、自我价值 0–10 分与矛盾情感；自尊完好且功能保留 → 按正常哀悼陪伴，不进反转。
   - 🔴 **CHECKPOINT**：结构线三向是否来自用户原话且获认领？哀悼线是否核清 `loss_object` 与 `ego_intact`？缺项 → 补问后再进第 4 步。
4. **核心检验**　输入：第 3 步输出 → 输出：可协商命令对照（结构线）或两门槛反转对照（哀悼线）。
   - **结构线（R4–R6、R11）**：逐条检验超我命令的现实有效性，将过严绝对句改为条件句，保留合理价值；溯源若加重自责 → 暂停拆解，先转第 5 步最小稳定。
   - **哀悼线（R1、R3）**：仅在「已交代丧失对象 + 自我价值受损」两门槛齐备时提出反转假设，附「符合/不符合」两列由用户自判；用户说「不像」立即收回，更崩溃则回第 1 步安全核对。
   - 🔴 **CHECKPOINT**：结构线是否至少 1 条旧命令条件化；哀悼线是否守住双门槛并附两列对照？否 → 重写。
5. **最小休战方案 / 一条哀悼工作**　输入：检验结果 → 输出：`minimal_plan`（24–72h）或一条哀悼工作。
   - **结构线（R9、R11）**：写 24–72 小时临时休战（基础生命维持 + 1 次本我安全出口 + 1 次可逆现实小步 + 1 句超我降级句式），且只依赖用户自己可做动作。
   - **哀悼线**：每次只做一条记忆/期待的现实告别；超过 2 个月无改善或功能显著受损 → 交专业评估。
6. **收口、复盘与转介**　输入：前五步记录 → 输出：`diagnosis_route`（历史读法路线，非诊断）+ `referral_needed` + 3/7 天复查点（≤800 字）。
   - 对照 [references/freud-mourning-structure.md](references/freud-mourning-structure.md) 复核清单，确认先复述、路线清晰、动作可勾、安全提醒在位。

> **输出纪律**：先给 2–3 句结论速览（复述冲突或丧失原话 + 路线选择），再给「依据/条件对照（三向拆解或双门槛符合/不符合）→ 原书依据（R 编号）→ 边界 → 可打勾行动（24–72h 临时休战或一条哀悼工作）」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 简单偏好误套结构模型 | 用户只问中午吃面还是吃饭，却拆出本我/超我/现实 | 核对是否有情感拉扯与内部冲突；没有则停止本 skill，改普通决策 |
| 跳过鉴别或混淆两条线 | 丧失后自尊塌陷却硬做三向拆解，或正常哀悼却套忧郁机制 | 先核对丧失线索与自尊（0–10）：受损走哀悼线（R1/R3），完好且拉扯走结构线（R7/R9） |
| 缺门槛强提反转或替用户断案 | 未交代丧失对象或自尊完好就说「你其实是在替 TA 扛」 | 守住双门槛，撤回断语，只保留现象描述或回退 `freud-classic-hub` 重路由 |
| 超我溯源加重自责或归罪父母 | 追问「像谁说的」后用户更崩溃，或把父母简单定性为加害者 | 暂停溯源，直转第 5 步最小休战计划；重申 R4–R6 是历史机制描述而非审判 |
| 休战方案依赖他人或无法执行 | 计划要求伴侣/父母先改变，或脱离用户现实资源 | 重写为仅靠用户自己 24–72h 可完成的动作；约束过强则降级到基础维持 + 联系一人 |
| 越界诊断或忽略危机/器质性因素 | 写出抑郁症/强迫症诊断、指导用药，或在自伤/精神病性症状下继续分析 | 🛑 有危机立刻 STOP 给 **12356** / **120/110**；诊断、用药与器质性线索交精神科/心理科 |

**如果 X 失败 → Y**：
- 如果 **缺少路线线索或说不清想要什么** → 从最近具体场景或「不想怎样」入手；路线难分先按结构线起手，一旦发现丧失后自尊塌陷立刻切哀悼线。
- 如果 **越界请求**（要临床诊断、药物、永久解决方案）→ 说明本模型为历史理论读法，不承诺一次解决，诊断与用药交精神科/心理科或持证专业人员。
- 如果 **假设偏题或用户拒绝模型** → 立即撤回反转假设或标签，回到用户原话与现实支持，不争辩。
- 如果 **引文未命中或理论时代局限** → 仅引本篇 R1–R11 及 [references/freud-mourning-structure.md](references/freud-mourning-structure.md) 已核条目，明示超我/忧郁皆为启发模型。
- 如果 **触发安全红线**（自伤/自杀/伤人/现实检验失败）→ 🛑 STOP，立即停止分析，给 **12356**、紧急 **120/110** 并联系可信任的人与急诊。

### 边界规则

- 本我/自我/超我是 1923 年的启发性模型，不是脑科学事实，也不是三个「小人」；「超我」不等于父母本人。
- 「忧郁」是弗洛伊德的历史范畴，不等同于现代抑郁症诊断；本模型不覆盖器质性、双相、精神病性障碍等全部情况。
- 正常哀悼没有统一时间表；「超过 2 个月无改善转专业评估」只是转介参考线，不是判决。
- 结构模型不要求「消灭冲突」或「本我服从现实」；目标是能谈判、能暂时休战、能作出可逆选择。
- 不把父母/文化/宗教简单说成「害你的人」，不贴「本我强/超我强」人格标签，不替代医疗与危机干预。

### 自查清单

- [ ] 是否先做了安全筛查（自伤/自杀 STOP），并按「丧失线索 + 自我价值」完成入场鉴别？
- [ ] 第一段是否复述了用户的具体事实与原话，并说明「历史理论读法、不是诊断」？
- [ ] 结构线：三向是否齐全、缺失不硬填、`minimal_plan` 为 24–72h 只依赖自己的临时休战？
- [ ] 哀悼线：反转是否仅在双门槛齐备时提出，且附「符合/不符合」两列由用户自判？
- [ ] 是否避免「你就是」「你在替 TA 扛」等断语，且正文 ≤800 字含复查与转介条件？

## 📖 练习手册

1. **三把椅子（15 分钟）**：为一件纠结的事，分别以「本我想要」「超我应该」「现实限制」三个视角各写 3 句话，不评判；最后写 1 个 24 小时内可做的小步。
2. **超我溯源表（10 分钟）**：写下最常听见的 3 句「你应该/不可以/不配」，每句标注「第一次像谁说的/什么场景/那时你多大」，不急着下结论。
3. **绝对句改条件句（10 分钟）**：把「我必须…」「永远…」「我不配…」改写成「如果我…则…；代价是…」；每个至少留一个仍愿选择的价值。
4. **自尊温度计（1 分钟/天）**：遇到自责时给自我价值打 0–10 分，并记一句原因；连续 7 天看趋势，用于辨别该走结构线还是哀悼线。
5. **最小休战清单（5 分钟）**：三方僵住时只列 4 件：睡觉、吃饭、呼吸/散步、联系一个人；做完即算完成。
6. **哀悼一条（5 分钟/天）**：写一段记忆或一个期待 + 一句「它已属于过去」，不贪多。

## 🚫 反例黑名单（不要做的事）

1. **不要没做入场鉴别就做忧郁机制分析**：先看安全、丧失、自我价值；正常哀悼自我价值完好，不病理化。
2. **不要在反转自责时替用户下结论，也不要缺门槛反转**：双门槛不齐不提反转；提也只给可证伪假设 + 两列。
3. **不要在自杀意念后继续任何理论分析**：立即停止，给 12356；紧急 120/110。
4. **不要把三向拆解当永久解决方案或人格测验**：不用「本我太强/超我太强」贴标签；最小方案只是临时休战。
5. **不要把超我说成「真实的人在你脑子里」或归罪父母**：命名来源不等于指控某人。
6. **不要轻信「想通了」等于好了**：情绪、睡眠、行动无变化时继续纵向观察。
7. **不要给诊断、药物指导或用统一时间表催用户「走出来」**：本 skill 是历史理论读法，不替代医疗与专业评估。

## 灰色地带

1. **结构冲突与哀悼忧郁交织**：常同时出现（丧失后既和自己打架又自责）；按风险优先，先哀悼线，再回头拆结构。
2. **「想通」的两副面孔**：情绪同步松动可能是整合；情绪不动可能是理智化；靠纵向观察，不靠一次判断。
3. **最小休战计划的边界**：「睡觉、吃饭、呼吸、联系一个人」是危机降级，不是长期方案；数周无改善即升级为专业介入。
4. **自我价值「有点塌」**：既非完好也非严重受损时，不硬贴标签；两条线并行观察，先安全，再选择起点。
5. **超我来源与合理规则**：命名来源保持描述而非审判；检验超我命令的现实有效性，不把所有「应该」一律拆掉。
6. **用户拒绝模型或路线**：尊重拒绝，回到用户自己的语言、实际需要与可执行支持；必要时转介。

**配套参考**：[references/freud-mourning-structure.md](references/freud-mourning-structure.md)（R 定位表、三向拆解表、路线鉴别与工作纸）。
