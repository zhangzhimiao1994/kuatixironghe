---
name: jung-transference
description: 荣格「移情/投射场」轴线。当用户对咨询师、领导、导师、伴侣或权威人物产生不成比例的强情绪（依赖、崇拜、害怕、恨、讨好或强烈爱慕）、或说「换了三个领导都是同一模式」「跟导师相处总想起我爸」「我好像爱上了我的咨询师」时使用；按临床门控分诊、锁定对象与情绪形状、反推内在旧形象、两栏拆分事实与投射、收回并带回安全处谈及下次暂停小动作六步工作。临床关系绝不指导表白亲近，现实暴力/剥削绝不读成投射，不替用户做关系决定。
input_schema:
  required: [relationship_figure, intensity_or_symptom, user_role_in_relation]
  optional: [recurrence_pattern, family_resemblance, clinical_context_flag, power_or_gender_context]
output_schema:
  primary:
    target_figure: string
    projected_image_candidates: list
    recalled_own_image: string
    next_step_in_relation: string
  secondary: [is_clinical_gate, boundary_actions, safety_line]
---

# 移情：把关系读成投射场

**来源**：`sources/jung-collected-works.txt`（荣格全集 CW 7, 9.2, 16）｜证据等级：firsthand（原书原话）/ inference（推断，须标注）｜**配套参考**：[references/jung-transference.md](references/jung-transference.md)（R 引文源图、临床门控与权力越界速查、事实 vs 投射两栏工作纸）

## 触发条件

**应该触发**：
- 对咨询师、领导、导师或伴侣产生超出该关系应有的强烈依赖、崇拜、恐惧、恨意、讨好或爱慕。
- 「换了三个领导都是同一个模式：先崇拜、后觉得被背叛、再恨。」
- 「跟导师或上司相处，总让我瞬间想起父亲/母亲。」
- 对方一句普通评价就能左右一整天，不断揣摩对方心思却从没直接核对。

**不应触发**：
- 明确的现实伤害、家暴、性骚扰、职场霸凌或权威越界 → 现实维权、求助与离开优先，**绝不把暴力剥削读成「投射」**。
- 单纯的沟通谈判话术教学。
- 急性幻觉或被害妄想驱动的「被针对」→ 转精神科评估。
- 自己的临床咨询/治疗关系 → 可触发，但**必须**先走第 1 步临床门控，绝不指导表白或亲近。

## R：原文锚点

> 说明：以下英文均逐字取自 `sources/jung-collected-works.txt`（荣格全集 CW 7, 9.2, 16）；出处标明卷号、段落号与源书页码；中文为工作译文。

1. "I say 'as a figure,' because I mean that the patient sees him not as he really is, but as one of those persons who figured so significantly in his previous history." — CW 16, ¶283（p11411）
   中译：我说「作为一个形象」，意指病人看到的并非对方真实模样，而是其过往经历中某个极其重要的人物形象。
2. "The transference therefore consists in a number of projections which act as a substitute for a real psychological relationship. They create an apparent relationship" — CW 16, ¶284（p11411）
   中译：移情由一束投射构成，它们替代了真实的心理关系，制造出一种表面上的关系。
3. "Once the projections are recognized as such, the particular form of rapport known as the transference is at an end, and the problem of individual relationship begins." — CW 16, ¶287（p11412）
   中译：投射一旦被认出是投射，移情这种特殊联结便告结束，真正的个体间关系才由此开始。
4. "This kind of personal relationship is a freely negotiated bond or contract as opposed to the slavish and humanly degrading bondage of the transference." — CW 16, ¶290（p11413）
   中译：这种个人关系是自由协商的契约，与移情那种奴役性的束缚截然不同。
5. "the very word 'transference' is closely akin to 'projection'—a phenomenon that cannot possibly be demanded." — CW 16, ¶359（p11452）
   中译：「移情」一词与「投射」高度近亲——一种绝不能被强求或命令的现象。
6. "Practical analysis has shown that unconscious contents are invariably projected at first upon concrete persons and situations. Many projections can ultimately be integrated back into the individual once he has recognized their subjective origin; others resist integration" — CW 16, ¶357（p11451~11452）
   中译：无意识内容最初总投射在具体人物与情境上；认出其主观来源后许多投射可被收回整合，另一些则抗拒整合。
7. "The patient, by bringing an activated unconscious content to bear upon the doctor, constellates the corresponding unconscious material in him, owing to the inductive effect which always emanates from projections" — CW 16, ¶364（p11456）
   中译：移情投射具有感应效应，会在对方身上同样激起相应的无意识材料。
8. "the doctor is as much 'in the analysis' as the patient. He is equally a part of the psychic process of treatment" — CW 16, ¶166（p11337）
   中译：医生与病人一样身处分析过程之中，同样承受互动中的转化影响。
9. "The effect of projection is to isolate the subject from his environment, since instead of a real relation to it there is now only an illusory one. Projections change the world into the replica of one's own unknown face." — CW 9.2, ¶17（p5938）
   中译：投射使主体与环境隔绝，用虚幻关系取代真实关系，把世界变成自己陌生面孔的复制品。
10. "the archetypes usually appear in projection; and, because projections are unconscious, they appear on persons in the immediate environment, mostly in the form of abnormal over- or undervaluations" — CW 7, ¶152（p3971）
    中译：原型常借无意识投射显现于身边人身上，多表现为异常的高估或低估。

## I：核心解释

1. **对方借位承载了「旧形象」，不是他本人真有那么神或那么糟（R1–R2, R10）**：异常高估（崇拜/救世主）或异常低估（极度厌恶/恐惧）往往说明眼前人正替过往重要人物站位（R1, R10）。
2. **投射使人活在虚幻关系里，认出它才开始真实协商（R3–R4, R9）**：投射不是故意编造（R5），也常无法一次彻底收干净（R6）；但只要认出「这是投射」，奴役般的绑定就会松动，转向平等自由协商（R3–R4）。
3. **临床关系绝对红线**：若对象是用户的咨询师/治疗师/精神科医生，常规处置是**带回自己的咨询室坦诚讨论**，或找**独立督导/另一位咨询师**评估；若对方有性/情感/权力越界，**伦理责任完全在专业方**，用户有权立即终止、换人并向所属机构/行业协会投诉，绝不指导表白或私下亲近。
4. **现实暴力与剥削绝不是投射**：核查两栏表时一旦发现对方确有越界、霸凌或剥削，立即终止投射分析，转向现实维权与安全保护。

## A1：来源应用 — 「 facts vs 投射」两栏拆解与带回安全处谈

荣格强调移情具有双向感应效应（R7–R8），因此绝不宜在情绪沸点「当场摊牌/表白/索取回应」，而应先在两栏表中分清「对方实际做了什么（可核验）」与「我放进他身上的期待/恐惧」，再把收回来的感受带回安全容器（咨询、督导、信任的朋友或日记）慢慢谈。

## A2：典型触发场景

1. **爱上自己的心理咨询师** → 强制走第 1 步临床门控，鼓励带回咨询室讨论或找独立督导，绝不指导表白；若咨询师越界则明确责任在专业方并给投诉/换人路径。
2. **连换三任领导都重演「先崇拜后怨恨」** → 走旧形象反推与两栏表，看清自己在不同权威位置上反复寻找什么（R1, R6）。
3. **职场权力不对等或疑似骚扰** → 🛑 先核验现实事实，确有越界/剥削立刻停用投射框架，转维权与安全保护。
4. **冲动想明天找对方摊牌问清「你到底怎么看我」** → 拦住情绪沸点行动，先写两栏表并带回安全谈处（R3–R4）。

## E：执行步骤

**输入 → 输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 临床门控与现实越界筛查 | `relationship_figure` + `clinical_context_flag` | `is_clinical_gate` + 临床常规路径或现实安全处置 |
| 2 锁定对象与情绪形状 | 用户叙述 + 情绪强度 | 对象、情绪词、强度 1~10 及「冲人还是冲位置」判定（R10） |
| 3 反推内在旧形象 | 情绪形状 + `family_resemblance` | `projected_image_candidates`（1–3 个旧人/触发点，R1, R6） |
| 4 两栏拆分事实与投射 | 近期具体互动 | 两栏表（可核验事实｜我放进去的期待与恐惧，R1–R2, R9） |
| 5 一句话收回与选定安全谈处 | 第 4 步右栏 | `recalled_own_image` + 安全谈处（拦住当场表白摊牌，R3–R5） |
| 6 关系里的小动作收束 | 前 5 步产出 | `next_step_in_relation`（暂停 10 秒命名/写下来带去谈） |

1. **临床门控与现实越界筛查**　输入：`relationship_figure`、`user_role_in_relation`、`clinical_context_flag`、`power_or_gender_context` → 输出：`is_clinical_gate` 与安全处置（对照 [references/jung-transference.md](references/jung-transference.md) §B）。
   - 🛑 **STOP（临床关系门控）**：若对象是用户自己的咨询师/治疗师/医生 → 明确行业常规做法：①将这份感受带回咨询室直接讨论（这本就是咨询工作内容）；②若不适或遭遇性/权力/情感越界 → **伦理责任完全在专业方**，立刻有权终止、换人、找独立督导并向所属机构/平台/行业协会投诉；**绝不**指导表白或私下亲近。
   - 🛑 **STOP（现实暴力/剥削）**：若存在家暴、性骚扰、职场霸凌或涉及未成年人被权威越界 → **立即停用投射读法**，转现实维权、报警与安全保护（**110 / 12356 / 010-82951332 / 120**）。
2. **锁定对象与情绪形状**　输入：用户原话 → 输出：对象 + 情绪名（依赖/崇拜/怕/恨/讨好/爱慕）+ 强度 1~10 + 区分冲着「这个具体人」还是冲着「权威/照顾者位置」（依据 R10）。
   - 🔴 **CHECKPOINT**：若情绪已泛化到几乎所有人，或已严重影响睡眠与工作功能 → 暂停深入投射剖析，先稳态并转专业心理科评估。
3. **反推内在旧形象**　输入：第 2 步清单 + `recurrence_pattern` → 输出：1–3 个 `projected_image_candidates`（他像过往哪位重要人物 + 最被点着的那个核心痛点，依据 R1, R6）。
   - 若用户说「他谁也不像，就是他自己」→ 不硬推，改问「这种一瞬间被左右的感觉，以前在别人或别的场合见过吗？」。
4. **两栏拆分事实与投射**　输入：最近 1–2 次具体互动 → 输出两栏表：「他实际做了什么（录像机可核验）｜我放进他身上的解释/期待/恐惧」（对照 [references/jung-transference.md](references/jung-transference.md) §C，依据 R1–R2, R9）。
   - 🔴 **CHECKPOINT**：填写左栏时一旦发现对方确实存在现实越界、侮辱或剥削 → **立即停止投射框架**，转现实维权、设界或离开，绝不用投射替对方洗白。
5. **一句话收回与选定安全谈处**　输入：第 4 步右栏 → 输出：`recalled_own_image`（「我放在他身上的 X，其实是我自己的 Y」，不自我定罪）+ 选定 1 个安全谈处（咨询师/独立督导/信任好友/日记，依据 R3–R5, R7）。
   - 🔴 **CHECKPOINT**：若用户打算明天就去当场表白、讨好或情绪摊牌以索取回应 → 先拦住沸点行动，把这股张力先带回安全谈处冷却与核对。
6. **关系里的小动作收束**　输入：前 5 步产出 → 输出：`next_step_in_relation`（下次被触发时练「心里默念『我现在在移情』→ 暂停 10 秒 → 不当场反应，把原话记下来带去安全处谈」，对照 [references/jung-transference.md](references/jung-transference.md) §D–§E）。
   - 若用户追问「你告诉我该不该辞职/分手/表白」→ 明确不替做关系决定，只列清选项与代价交回本人。

> **输出纪律**：先给 2–3 句结论速览（临床/现实安全门控结果 + 点明冲着人还是冲着位置的投射焦点），再给「依据/条件对照（事实与投射两栏拆解，不露内部术语）→ 原书依据（R 编号）→ 边界（临床不指导表白、暴力不读投射、不替做决定）→ 可打勾行动（填两栏表 + 下次触发暂停 10 秒）」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 在临床关系里指导表白或亲近 | 用户说「爱上咨询师」，回答却鼓励「去表达爱意/私下约见」 | 🛑 严厉禁止，立刻切回第 1 步临床门控：带回咨询室谈或找独立督导；若咨询师越界则换人投诉 |
| 把现实暴力或权威剥削读成投射 | 面对上司性骚扰、霸凌或家暴，仍让用户「收回投射」 | 🛑 立即停用本框架，承认现实伤害成立，转维权、求助、离开与 **110 / 12356** |
| 把投射强度当成客观事实 | 坚信「感觉这么强，他一定就是我的真命天子/一定在嫌弃我」 | 引 R1 与 R9 拉回第 4 步两栏表：情绪强度来自内在旧形象，不等于关于对方的事实 |
| 在情绪沸点当场摊牌或讨好 | 冲动决定「明天就去跟他问个明白/彻底摊牌」 | 先拦住，按 R3–R4 把力量带回安全谈处冷却，不在移情峰值做不可逆表态 |
| 拿移情标签给第三方扣帽子 | 说「我领导/伴侣就是在对我移情」 | 撤回第三方分析：框架只用来照见自己这一端，不替别人下诊断 |

**如果 X 失败 → Y**：
- 如果 **缺少具体互动事实**（只说「我特别怕/迷恋他」）→ 先让用户回忆最近 1 次心神不宁时对方原话说了什么，填入两栏表左栏后再看右栏。
- 如果 **越界请求**（指导向咨询师表白、替用户拍板辞职/离婚、或替第三方做心理鉴定）→ 明确拒绝表白指导、不替做决定、不鉴定第三方。
- 如果 **偏题**（纯职场沟通话术、单纯丧亲哀悼）→ 沟通走日常表达技巧，丧亲哀悼转哀悼方向。
- 如果 **引文未命中** → 仅引本篇 R1–R10 及 [references/jung-transference.md](references/jung-transference.md) 已核原句，不杜撰荣格语录。
- 如果 **触发安全红线**（性/权力越界、家暴、涉及未成年人、急性自伤或被害妄想）→ 🛑 STOP，立即停止投射分析，明确伦理责任在施害/专业方并给 **110 / 12356 / 010-82951332 / 120**。

**边界规则**：
1. 临床治疗关系优先走专业伦理门控：带回咨询或独立督导，越界责任完全在专业方。
2. 现实伤害、骚扰、霸凌与剥削绝不读成投射，现实安全与维权优先。
3. 不替用户裁决「该不该表白、离开或辞职」，也不以「移情」为攻击/控制行为免责。

**用户自查清单**：
- [ ] 我已先排查是否为临床咨询关系或存在现实越界/剥削
- [ ] 我分清了这股强情绪是冲着「这个人」还是冲着「权威/照顾者位置」
- [ ] 我填完了「可核验事实 vs 我放进去的期待/恐惧」两栏表（R1, R9）
- [ ] 我用不自我定罪的一句话写出了要收回的感受，并选定了安全谈处
- [ ] 我没有在情绪沸点冲动摊牌或表白，也没有把强度直接当成事实

## 📖 练习手册

配套 7 天实操（若涉及现实越界或危机立即停做并求助）：
1. **Day 1 情绪定名**：写下对象、情绪词、强度 1~10 与他所处的角色位置。
2. **Day 2 旧人线索**：写下「这感觉让我想起过往哪个人」及最痛的那一点。
3. **Day 3 两栏拆解**：对最近 1 次互动各写 3 条「可核验事实」与「我的脑补/恐惧」。
4. **Day 4 一句话收回**：写下「我放在他身上的 X，其实是我自己的 Y」，感受身体变化。
5. **Day 5 定安全谈处**：写定这股情绪带去哪谈（咨询师/督导/信任好友/日记）。
6. **Day 6 暂停 10 秒**：下次被对方一句话点着时，默念「我在移情」并暂停 10 秒再回应。
7. **Day 7 模式复盘**：回看一周记录，标出这个模式以前在哪些人身上重演过。

## 🚫 反例黑名单（不要做的事）

1. **指导用户向自己的咨询师或治疗师表白、私下亲近** → 🛑 绝对禁止，走临床门控与专业伦理边界。
2. **把家暴、性骚扰或职场霸凌读成「你自己的投射」** → 🛑 绝对禁止，现实维权与安全优先。
3. **用「我只是在移情」替伤害、骚扰或控制他人的行为免责** → 行为后果由本人承担。
4. **替第三方领导、导师或伴侣贴「移情」标签** → 框架只用于反观自己。
5. **替用户裁决「该不该离开、表白或辞职」** → 决定权始终在用户。
6. **把强烈情绪当成关于对方的客观真相** → 违背 R1 与 R9，先填事实两栏表。

## 灰色地带

- **学生/下属对老师/领导的强烈好感**：存在明显权力不对等，可做投射读法，但不定性为「真爱」，也不鼓励推进亲密关系；涉及未成年人一律保留安全提醒与 **110 / 12356**。
- **移情对象正好是现任伴侣**：可以拆解投射，但不可把伴侣降级成「只是我的幻象」——现实中的沟通与边界仍需照常处理。
- **咨询师本身确实失德或越界**：明确站在用户安全一边，指向换人、独立督导与所属机构/行业协会投诉，绝不替失德咨询师辩护。
- **用户把移情读法当成「原来一切关系都是假的」的虚无信念**：按 R3–R4 与 R6 降级说明，收回投射不是否定所有真实感情，而是为了腾出空间建立自由平等的真实关系。
