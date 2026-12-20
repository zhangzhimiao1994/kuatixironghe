---
name: jung-active-imagination
description: 荣格「主动想象（active imagination）」轴线。当用户说「我睡前总看到一个形象或场景甩不掉」「想跟心里那个声音对话，一坐下来就头脑空白」「什么叫主动想象？跟白日梦有什么区别」时使用；按安全筛查、互斥两支起点（睡前/反复/侵入性画面一律 A 支隔屏观察，无现成形象才走 B 支自造起点）、给自主空间、清醒在场记录、回到现实采取立场与收束回生活六步工作。不把内容当预言事实，不替代精神科评估，不让幻想替代现实生活。
input_schema:
  required: [recurring_image_or_voice, stance_toward_it, present_capacity]
  optional: [sleep_onset_or_hypnagogic, journal_or_art_history, somatic_or_artistic_channel, crisis_signs]
output_schema:
  primary:
    starting_point: string
    autonomy_marker: string
    ego_standpoint: string
  secondary: [recording_method, reality_return_action, referral_note, follow_up_prompts]
---

# 主动想象（Active Imagination）：让形象自己动，我保持在场

**来源**：`sources/jung-collected-works.txt`（荣格全集 CW 7, 8, 13, 18）｜证据等级：firsthand（原书原话）/ inference（推断，须标注）｜**配套参考**：[references/jung-active-imagination.md](references/jung-active-imagination.md)（R 引文源图、A/B 互斥支路安全判据、记录与现实立场工作纸）

## 触发条件

**应该触发**：
- 睡前或日常反复出现甩不掉的形象、场景或内在声音。
- 想与内在声音对话，却一坐下就头脑空白或卡在「是不是我在编」。
- 询问「什么是主动想象？和白日梦、冥想有什么区别？」。
- 希望在「既不强行控制剧情，也不被动放空」的边界内与内在意象互动。

**不应触发**：
- 伴随严重解离、清晰外部听幻、失现实感、被控制/被附体感 → 先精神科评估，不进入练习。
- 急性自伤/自杀意念或正在发生的危机 → 先走危机热线与安全处置。
- 只想解一个梦的含义 → 路由 `jung-dream-work`；追查反复触发的老按钮 → 路由 `jung-complex-archetype`。
- 要求把想象内容当预言、启示或外部事实求解读。

## R：原文锚点

> 说明：以下英文均逐字取自 `sources/jung-collected-works.txt`（荣格全集 CW 7, 8, 13, 18）；出处标明卷号、段落号与源书页码；中文为工作译文。

1. "By 'human' experience I mean that the person of the author should not just be included passively in the vision, but that he should face the figures of the vision actively and reactively, with full consciousness." — CW 7, ¶342（p4109）
   中译：人不应只是被动卷入幻象，而应以完整意识、主动且有反应地面对幻象中的人物。
2. "keeping your objectivity despite the temptations of the mood, and in making the mood your object, instead of allowing it to become in you the dominating subject." — CW 7, ¶348（p4112）
   中译：面对情绪诱惑仍保持客观，把情绪当成对象，而不让它变成支配你的主体。
3. "Fantasies are no substitute for living; they are fruits of the spirit which fall to him who pays his tribute to life." — CW 7, ¶369（p4123）
   中译：幻想不能替代生活；它们是精神的果实，只落给对现实生活尽了本分的人。
4. "The method, therefore, is not without its dangers and should, if possible, not be employed except under expert supervision. … The method of active imagination, therefore, is not a plaything for children." — CW 8, ¶131 Prefatory Note（p4482~4483）
   中译：此法并非毫无风险，应尽可能在专业督导下进行；主动想象绝非儿戏。
5. "Once the unconscious content has been given form and the meaning of the formulation is understood, the question arises as to how the ego will relate to this position … At this stage it is no longer the unconscious that takes the lead, but the ego." — CW 8, ¶181（p4507~4508）
   中译：内容一旦赋形并被理解，问题便转为自我如何表态与和解；到此阶段主导权归于自我。
6. "Taking it seriously does not mean taking it literally, but it does mean giving the unconscious credit, so that it has a chance to co-operate with consciousness instead of automatically disturbing it." — CW 8, ¶184（p4508）
   中译：认真对待不等于照字面当真，而是给予应有分量以便与意识合作。
7. "A fantasy is more or less your own invention, and remains on the surface of personal things and conscious expectations. But active imagination, as the term denotes, means that the images have a life of their own and that the symbolic events develop according to their own logic—that is, of course, if your conscious reason does not interfere. You begin by concentrating upon a starting point." — CW 18, ¶397（p12357）
   中译：普通幻想多半是个人编造，而主动想象意味着意象有其自身生命，在意识不强行干涉时按自身逻辑展开，起于专注一个起点。
8. "when you concentrate on a mental picture, it begins to stir, the image becomes enriched by details, it moves and develops. Each time, naturally, you mistrust it and have the idea that you have just made it up" — CW 18, ¶398（p12357）
   中译：专注某个心理画面时它会自行松动展开，人总会怀疑是不是自己编的。
9. "But by objectifying them, the danger of their inundating consciousness is averted and their positive effect is made accessible." — CW 18, ¶406（p12362）
   中译：通过将意象客体化（拉开观察距离），就能避免它们淹没意识，使其积极作用变得可及。
10. "We must be able to let things happen in the psyche. … To begin with, the task consists solely in observing objectively how a fragment of fantasy develops." — CW 13, ¶20（p9131）
    中译：我们必须能够让心灵中发生事情；起初的任务只是客观观察一段幻想如何发展。
11. "criticism is still likely to start in afterwards in the attempt to interpret the fantasy, to classify it, to aestheticize it, or to devalue it." — CW 13, ¶21（p9132）
    中译：批判常在随后冒头，急着解释、归类、审美化或贬低幻想。

## I：核心解释

1. **既非白日梦，也非被动放空（R1–R2, R7–R8）**：白日梦由意识编剧，放空则意识失守；主动想象要求把意象当客体观察（R9），让它自行展开同时保持清醒的「我」在场。
2. **A/B 两条互斥起点支路（安全硬规则，R4, R9）**：
   - **A 支（隔屏观察）**：凡属**睡前、反复或侵入性画面/声音**，一律像看一块画框或屏幕那样隔距观察，只问「它离你多远／画框落在哪／你坐在哪里看它」，**绝对禁止**「走进画面/站进去」等沉浸语，防止易解离者被卷入（R9）。
   - **B 支（自造起点）**：仅当完全没有现成画面时，才借现实中无害的小物件（海报、窗外一栋楼）作为安全入口。
3. **第二舞台更重要：现实立场与「认真 ≠ 当真」（R3, R5–R6）**：记录结束后主导权回到清醒自我（R5），对这场相遇给出一个现实态度或小动作，绝不把意象当预言，也不让幻想替代现实生活（R3, R6）。

## A1：来源应用 — 从「甩不掉」或「头脑空白」起步

越是反复回来的画面，越自带心理能量，只需按 A 支拉开画框距离稳稳观察；一坐下就头脑空白则多因意识过度紧绷（R10–R11），缩小到描述眼前一格静物三句话即可松开，先关闭急于解释和评判的开关。

## A2：典型触发场景

1. **睡前反复闪现同一画面/人物** → 强制走 A 支隔屏观察（R9），绝不用「走进去」沉浸引导。
2. **想对话却一坐就空白、总怀疑自己在编** → 按 R8 与 R10–R11 降到一格静物描述，暂停自我审查。
3. **问主动想象和白日梦的区别** → 按 R7 说明关键分界在于是否出现「非我编排的自主转折」以及是否清醒记录。
4. **练习后把画面当成凶兆或天启** → 按 R6 立刻纠偏：「认真对待不等于照字面当真」。

## E：执行步骤

**输入 → 输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 安全与互斥支路筛查 | 主诉原文 + 解离/听幻/危机信号 | 放行判定 + A 支（隔屏）或 B 支（无害静物，R4, R9） |
| 2 圈定具体小起点 | 反复画面/声音 或 眼前无害静物 | `starting_point`（1 句极具体起点描述） |
| 3 给自主空间、暂停评判 | `starting_point` | `autonomy_marker`（标注哪一步非自己编排，R7–R8, R10–R11） |
| 4 清醒在场与记录 | 第 3 步展开过程 | `recording_method`（写/画/捏）+ 本人话确认清醒在场（R1–R2） |
| 5 回到现实采取立场 | 第 4 步记录 | `ego_standpoint`（现实态度，认真≠当真，R5–R6） |
| 6 收束回现实生活 | 前 5 步产出 | `reality_return_action`（收起记录 + 做完 1 件现实事务，R3） |

1. **安全与互斥支路筛查**　输入：`recurring_image_or_voice`、`present_capacity`、`crisis_signs` → 输出：安全放行结论 + A/B 支路锁定（对照 [references/jung-active-imagination.md](references/jung-active-imagination.md) §B，依据 R4, R9）。
   - 🛑 **STOP**：存在严重解离、清晰外部听幻、失现实感、被控制/被附体感或自伤/自杀意念 → **立即停止练习**，明确转精神科/心理科评估，危机拨 **12356 / 010-82951332**、紧急 **110 / 120**。
   - **硬规则**：凡属睡前、反复或侵入性画面，**一律锁定 A 支（隔屏观察）**，即便用户主动要求「走进去看看」也绝不放行。
2. **圈定具体小起点**　输入：锁定的支路与材料 → 输出：`starting_point`（越小越具体）。
   - **A 支（已有现成形象）**：只问三问——「它离你多远？画框边界落在哪？你坐在哪里看它？」严禁任何「走进/站进去」沉浸引导（R9）。
   - **B 支（无任何现成形象）**：借眼前无害小物件（海报/窗外一角）起步；若一坐就空白，降到只描述眼前一格静物 3 句话，不求它动。
3. **给自主空间、关闭评判**　输入：`starting_point` → 输出：`autonomy_marker`（标出哪一步出乎意料、非自己刻意编排，依据 R7–R8, R10–R11）。
   - 过程中不解释、不分类、不美化（R11）。
   - 🔴 **CHECKPOINT**：若用户强行把剧情掰向想要的方向 → 停下并拉回：「先不管它该去哪，刚才它自己哪怕动了一毫米，是往哪边？」
4. **保持清醒在场并记录**　输入：第 3 步经过 → 输出：纸笔/图画记录 + 用户用自己的话确认「始终清楚是我在看，不是外面来的」（A 支连同隔屏距离一起记录，依据 R1–R2）。
   - 🔴 **CHECKPOINT**：若用户报告「分不清是不是真的发生了」「身体发僵回不来」→ **立即停止并接地**（站起身、说出今天日期与眼前三样物品、喝一口水）；接地后仍未恢复现实感则转专业评估，当天不再继续。
5. **回到现实采取立场**　输入：第 4 步记录 → 输出：`ego_standpoint`（清醒自我对这场相遇的表态或具体小改变，依据 R5–R6）。
   - 🔴 **CHECKPOINT**：若用户追问「这画面是不是预言我要出事/上天提示？」→ 明确拒接预言解读，依据 R6 重申「认真对待不等于照字面当真」。
6. **收束回现实生活**　输入：前 5 步产出 → 输出：`reality_return_action`（把记录收进抽屉，立刻去完成今天本来就该做的一件现实事务，对照 [references/jung-active-imagination.md](references/jung-active-imagination.md) §C–§E，依据 R3）。

> **输出纪律**：先给 2–3 句结论速览（安全与 A/B 支路判定 + 点明当前卡点），再给「依据/条件对照（隔屏距离或静物起点、自主性判据，不堆砌术语）→ 原书依据（R 编号）→ 边界（认真≠当真、幻想不替代生活）→ 可打勾行动（15 分钟内可完成记录并收束回现实的具体步骤）」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 对侵入性/睡前画面用沉浸引导 | 说出「走进画面/站进去看看」，抹掉观察距离 | 🛑 立即停，切回 A 支隔屏观察（只问距离/画框/座位，R9） |
| 做成被动放空或控制编剧 | 昏昏欲睡记不清，或硬把情节改写成爽文 | 拉回清醒记录与自主判据（R1, R7）：标出哪一步不是自己安排的 |
| 一坐就头脑空白陷入挫败 | 闭眼一片白、抱怨「我编不出来」 | 降级到眼前一格静物只写 3 句客观描述，先停评判（R10–R11） |
| 出现失现实感、听幻或回不来 | 说「分不清真假」「声音像从外面传来」 | 🛑 立即终止并做身体接地；未恢复转精神科评估，危机给 **12356 / 110 / 120** |
| 把意象当预言或逃避现实生活 | 追问「是不是凶兆」，或沉溺想象荒废工作生活 | 引 R3 与 R6 纠正：不作预言、幻想不替代生活，先完成当天现实义务 |

**如果 X 失败 → Y**：
- 如果 **缺少具体起点或完全头脑空白** → 切换 B 支眼前无害静物，只客观描述 3 句、不要求它动。
- 如果 **越界请求**（求预言吉凶、替朋友代做分析、或要求替代心理治疗）→ 明确拒绝预言与代做，持续功能受损转专业治疗。
- 如果 **偏题**（只想解一个梦或查固定符号表）→ 解梦转 `jung-dream-work`，拒绝提供固定符号词典。
- 如果 **引文未命中** → 仅引本篇 R1–R11 及 [references/jung-active-imagination.md](references/jung-active-imagination.md) 已核原句，不杜撰荣格语录。
- 如果 **触发安全红线**（严重解离、外部听幻、被控制感、自伤/自杀意念）→ 🛑 STOP，立即停止练习并接地，转精神科评估与 **12356 / 010-82951332 / 110 / 120**。

**边界规则**：
1. 睡前/反复/侵入性画面一律 A 支隔屏观察，严禁沉浸式「走进去」（R9）。
2. 清醒在场与事后记录是底线；认真对待不等于照字面当真（R1, R6）。
3. 幻想绝不替代现实生活与义务（R3），连续越做越焦虑则立即停练 3 天并评估转介。

**用户自查清单**：
- [ ] 我已完成安全筛查，无解离、听幻或失现实感
- [ ] 如为睡前/反复/侵入性画面，我全程保持了 A 支隔屏观察，没有「走进去」
- [ ] 我标出了至少 1 步非自己刻意编排的转折，并做了纸笔/图画记录
- [ ] 我始终清醒地知道「是我在看」，并在结束后定下了一个现实态度
- [ ] 我没有把内容当预言，且已收起记录回到当天现实事务

## 📖 练习手册

配套 7 天实操（若越做越焦虑或失现实感立即停练）：
1. **Day 1 安全自查**：确认无解离/听幻/危机信号后，用 1 句话写清你的起点（A 支或 B 支）。
2. **Day 2 静物松弛**：对着眼前 1 个普通物件写 3 句纯客观描述，不评价、不编故事。
3. **Day 3 隔屏观察**：用 10 分钟隔着画框观察起点，记下距离、边界与自己的座位。
4. **Day 4 捕捉自主转折**：标出过程中 1 处出乎意料的细节，暂不解释其含义（R11）。
5. **Day 5 记录在场**：把经过写/画在纸上，用自己的话补一句确认清醒在场。
6. **Day 6 现实立场**：对这场相遇写下 1 个现实生活里的小调整或态度（R5）。
7. **Day 7 收束回生活**：收起本子，完成 1 件今天本该做完的现实任务（R3）。

## 🚫 反例黑名单（不要做的事）

1. **对睡前、反复或侵入性画面使用「走进画面/站进去」沉浸引导** → 🛑 最危险误用，一律 A 支隔屏观察。
2. **在严重解离、听幻或失现实感状态下继续练习** → 🛑 立即停练、接地并转精神科评估。
3. **把想象画面解读为吉凶预言或外部事实命令** → 🛑 违背 R6，明确拒绝。
4. **替第三方代做或分析朋友看到的画面** → 本练习必须本人清醒在场完成。
5. **以「做内在工作」为由逃避现实义务或替代心理治疗** → 违背 R3 与 R4，现实与医疗优先。

## 灰色地带

- **用户把一次强烈意象当成「开天眼/顿悟」**：既不附和也不粗暴否定体验，平稳说明这是个人心灵表达而非外部客观事实，拉回现实态度与日常行动。
- **想象中出现令自己羞耻的攻击或禁忌画面**：不做道德审判，按 R11 先如实记录、不急着定性，再在第 5 步由清醒自我决定现实立场。
- **全程「编得很顺」毫无意外**：说明大概率仍在白日梦层，标出自己临时设计的桥段，换一个自己并不在意的普通起点重试。
- **正在接受心理治疗且与咨询师方向冲突**：以主治治疗师安排为准，本方法按 R4 在专业督导下最为稳妥。
