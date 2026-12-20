---
name: forecast-fox-dragonfly
description: 龙蜻蜓之眼——像狐狸一样聚合多视角，主动搜寻冲突意见，把正题与反题合成为可判对错的单一判断，避开刺猬式「一个大想法套所有事」的绿镜片。当用户说「我一眼就看穿了」「这事就一个道理」「他们都错了就我对」「帮我找盲区或反对意见」「两边意见相反怎么合起来」时触发；先做绿镜片体检 → 搜寻独立冲突视角 → 正反合成 → 事前写下改向信号，不替用户拍板、不硬凑假反面、不做医疗/法律/投资担保。
input_schema:
  required: [question_or_judgment, current_perspectives, usage_mode]
  optional: [sources_consulted, opposing_views, decision_deadline]
output_schema:
  primary:
    lens_check: string
    perspective_set: string
    synthesis: string
  secondary: [opposing_view_search, swing_signals, openness_flags]
---

# 龙蜻蜓之眼：多视角聚合，别戴绿镜片

**来源**：`sources/superforecasting.txt`（《Superforecasting》Ch.3 Keeping Score / Ch.5 Supersmart? / Appendix Ten Commandments #5）｜证据等级：firsthand（原书原话）/ inference（实操推演，须标注）｜速查表与工作纸：[references/forecast-fox-dragonfly.md](references/forecast-fox-dragonfly.md)

## 触发条件

**应该触发**：
- 用户对复杂事件只给出单一解释，或反复用同一套道理套不同问题（「关键就一点……」「我一眼就看穿了」）。
- 用户主动询问「我是不是只看了一面」「这个判断有没有盲区」「帮我找个反对意见」。
- 用户面对两份或多份互相冲突的意见（正题 / 反题），需要合成为一个落地的判断。
- 用户先入为主认定了一边，却即将为高风险决定下注。
- 团队讨论出现一边倒，用户需要引入独立的不同声音。

**不应触发**：
- 命题本身含糊、缺少截止日或判定标准 → 先转 `forecast-calibrate-claim`。
- 已有清晰命题，需要从零费米拆解并找基准率 → 转 `forecast-fermi-baserate`。
- 已有存档预测，来了新证据需要决定更新幅度或复盘 → 转 `forecast-update-postmortem`。
- 判断一道题值不值得花精力去估 → 转 `forecast-triage-question`。
- 纯事实查询、算术题或危机/就医语境 → 直接查算或转专业资源。

## R：原文锚点

1. "The fox knows many things but the hedgehog knows one big thing."（《Superforecasting》Ch.3, Keeping Score, p.69）
2. "Foxes beat hedgehogs on both calibration and resolution. Foxes had real foresight. Hedgehogs didn't."（《Superforecasting》Ch.3, Keeping Score, p.69）
3. "So the hedgehog's one Big Idea doesn't improve his foresight. It distorts it."（《Superforecasting》Ch.3, Keeping Score, p.71）
4. "They deploy not one analytical idea but many and seek out information not from one source but many."（《Superforecasting》Ch.3, Keeping Score, p.74）
5. "Foxes aggregate perspectives."（《Superforecasting》Ch.3, Keeping Score, p.77）
6. "Stepping outside ourselves and really getting a different view of reality is a struggle. But foxes are likelier to give it a try."（《Superforecasting》Ch.3, Keeping Score, p.79）
7. "So you have an outside view and an inside view. Now they have to be merged, just as your brain merges the different perspectives of your two eyeballs into a single vision."（《Superforecasting》Ch.5, Supersmart?, p.121）
8. "For superforecasters, beliefs are hypotheses to be tested, not treasures to be guarded."（《Superforecasting》Ch.5, Supersmart?, p.127）
9. "In classical dialectics, thesis meets antithesis, producing synthesis. In dragonfly eye, one view meets another and another and another—all of which must be synthesized into a single image."（《Superforecasting》Appendix, Ten Commandments #5, p.281）
10. "Each side should list, in advance, the signs that would nudge them toward the other."（《Superforecasting》Appendix, Ten Commandments #5, p.281）

## I：核心解释

1. **狐狸与刺猬是真实的前瞻分水岭**：刺猬围绕一个「大想法」组织全部思考，狐狸则动用多种分析工具与信息源；长期实证显示狐狸在校准与分辨率两项上双胜（R1、R2、R4）。
2. **大想法就是永不摘下的绿镜片**：绿镜片会把一切现实染成同一种颜色，反而扭曲判断（R3）；信息越多、越熟悉该领域，刺猬越容易只增自信不增准确。
3. **龙蜻蜓之眼的核心是聚合多视角**：像蜻蜓复眼把成千上万个小透镜合成为一张高清画面，狐狸把外部视角、内部视角与多个独立视角合成一个判断（R5、R7、R9）。
4. **换位思考是反本能的刻意动作**：跳出自我中心视角天然很费力，狐狸的优势在于愿意主动去做这件事（R6）。
5. **用事前改向信号检验开放心态**：把信念当待检验的假设而非待守护的财宝（R8），并在事前写下「什么迹象会把判断推向对面」（R10），把开放心态落成可执行规则。

## A1：来源应用

- **书里的四种视角获取法**（完整方法卡片与 AOM 自测题见 [references/forecast-fox-dragonfly.md](references/forecast-fox-dragonfly.md) §1~§2）：
  1. **脑袋里的群众（the crowd within）**：先认真假设自己最初判断是错的、写出为什么错、再重估一次并合并，准确度提升接近另找一人重估。
  2. **写下推理请人挑错（Bill Flack）**：把推理公开写给队友审视，或退开一步问「换作旁人会被这套说辞说服吗」。
  3. **刻意多元化信源（Doug Lorch）**：给数百个信源按立场、题材、地域打标签，主动优先阅读异质来源，做到主动开放心态（AOM）。
  4. **多手辩证落地（OPEC 减产示范）**：写出「一方面……另一方面……第三方面……」，最后收敛到可检验的百分比（「感觉偏否，80%」），而非含混打太极。

## A2：典型触发场景

1. 「这事我一眼就看穿了，根本没什么复杂的，就是他们贪心。」（刺猬绿镜片信号）
2. 「两个朋友给了完全相反的意见，一个说该做、一个说别做，怎么合起来？」（正反合）
3. 「帮我看看这个判断有没有盲区，我已经认定是这一个原因了。」（主动找反对视角）
4. 「大家都说肯定稳了，但我觉得讨论太一边倒。」（团队引入独立异见）
5. 「我收集了一大堆资料，越来越确信自己是对的，想核查是不是掉进回音室。」（只增自信不增准确）

## E：执行步骤

**输入→输出表**：

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 绿镜片体检 | 待判事项 + 用户当前理由 | 刺猬/狐狸诊断 + 识别出的重复「大想法」 |
| 2 搜寻独立冲突视角 | 当前视角 + 已有信源 | 含至少 1~2 个独立反向/异质来源的视角清单 |
| 3 正反合收敛判断 | 视角清单 | 落地的单一合成判断 + 各视角取舍说明 |
| 4 事前写下改向信号 | 合成判断 | 双方各自的「改向触发迹象」清单 + 可追溯记录 |
| 5 外人审视（可选复核） | 合成判断 + 改向清单 | 挑出的推理漏洞 + 修正后判断 |

1. **绿镜片体检**　输入：`question_or_judgment` + `current_perspectives` → 输出：单一视角/多视角诊断（`lens_check`）。
   - 检查用户是否在用同一个「大想法」套用不同问题，且近期新增信息全部只支持原立场（对照 R1、R3）。
   - 追问：「如果这个大想法错了，会出现什么我现在完全没看到的现象？」
   - 🔴 **CHECKPOINT**：用户坚称「这就是唯一正确的道理」且拒绝谈其他可能 → 停在此步，不正面争辩；要求先把该道理改写成一句可证伪假设，再问「假如现实完全相反，世界会呈现什么迹象」（R8），把「财宝」转为「假设」后再进入步骤 2。
2. **搜寻独立冲突视角**　输入：`current_perspectives` + `sources_consulted` + `opposing_views` → 输出：多来源视角清单（`perspective_set` + `opposing_view_search`）。
   - 主动寻找不同机制、不同信息源的相反视角（外部历史视角 + 内部具体视角 + 异见者视角，对照 R4、R6）；若独自作业，调用「脑袋里的群众」假设原判为错重估一次（见 [references/forecast-fox-dragonfly.md](references/forecast-fox-dragonfly.md) §1）。
   - 用「一方面……另一方面……第三方面……」书面展开，禁止只在心里默念。
   - 🔴 **CHECKPOINT**：找来的「反对意见」底层假设或信息源与原观点同源 → 停下并剔除；要求把「来源」与「底层机制」分栏列出，来源重复的不算新视角（R4）。
3. **正反合收敛判断**　输入：步骤 2 视角清单 → 输出：单一合成判断（`synthesis`）+ 各视角权重说明。
   - 像两眼画面合成单一视觉一样合并外部视角与内部视角、正题与反题（对照 R5、R7、R9），明确写出哪些视角被吸收、哪些被压过以及原因。
   - 合成必须落到可判对错的倾向或百分比（如「偏否，75%」），参考 [references/forecast-fox-dragonfly.md](references/forecast-fox-dragonfly.md) §3 工作纸填写。
   - 🔴 **CHECKPOINT**：用户把合成写成「两边都有理，到时候再看」的和稀泥 → 停下并拉回；强制落到明确倾向或概率，若确属势均力敌，必须明确写「当前不可判定」并列出还缺哪项决定性证据。
4. **事前写下改向信号**　输入：步骤 3 合成判断 → 输出：双方改向信号清单（`swing_signals`）+ 日期存档。
   - 强制正反双方各自在事前写下 2~3 条「一旦出现就会把我推向对面」的具体迹象（对照 R10）。
   - 将判断、理由、改向信号连同日期存档，后续收到新证据直接转 `forecast-update-postmortem`。
5. **外人审视（复核漏洞）**　输入：步骤 3–4 产物 → 输出：被指出的盲区或漏洞 + 最终修订版。
   - 参照 Bill Flack 做法，把书面推理发给持不同意见的人挑错，或自行切换旁观者身份逐句质询「若我是外人，会被这套论证说服吗」（对照 R6、R8）。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 刺猬绿镜片 | 用同一套宏大叙事解释所有事，只吸收支持证据 | 🛑 停在步骤 1；引用 R3、R8，要求写出「若它错了会怎样」，强行引入至少 1 个独立反向视角 |
| 同源假多视角 | 找了 3 篇不同作者的文章，底层引用的是同一套假设与数据 | 🛑 退回步骤 2；按「来源 + 机制」去重，不满足独立性不算新视角（R4） |
| 和稀泥伪合成 | 「正反都有道理，说不准，先看看吧」 | 🛑 退回步骤 3；强制落到可检验倾向或概率，若真判不了则明写缺哪条证据（R9） |
| 为反而反强凑异见 | 证据已一边倒（如物理常识），却硬造荒谬反面观点 | 🛑 区分绿镜片与常识；证据一边倒时直接偏向高证据侧，明标证据分布而非强凑反题 |
| 事后宣称「早想到」 | 结果反转后说「我当初也考虑过另一面」 | 🛑 核查步骤 4 存档；事前未写下的改向信号一律不算数（R10） |
| 视角过载瘫痪 | 收集十几种观点越看越乱，完全无法收敛 | 🛑 按「能否改变最终判断」排序，只保留前 3 个高影响力视角进入步骤 3 合成 |

**如果 X 失败 → Y**：
- 如果待判命题本身缺少事件定义或截止日 → 停在步骤 1，先分流至 `forecast-calibrate-claim` 钉死命题。
- 如果用户要求工具直接替他选边或做医疗/法律/投资担保 → 停在视角合成层，明示最终判断与决策责任归用户本人。
- 如果用户只需对单一已有预测按新证据调概率 → 退出多视角流程，转 `forecast-update-postmortem`。
- 如果引文核验发现与 `sources/superforecasting.txt` 不符 → 立即按原书逐字更正或删去，严禁凭记忆伪造。
- 如果议题涉及就医、自伤、心理危机 → 触发安全分流，停止视角分析，转向专业支持与医疗资源。

**边界规则**：
1. 本 skill 只负责视角体检、独立搜寻与正反合成，不替用户拍板下注。
2. 新视角必须具备来源或底层机制的独立性（R4），拒绝同源凑数。
3. 合成结果必须可判对错，或明确写清「当前不可判定 + 所需决定性证据」（R9）。
4. 不提供投资、医疗、法律方面的专业结论或担保。

**自查清单**：
- [ ] 已做过绿镜片体检，排除了用单一「大想法」硬套全盘？
- [ ] 至少引入了 1 个不同来源、不同底层机制的冲突视角？
- [ ] 已合并外部视角与内部视角，得出可判对错的单一判断而非和稀泥？
- [ ] 已在事前写下至少 2 条「什么迹象会让我改向」的信号？
- [ ] 已将推理与改向信号连同日期存档，便于挑错与复盘？

## 📖 练习手册

1. **绿镜片体检**：挑出你最近 3 个工作或生活判断，检查背后是否反复出现同一句「大想法」，为该想法写出 2 个最强反例（对照 R3、R8）。
2. **三手辩证**：选一个当下有争议的话题，强制写出「一方面……另一方面……第三方面……」，最后收敛为一个明确百分比（对照 R9）。
3. **脑袋里的群众**：拿一条你已经下了结论的判断，认真假设它是错的、列出 3 个出错路径，再重新估一次并与原判对比（对照 R6）。
4. **事前改向卡**：给本周最重要的一个判断，为正反两方各写 2 条「出现就会推向对面」的可观察迹象，贴在备忘录里（对照 R10）。

## 🚫 反例黑名单（不要做的事）

1. **用「我经验丰富，一眼看穿」压死所有异见**：典型刺猬表现；原书数据显示在最熟领域刺猬准确度反而可能下滑（R2、R3）。
2. **嘴上喊「我保持开放」却从不写事前改向信号**：没有 R10 的事前改向清单，事后极易自我合理化。
3. **把同源观点的重复包装成「多视角」**：同一阵营换三个人说仍是同一副镜片（R4）。
4. **把合成做成两边不得罪的折中拖延**：含混说「都有道理」等于没做合成（R9）。
5. **只收集支持原立场的资料**：信息越多只会越自信，不会更准确（R3）。
6. **把「说话底气足、非常自信」当准确度的裁判**：自信与准确仅弱相关，不可替代多视角校验。
7. **在就医、自伤或心理危机语境中做多视角辩论**：立即停止并转向专业帮助。

## 灰色地带

- **证据确实一边倒的主流常识**：狐狸不是杠精；当所有独立证据均指向同一边时，合成结论理应高度偏向该边，关键在于区分「充分共识」与「绿镜片偏见」。
- **客观条件受限，用户确实只掌握单一信源**：在步骤 2 优先补充独立来源；若短期内无法获取，明确标注「当前证据基础薄弱、存在单一视角风险」，绝不硬编假反对意见。
- **团队讨论一边倒且管理者排斥公开反对**：引入异见需注意方式，可先私下请成员准备反方论据，再以「事前改向信号」的中性提问方式带入会议。
- **「和稀泥」与「诚实的不可判定」的界线**：和稀泥是回避立场；诚实的不可判定能清晰指出「哪两股力量势均力敌」以及「出现哪条新信息即可打破平衡」。
