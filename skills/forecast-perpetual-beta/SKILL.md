---
name: forecast-perpetual-beta
description: 持续精进——把自己当作「永久测试版」（perpetual beta）：通过「试—败—分析—调整—再试」循环、带清晰及时反馈的刻意练习、成长型思维与长期毅力（grit），把判断力练成可增长的技能。当用户说「我天生就不擅长做判断」「练了很久怎么没进步」「怎么从错误里真的学到东西」「考砸后想放弃」「判断力该怎么系统练」时触发；不承诺速成、不替代医疗/危机支持、不做投资/法律担保。
input_schema:
  required: [skill_or_domain, current_practice, feedback_state]
  optional: [past_mistakes, mindset_signal, time_budget]
output_schema:
  primary:
    practice_loop: string
    feedback_design: string
    mindset_reframe: string
  secondary: [analysis_notes, adjustment_plan, persistence_plan]
---

# 永久测试版：试—败—分析—调整—再试

**来源**：`sources/superforecasting.txt`（《Superforecasting》Ch.8 Perpetual Beta / Appendix Ten Commandments #10）｜证据等级：firsthand（原书原话）/ inference（实操推演，须标注）｜速查表与工作纸：[references/forecast-perpetual-beta.md](references/forecast-perpetual-beta.md)

## 触发条件

**应该触发**：
- 用户说「我天生就不是做判断的料」「我就是没天分」，把判断力当成固定属性。
- 用户练了很久却看不到进步，怀疑自己不行或不知卡在哪一环。
- 用户做错多次却感觉什么也没学到，想知道如何真正从错误与成功里提取教训。
- 用户想把判断力/预判力当一门长期技能系统训练，需要设计反馈与节奏。
- 用户因阶段性挫败或分数下滑而想半途放弃。

**不应触发**：
- 只需对单条已有预测按新消息更新概率或做单题事后复盘 → 转 `forecast-update-postmortem`。
- 命题本身含糊、缺截止日或判定规则 → 先转 `forecast-calibrate-claim`。
- 从零估算单道题的概率 → 转 `forecast-fermi-baserate`。
- 给一批预测核算 Brier 分数、比较谁更准 → 转 `forecast-keep-score`。
- 纯事实查询、算术题或就医/情绪危机语境 → 直接处理或转向专业支持。

## R：原文锚点

1. "The psychologist Carol Dweck would say Simpson has a 'growth mindset,' which Dweck defines as believing that your abilities are largely the product of effort—that you can 'grow' to the extent that you are willing to work hard and learn."（《Superforecasting》Ch.8, Perpetual Beta, p.174）
2. "For Keynes, failure was an opportunity to learn—to identify mistakes, spot new alternatives, and try again."（《Superforecasting》Ch.8, Perpetual Beta, p.177）
3. "Try, fail, analyze, adjust, try again: Keynes cycled through those steps ceaselessly."（《Superforecasting》Ch.8, Perpetual Beta, p.178）
4. "But not all practice improves skill. It needs to be informed practice."（《Superforecasting》Ch.8, Perpetual Beta, p.180）
5. "Effective practice also needs to be accompanied by clear and timely feedback."（《Superforecasting》Ch.8, Perpetual Beta, p.180）
6. "To learn from failure, we must know when we fail."（《Superforecasting》Ch.8, Perpetual Beta, p.181）
7. "They are like basketball players doing free throws in the dark."（《Superforecasting》Ch.8, Perpetual Beta, p.184）
8. "In effect, Beugoms prepares for the postmortem from the moment the tournament question is announced."（《Superforecasting》Ch.8, Perpetual Beta, p.186）
9. "Grit is passionate perseverance of long-term goals, even in the face of frustration and failure. Married with a growth mindset, it is a potent force for personal progress."（《Superforecasting》Ch.8, Perpetual Beta, p.188）
10. "Superforecasters are perpetual beta."（《Superforecasting》Ch.8, Perpetual Beta, p.190）
11. "The strongest predictor of rising into the ranks of superforecasters is perpetual beta, the degree to which one is committed to belief updating and self-improvement. It is roughly three times as powerful a predictor as its closest rival, intelligence."（《Superforecasting》Ch.8, Perpetual Beta, p.192）
12. "Like all other known forms of expertise, superforecasting is the product of deep, deliberative practice."（《Superforecasting》Appendix, Ten Commandments #10, p.284）

## I：核心解释

1. **提升引擎是五步闭环**：试 → 败 → 分析 → 调整 → 再试（R2、R3）；读再多预测理论也替代不了真刀真枪做判断。
2. **盲练不提分，必须是有信息的练习加清晰反馈**：练习需知错在哪、防什么（R4），更必须配清晰、及时的对错反馈（R5、R6）；没有清晰反馈的练习就像「在黑暗中投罚球」，经验越多反而越过度自信（R7）。
3. **从开题那一刻就为复盘留痕**：事前写清推理与假设（R8），不仅复盘失败，也复盘成功（排查运气与互相抵消的错误）。
4. **成长型思维与毅力（grit）双轮驱动**：相信能力靠努力长出来（R1），并用长期热情坚持扛过预测周期长、运气波动大的挫败（R9）。
5. **永久测试版是最强预测因子**：持续更新信念、自我改进的投入度，其预测升入超级预测者行列的威力约是智力的三倍（R10、R11），本质是深度的刻意练习（R12）。

## A1：来源应用

- **原书五大修炼范例**（完整对照表与长期练习设计表见 [references/forecast-perpetual-beta.md](references/forecast-perpetual-beta.md) §1~§2）：
  1. **Mary Simpson（成长型思维）**：2007 年金融危机亏掉储蓄后，不归咎运气或天分，加入赛事练成超级预测者。
  2. **Keynes（始终如一地不一致）**：毫不避讳推翻自己，把每次失误当成识别盲区与开启新循环的起点（R2、R3）。
  3. **警察测谎 vs 气象员/桥牌手**：前者缺清晰反馈，经验越老越盲目自信；后者每轮立见对错，校准极佳（R5、R7）。
  4. **Jean-Pierre Beugoms（开题即备复盘）**：为防事后忘记当初推理，下判断时即详写理由（R8）。
  5. **校准不自动跨域迁移**：桥牌校准好不代表政治预测准，想练哪一类判断，必须反复做那一类带反馈的真实预测。

## A2：典型触发场景

1. 「我天生就不是做判断的料，怎么练也没用吧？」（固定型思维重述）
2. 「我练了半年判断力，怎么感觉一点没长进？」（排查是否「在黑暗中投罚球」）
3. 「做错过好几回，可好像什么也没学到。」（补齐分析→具体调整动作）
4. 「不想看书，每天多猜几次自然就会变准对吧？」（纠正盲练误区）
5. 「最近连着预测失手，分数很难看，想放弃了。」（长期 grit 与节奏重整）

## E：执行步骤

**输入→输出表**：

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 锁定真实练习任务（TRY） | 目标领域 + 当前练法 | 一条立即执行的同类真实判断任务（拒绝只读书） |
| 2 给反馈装上「灯」（FAIL） | 当前反馈状态 | 清晰、及时、不可抵赖的记录与对错核验规则 |
| 3 错对双向归因（ANALYZE） | 过往失误或到期记录 | 推理漏洞 vs 运气成分拆解 + 防止学太少/学太多 |
| 4 落成具体改动再试（ADJUST） | 步骤 3 归因结论 | 1~2 条可检验的动作改动 + 立刻开启下一轮练习 |
| 5 搭建永久测试版节奏（BETA） | 心态信号 + 时间预算 | 能力重述句 + 可持续的长期练习与复盘周期表 |

1. **锁定真实练习任务（TRY）**　输入：`skill_or_domain`、`current_practice` → 输出：一条同领域、可检验的真实判断练习任务（`practice_loop` 起点）。
   - 确认练习对象与目标领域一致（校准不自动跨域迁移），把「看资料/凭感觉」改成写下一条带概率和日期的真实判断（对照 R3、R12）。
   - 🔴 **CHECKPOINT**：用户只打算多看书、刷新闻，或想靠盲猜堆次数而不学方法 → 停在此步，引用 R4、R12 说明读书替代不了实践、盲练不提分，先定下 1 条真实判断 + 1 个方法焦点（如外部基准率）再往下走。
2. **给反馈装上「灯」（FAIL）**　输入：`feedback_state` → 输出：`feedback_design`（记录格式 + 核验时点 + 留痕要求）。
   - 强制每条练习记录包含「事件 + 截止日 + 数字概率 + 当时推理（Beugoms 留痕法，对照 R8）」，缩短反馈周期，杜绝含糊措辞（对照 R5、R6、R7）。
   - 🔴 **CHECKPOINT**：用户现有练习全停在「也许/大概率/先看看」，到期根本判不出对错 → 停下并判定为「黑暗中投罚球」（R7），先转 `forecast-calibrate-claim` 把命题钉死。
3. **错对双向归因（ANALYZE）**　输入：`past_mistakes` 或到期记录 → 输出：`analysis_notes`（推理缺陷 vs 运气占比）。
   - 失败时不自我辩护，成功时同样复盘（对照 Devyn 案例：查是否只是走运或两个错误互相抵消）。
   - 防止两头偏差：既不学太少（无视核心假设漏洞），也不学太多（把小概率意外当成全盘方法错误）。
4. **落成具体改动再试（ADJUST & TRY AGAIN）**　输入：步骤 3 归因 → 输出：`adjustment_plan`（具体改动 + 下一轮新题）。
   - 把教训翻译成可核查的行为改动（例如「下轮估工期前先查过去 5 个项目实际耗时」），完成后立即回到步骤 1 开启新一轮循环（对照 R2、R3、R4）。
   - 🔴 **CHECKPOINT**：用户写出的改进停留在空洞口号（「下次更细心」「多思考」）→ 停下打回，要求改写成下一次做题时能打勾验收的具体动作。
5. **搭建永久测试版节奏（PERPETUAL BETA）**　输入：`mindset_signal`、`time_budget` → 输出：`mindset_reframe` + `persistence_plan`（填写 [references/forecast-perpetual-beta.md](references/forecast-perpetual-beta.md) §3 工作纸）。
   - 把「我天生不行」重述为「我还没在清晰反馈下练够」（对照 R1）；规划可持续的周/月复盘节奏，正视预测周期长与运气波动，用 grit 扛过低谷（对照 R9、R10、R11）。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 黑暗中投罚球 | 判断全是模糊词、从不留原话也不核对到期结果 | 🛑 停在步骤 2；引用 R5、R7，先装清晰反馈的灯（命题钉死 + 留痕） |
| 盲练堆量不学方法 | 「我每天乱猜 20 次自然就变准了」 | 🛑 引用 R4、R12；无信息练习只会喂大过度自信，必须配方法焦点与归因 |
| 固定型思维提前认输 | 「连错三次，证明我天生没这根筋」 | 🛑 引用 R1、R11 重述能力观；把目标缩成「下一轮只改一个具体动作」 |
| 只复盘失败不复盘成功 | 蒙对了就沾沾自喜，从不检查逻辑漏洞 | 🛑 退回步骤 3；强制抽查近期成功案例里的运气成分与抵消性错误 |
| 改进停在口号层 | 「下次我要更谨慎、多看点资料」 | 🛑 退回步骤 4；改为可打勾的硬动作（具体查什么、何时查） |
| 身心危机中强行自我打磨 | 明显处于疾病、抑郁或情绪崩溃却硬要「试错精进」 | 🛑 立即放下练习框架，不做诊断，优先关怀并转向专业医疗/心理资源 |

**如果 X 失败 → Y**：
- 如果用户练习题缺乏明确事件与截止日 → 停在步骤 2，分流至 `forecast-calibrate-claim`。
- 如果用户只需对单条到期预测做具体更新或复盘 → 分流至 `forecast-update-postmortem`。
- 如果用户需要核算大批预测的 Brier 分数与校准曲线 → 分流至 `forecast-keep-score`。
- 如果引文核验发现与 `sources/superforecasting.txt` 不一致 → 按原书逐字更正或删除，严禁凭记忆编造。
- 如果涉及就医、病情、自伤或心理危机 → 触发安全分流，停止训练设计，转向专业帮助。

**边界规则**：
1. 工具只帮助搭建刻意练习闭环与反馈机制，不承诺短期速成，进步以长期可核对记录为准。
2. 遇到「练了没进步」，先排查反馈清晰度与领域匹配度，再谈个人瓶颈（R5、R7）。
3. 不提供投资、医疗、法律方面的专业指导或结果保证。
4. 毅力（grit）服务于值得坚持的长期目标，若发现方向本身错误，必须回到步骤 3~4 修正目标而非盲目死磕。

**自查清单**：
- [ ] 当前练习的是同领域的真实可检验判断，而不是只读理论或泛泛猜测？
- [ ] 每条判断都装了反馈的「灯」（事件/截止日/数字概率/事前推理留痕）？
- [ ] 既复盘了失败，也抽查了成功案例中的运气成分？
- [ ] 本轮产出至少 1 条可打勾验收的具体改动，而非「下次更仔细」类口号？
- [ ] 已拆掉固定型思维标签，并排好了可持续的周/月复盘节奏？

## 📖 练习手册

1. **装灯首练**：选一个你本周关心的现实问题，按「事件 + 截止日 + 数字概率 + 3 句推理留痕」存档，到期核对对错（对照 R5、R8）。
2. **一轮完整微循环**：翻出最近一次判断失误，写出「哪条假设出错 → 下次改哪个具体动作」，改完立刻做一条新判断验证（对照 R3、R4）。
3. **成功拆运气**：挑一件你最近猜对的事，强行找出 2 个「其实差点就反过来、这次有运气成分」的环节。
4. **反馈体检表**：列出你最常做判断的 3 个领域，分别评估「多久能知道对错、对错有多清晰」，把最暗的那一盏灯先修亮（对照 R7）。

## 🚫 反例黑名单（不要做的事）

1. **用「我天生不擅长」给放弃找借口**：落入固定型思维，直接掐断能力成长路径（R1）。
2. **只做判断、从不核对结果或留原话**：等于在黑暗中投罚球，经验越多反而越过度自信（R5、R7）。
3. **把「读完预测书」等同于「会预测」**：理论无法替代带反馈的真实操练（R3、R12）。
4. **指望在一个领域练出的校准自动迁移到所有领域**：校准高度依赖具体领域反馈，必须同域反复练。
5. **只复盘惨败、从不审视「侥幸猜对」**：放过推理里的致命漏洞与抵消性错误。
6. **把 grit 歪曲成死磕错误目标**：持续投入的是改进循环，发现方向错了要果断调整（R9）。
7. **在就医、自伤或心理危机语境下硬推自我精进**：先照顾人，立刻转专业资源。

## 灰色地带

- **努力了很久还是没进步，如何区分方法问题与天分上限**：先逐项核查 3 件事——反馈是否清晰及时（R5）、是否真在练同一领域、每次复盘是否落成了具体改动（R4）；原书数据表明「永久测试版」投入度的预测力约为智力的 3 倍（R11），绝大多数停滞都卡在反馈与方法而非天分。
- **运气噪声导致短期分数忽高忽低**：单次对错无法证明进步或退步，切入 `forecast-keep-score` 按批次看 Brier 趋势与校准曲线，而非盯着一两道题情绪起伏。
- **反馈周期天然很长（如一年以上的战略判断）**：无法缩短最终揭晓时间时，用 `forecast-question-cluster` 拆出可短期验证的阶段性小问题，同时严格执行 Beugoms 事前留痕法（R8）对抗事后偏差。
- **用户正处低谷期但非临床危机**：先降低单轮练习负荷（例如每周只做 2 条小判断），保住「不断档」的节奏感，避免因用力过猛彻底弃练（R9）。
