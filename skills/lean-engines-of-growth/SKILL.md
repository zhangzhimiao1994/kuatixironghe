---
name: lean-engines-of-growth
description: 诊断增长引擎与增长停滞。当用户说“用户总数在涨但增长曲线变平”“该投广告还是先修留存”“留存/流失、病毒系数、LTV/CAC 该怎么看”“怎么判断接近产品市场契合”“增长会不会耗尽”时使用。用粘性、病毒、付费三种引擎，一次只选一个，按公式算核心指标并看多周期趋势；只做机制诊断和下一步验证，融资、估值、定价拍板交给专业人士。要设计验证实验走 lean-experiment-as-product，要定 MVP 走 lean-minimum-viable-product，要定转向走 lean-pivot-or-persevere，反复故障查根因走 lean-five-whys。
input_schema:
  required: [growth_situation, current_metrics, business_type]
  optional: [churn_rate, viral_coefficient, ltv_cpa, growth_goal]
output_schema:
  primary: {engine_diagnosis: string, core_metric: string, next_focus: string}
  secondary: [pmf_signal, engine_exhaustion_plan, cautions]
---

# 增长引擎：用粘性 / 病毒 / 付费三种机制诊断增长为什么卡住

**来源**：《The Lean Startup》Chapter 10, GROW（Part Three: ACCELERATE）｜证据等级：firsthand ｜全表速查与工作纸：[references/lean-engines-of-growth.md](references/lean-engines-of-growth.md)

R 节 12 条为英文原文直引，均按“只留拉丁字母与数字、忽略大小写/空白/标点”的规则回核 `sources/lean-startup.txt`。

## 触发条件

**应该触发**：
- “我们早期增长不错，现在用户总数还在涨，但曲线变平了，该投广告还是改进产品？”
- “三个月留存只有两成，广告越投越亏，先修产品还是继续买量？”
- “留存、流失、复合增长率、病毒系数、LTV/CPA 到底怎么算、看哪个？”
- “病毒系数 0.9 了，能不能说我们已经拿到产品市场契合？”
- “增长引擎会不会停？怎么提前准备下一条增长曲线？”

**不应触发 / 路由**：
- 还没做出可测的最小产品，要定做什么、怎么验证 → `lean-minimum-viable-product`。
- 已有较完整的实验证据，问“坚持当前方向还是换方向” → `lean-pivot-or-persevere`。
- 同一个故障/投诉反复出现，要查根因 → `lean-five-whys`。
- 要算融资估值、拿指标证明模式“稳了”、定投资条款 → 只给机制诊断，决策交专业人士。

## R：原文锚点

1. "The engine of growth is the mechanism that startups use to achieve sustainable growth."（Chapter 10, GROW）
2. "Sustainable growth is characterized by one simple rule: New customers come from the actions of past customers."（Chapter 10, GROW）
3. "if the rate of new customer acquisition exceeds the churn rate, the product will grow."（Chapter 10, GROW — The Sticky Engine of Growth）
4. "The churn rate is defined as the fraction of customers in any period who fail to remain engaged with the company’s product."（Chapter 10, GROW — The Sticky Engine of Growth）
5. "The speed of growth is determined by what I call the rate of compounding, which is simply the natural growth rate minus the churn rate."（Chapter 10, GROW — The Sticky Engine of Growth）
6. "The viral coefficient measures how many new customers will use a product as a consequence of each new customer who signs up."（Chapter 10, GROW — The Viral Engine of Growth）
7. "A startup with a viral coefficient of 0.9 or more is on the verge of success."（Chapter 10, GROW — ENGINES OF GROWTH DETERMINE PRODUCT/MARKET FIT）
8. "In this example, if the product has an LTV that is greater than $2, the product will grow."（Chapter 10, GROW — The Paid Engine of Growth）
9. "The margin between the LTV and the CPA determines how fast the paid engine of growth will turn (this is called the marginal profit)."（Chapter 10, GROW — The Paid Engine of Growth）
10. "in my experience, successful startups usually focus on just one engine of growth, specializing in everything that is required to make it work."（Chapter 10, GROW — A Technical Caveat）
11. "the ability to grow in the long term by using the paid engine requires a differentiated ability to monetize a certain set of customers."（Chapter 10, GROW — The Paid Engine of Growth）
12. "every engine of growth eventually runs out of gas."（Chapter 10, GROW — WHEN ENGINES RUN OUT）

## I：核心解释

1. **先问增量的来源**：增长引擎是把一次性冲量与可持续增长分开的机制（R1）。书里的判据是“新客户来自老客户的行为”，不是“总用户数在涨”（R2）。
2. **三种引擎，一个主表**：粘性看流失，病毒看每个新客带来多少新客，付费看 LTV 与 CPA 的差（R3、R6、R8–R9）。它们都是反馈回路；同时挂三个仪表盘会让操作口径混乱，书里明确一次只聚焦一个引擎（R10）。
3. **粘性引擎**：期内新增客户率 > 流失率，产品才会增长；自然增长率减流失率等于复合增长率（R3–R5）。早期客户多不等于安全：新增与流失几乎相等时，复合增长率可以接近零。书里的例子是 61% 留存、39% 新客增长，几乎完全抵消。
4. **病毒引擎**：病毒系数 k = 每个新客带来的平均新客数（R6）。k > 1 才会指数增长；k < 1 的传播链会逐步衰减。书里说 k ≥ 0.9 “verge of success”，这是接近成功的诊断信号，不是成功保证，更不是融资证明（R7）。
5. **付费引擎**：只要 LTV > CPA，付费就能推动增长；差额（边际利润）决定转速（R8–R9）。长期获客成本会被竞争抬高，所以光靠买量不够，还要有差异化的变现能力（R11）。LTV 要用实际收入减可变成本，不能拿预测收入或融资款撑出来。
6. **产品市场契合看引擎指标的方向**：把每个 Build–Measure–Learn 循环的引擎指标拿来看是否朝目标移动；不要用总注册数、总营收这类总账替代。书里的 0.9 是病毒引擎的一个示例门槛，不是通用及格线。
7. **引擎终会耗尽**：每个引擎绑着一批客户、习惯和渠道；这批人会用尽（R12）。一边优化当前引擎，一边预留小实验孵化下一条增长源；等增长停了才找就晚了。

## A1：来源应用 — 书里的具体做法

- **两种完全不同的业务，同一种卡点**：收藏品交易市场和面向大企业的数据库软件，都已有早期客户和收入，增长却同时变平。先别按行业猜，直接建模各自的引擎。
- **粘性引擎的算账**：一家粘性业务以 61% 留存、39% 新客增长做模型，复合增长率只有 0.02%；PointCast 的新客获取也强（每期约 39%），但被等量流失抵消。结论不是“再多买量”，而是先让现有用户更投入。
- **病毒引擎的嵌入**：Hotmail 在每封邮件底部加一句 “P.S. Get your free e-mail at Hotmail” 和可点击链接，把传播变成正常使用的副产物；Tupperware 则把客户变成聚会代理。传播必须嵌入使用本身，不能只靠号召用户“帮忙拉人”。
- **付费引擎的算例**：广告花 $100 带来 50 个新客，CPA = $2；若 LTV > $2，付费引擎就推动增长，差额决定转速。IMVU 曾以为用户可以跨即时通讯网络病毒式传播，客户不买账，后来被迫做增长引擎转向。
- **技术上的例外**：一个产品理论上可以同时有多个引擎；书的经验仍是先彻底做好一个，再考虑转向另一个（R10）。
- **引擎耗尽**：书里提醒，每个引擎都依赖特定客户群与渠道，早晚会用尽；当前引擎跑得动时就要试下一条曲线。

## A2：典型触发场景

| 用户的具体场景 | 先判到哪 | 第一步 | 容易走偏 |
|---|---|---|---|
| 新增在涨、三个月留存只有两成、广告越投越亏 | 先查粘性引擎 | 算期内 churn 与自然增长；若二者接近相等，先修留存，暂停加量投放 | 只看注册总数或首日激活率，继续买量 |
| 病毒系数 0.9，投资人来问“稳了吗、能不能投放” | 病毒引擎 | 说清 0.9 只是接近成功的诊断信号；给 3 个周期趋势与 k 的拆解（邀请数 × 转化率） | 把 0.9 当保证，或替用户答“模式稳了” |
| LTV/CAC 看起来很高，利润没涨 | 付费引擎 | 用实际收入减可变成本重算 LTV；CPA 用真实获客支出，不看 blended 数 | 用预测 LTV、把融资当收入、只看一个渠道的最好值 |
| 团队同时盯留存、病毒、付费三套表 | 选引擎 | 按最近 90 天新增客户的主要来源选一个主引擎，其余只留观察项 | 为“全面”而铺设三套仪表盘 |
| 增长一直顺，突然一个月停滞 | 引擎耗尽检查 | 按客户群/渠道拆增长来源，看 CPA、流失、传播是否同时恶化 | 以为再加大投放就能解决结构性问题 |
| 要“拿这些数字去融资、证明值得投” | 机制诊断 | 给指标、趋势、假设与待验证项；融资/估值判断转专业人士 | 把诊断指标包装成投资结论 |

## E：执行步骤

**首轮先复述再动手**：用用户给的产品、数字和时间段起头（如“三个月留存 20%、获客靠投放，总新增在涨但越投越亏”）；其余缺项标 `[待确认]`，不替用户编数。完整计算速查与工作纸见 [references/lean-engines-of-growth.md](references/lean-engines-of-growth.md)。

1. **复述处境并区分可持续增长与一次性冲量**　输入：用户原话、`growth_situation`、`business_type`、`current_metrics` → 输出：2–3 句处境复述 + 判定（`可持续增长问题 / 一次性冲量 / 信息不足`）+ 统一统计周期。
   - 按 R1–R2 核对新客户是否来自老客户行为，剥离单次促销、公关、融资等一次性冲量；若缺关键数据，只问 1 个最影响判断的问题（最近 3 期的期初客户/新增/流失）。
   - 🛑 **STOP**：用户要求融资估值、投资条款或财务预测背书 → 停止给确定性结论，只交机制诊断与待验证项，交投资/财务专业人士。

2. **按新增来源一次只选一个主引擎**　输入：业务类型、最近 90 天（或 3 个销售周期）新增客户来源 → 输出：`engine_diagnosis`（`主引擎=___；证据=___；暂不追=___`），只留一张主仪表盘（R10）。
   - 主要靠留存与复购 → 粘性（R3–R5）；主要靠老用户邀请/使用自带曝光 → 病毒（R6–R7）；主要靠付费买量 → 付费（R8–R9、R11）。证据混杂时选贡献新增最多的标“暂定”，设 2 周期后复核。
   - 🔴 **CHECKPOINT**：复述是否含具体数字与业务类型？主引擎是否基于“最近新增来源”事实而非“我们是 SaaS 所以做粘性”？不满足则退回重选。

3. **按引擎公式核算核心指标**　输入：期初客户、期内新增/流失、邀请与转化、实际收入/可变成本、真实获客支出 → 输出：`core_metric`（`名称 = 分子 ÷ 分母 = 数值（周期：__）` + 3 周期同口径表，缺项标 `[待确认]`）。
   - 粘性：`churn = 期内流失 ÷ 期初客户`，`自然增长 = 期内新增 ÷ 期初客户`，`compounding = 自然增长 − churn`（R3–R5）；病毒：`k = 每新客邀请数 × 邀请转化率`（R6）；付费：`LTV = 实际累计收入 − 可变成本`，`CPA = 获客支出 ÷ 新客`，`边际利润 = LTV − CPA`（R8–R9）。详细算例见 [references/lean-engines-of-growth.md](references/lean-engines-of-growth.md)。
   - 🔴 **CHECKPOINT**：指标是否写清分子、分母、数值与统一周期？若只有“总用户数/总营收”虚荣总账，停止下结论，先拆期初/新增/流失或成本口径。

4. **判读多周期趋势与到 PMF 的距离**　输入：步骤 3 至少 2–3 个可比周期/同期群指标 → 输出：`pmf_signal`（`趋势 = __ → __ → __；判定 = 改善/持平/恶化/数据不足；离门槛还差 __`）。
   - 粘性看 compounding 是否 > 0 且上升；病毒看 k 是否向 1 逼近（R7 中 k ≥ 0.9 仅为接近成功的示例信号，非保证）；付费看边际利润是否为正且扩大（R8–R9）。单期或小样本一律标“数据不足”。

5. **锁定单一杠杆并制定可验证动作**　输入：主引擎、指标短板、可用资源与时间 → 输出：`next_focus`（`本轮只改 __；负责人=__；截止=__；成功阈值=__；失败阈值=__；护栏=__`）。
   - 粘性优先修留存/激活，暂停加投放；病毒去邀请摩擦或改使用内传播；付费先提变现/降 CPA（R11），LTV ≤ CPA 时严禁加大买量。
   - 🔴 **CHECKPOINT**：本轮是否严格限制为“1 个主引擎 + 1 个主要杠杆”且附带负责人、截止日、成功/失败阈值？同时改留存、投放与定价即退回缩减。

6. **预判引擎耗尽并排期第二引擎小实验**　输入：目标客群/渠道剩余空间、CPA/留存/k 趋势、团队时间预算 → 输出：`engine_exhaustion_plan`（`耗尽信号=__；第二引擎小实验=__；开始日/复盘日=__；保留/暂停条件=__`）。
   - 依据 R12，所有引擎终会耗尽；在主引擎仍能造血时预留小实验孵化下一条增长源，设定月度复查。
   - 🛑 **STOP**：若出现现金流断裂、发薪困难或债务违约风险 → 立即停止增长实验，转财务/法律专业人士。

**可直接填的增长诊断卡**

```text
处境：__｜业务类型：__｜统计周期：__ 至 __
主引擎：□ 粘性 □ 病毒 □ 付费（其余两项仅观察）｜证据（新增来源）：__
核心指标：__ = __ ÷ __ = __｜前 3 期：__ → __ → __
PMF 信号：__（改善/持平/恶化/数据不足；缺项：__）
本轮唯一杠杆：__｜负责人：__｜截止：__｜成功阈值：__｜失败阈值：__｜护栏：__
引擎耗尽信号：__｜第二引擎小实验：__｜复查日：__
```

**可行动指标面板（算例与判读）**

| 引擎 | 核心指标与公式 | 算例（补充示意） | 判读规则 | 频率 |
|---|---|---|---|---|
| 粘性 | `churn = 流失÷期初`；`compounding = 自然增长 − churn` | 期初 1,000，新增 120，流失 110 → churn 11%、compounding 1% | 连续 2–3 期 compounding ≤ 0 或新增≈流失 → 先修留存，停加投放 | 每周期按同期群 |
| 病毒 | `k = 每新客平均邀请数 × 邀请转化率` | 1,000 新客发 600 邀请，50% 转化 → `k = 0.3` | `k < 1` 衰减；持续向 1 逼近才算改善；`k ≥ 0.9` 仅为示例信号（R7） | 每周期拆两项 |
| 付费 | `LTV = 实际累计收入 − 可变成本`；`边际利润 = LTV − CPA` | 花 \$100 获 50 新客 → `CPA=\$2`；`LTV=\$2.5` → 边际利润 `\$0.5` | `LTV ≤ CPA` 时加投放扩大亏损；按渠道/同期群看 3 期趋势 | 每周期按渠道 |

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把总量上涨当增长 | “注册总数/总营收都在涨”，说不清留存与新增来源 | 回步骤 3 按同期群拆期初/新增/流失（R2–R5）；不可拆则先建最小同期群表 |
| 三套仪表盘一起追 | 同时盯留存、k、LTV/CPA，动作互相打架 | 按 R10 收敛为“一主两观察”，只给主引擎设本轮动作 |
| 把 `k = 0.9` 当成功保证 | “都 0.9 了，模式稳了，可以大力投放” | 按 R7 说明仅为接近成功的示例信号，补 3 期趋势与邀请拆解；融资背书交专业人士 |
| LTV 用预测或把融资当收入 | LTV 越算越高，现金流却越来越紧 | 按实际收入减可变成本重算 LTV、按分渠道真实支出算 CPA（R8–R9）；`LTV ≤ CPA` 停加投放 |
| 粘性卡住却继续买量 | 新增与流失几乎抵消，仍加大广告投放 | 按 R3–R5 先修留存/激活并停加投放；修不动则转 `lean-pivot-or-persevere` |
| 忽视引擎耗尽 | 长期顺风后突然停滞，仍强压旧渠道 | 按 R12 检查客群与渠道见顶信号，立刻立项第二引擎小实验 |

**如果 X 失败 → Y**：
- **如果缺少同口径分期数据** → 标明 `[待确认]` 与“数据不足”，只给最小同期群采集表与 1 个最关键追问，绝不编造周期数字。
- **如果用户要求融资估值、投资条款或“模式稳了”背书** → 停止给出确定性商业/财务承诺，只交付机制诊断、假设清单与待验证项，决策交财务/投资专业人士。
- **如果用户实际问题属于未做 MVP、要判转向或反复故障查根因** → 不硬套增长引擎，直接路由至 `lean-minimum-viable-product`、`lean-pivot-or-persevere` 或 `lean-five-whys`。
- **如果引文或书中数据核验未命中** → 以 `sources/lean-startup.txt` 原文和 [references/lean-engines-of-growth.md](references/lean-engines-of-growth.md) 为准，删改未核内容，不凭记忆补造。
- **如果企业已面临现金流断裂、发薪困难或债务违约** → 立即触发安全分流，停止增长实验，优先交财务/法律专业人士处理。

**边界规则**：
1. 本 skill 只做增长机制诊断、指标计算与下一步验证设计；不替用户做投资、融资、估值、定价或裁员决定。
2. 指标用于判断方向与进步幅度，不是成功保证；0.9、`LTV > CPA` 等判据均依赖前提与多周期样本。
3. 缺失数据只给计算模板与缺口清单，不编造周期数字。

**自查清单**：
- [ ] 已剥离一次性冲量，并用最近新增来源事实选定唯一主引擎（R1–R2、R10）？
- [ ] 核心指标写清分子、分母、数值与统一周期，无虚荣总账替代（R3–R9）？
- [ ] 至少看 2–3 个可比周期趋势，未用单点数值宣布 PMF？
- [ ] 本轮只锁定 1 个主引擎的 1 个杠杆，且含负责人、截止日、成功/失败阈值？
- [ ] 已列出引擎耗尽预警与第二引擎小实验，且守住非融资/非财务拍板边界（R12）？

## 📖 练习手册

1. **引擎归类**：任选 5 家公司（订阅 SaaS、社交产品、电商、线下连锁、免费工具），写出各自的主引擎、一个核心指标和“为什么不是另一个引擎”，练习按增量来源选引擎。
2. **算一遍复合增长**：用期初 1,000、新增 120、流失 110，算出 churn、自然增长率、compounding；再改成新增 110、流失 120，看结论如何翻转。
3. **卡点算例**：按书里的 PointCast 线索——每期新增 39%、同量流失——解释为什么总新增很好，复合增长率却几乎为零；写出本轮唯一要动的杠杆。
4. **付费引擎体检**：广告 \$100 带来 50 个新客、LTV = \$2.5；分别算 CPA、边际利润，并写出 LTV 跌破 \$2 时的止损动作。
5. **耗尽预警**：为你的业务列 3 个引擎耗尽信号，把其中一个做成 2 周内可开始的小实验（不占当前主引擎的主要资源）。

## 🚫 反例黑名单（不要做的事）

1. **拿“总用户数/总营收在涨”证明增长健康**：掩盖流失与新增相互抵消（R3–R5），必须改按同期群算 churn 与 compounding。
2. **把 `k = 0.9` 当成“模式稳了”去加码投放或融资**：R7 明确它只是接近成功的诊断信号，不是保证；必须看 3 期趋势并拆邀请数与转化率。
3. **同时铺三套引擎仪表盘一起优化**：操作口径混杂、动作互相打架（R10），必须收敛为“一主两观察”。
4. **用三年预测 LTV 或融资款美化付费引擎**：R8–R9 的边际利润前提失效，必须改用实际累计收入减可变成本与分渠道真实 CPA。
5. **忽视引擎耗尽、死磕见顶渠道**：所有引擎终会耗尽（R12），必须在主引擎仍造血时预留小实验孵化第二引擎。
6. **凭单月好看数据就宣布 PMF 或做大额投放决策**：单周期小样本无法证明持续方向，必须补齐多周期同口径趋势。
7. **把一次性大促/公关冲量算成增长引擎**：一次性冲量不满足“新客来自老客行为”（R1–R2），必须剥离后再看真实引擎。

## 灰色地带

- **业务天然有两个引擎**：书里承认技术上可并存，实操上仍先聚焦一个到彻底（R10）；另一引擎仅作观察指标，不同时主导本周动作。
- **早期数据不足、没有稳定同期群**：先建最小可测周期表并标“低置信度”；可看领先行为（如留存意向、邀请行为），但不得冒充 PMF 结论。
- **病毒产品暂时不收钱**：病毒系数与价值假设是两笔账；k 接近 1 不等于客户认可付费价值，收费验证转 `lean-experiment-as-product`。
- **混合渠道（blended）口径**：先把自然流量、邀请、付费来源拆开；混合 CAC 会掩盖单个渠道恶化。
- **长回收期的付费引擎**：`LTV > CPA` 仍可能现金流吃紧；本 skill 只给单位经济诊断，现金流与融资安排交财务专业人士。
- **B2B 长销售周期**：按签约周期/队列统计指标，不用单周线索数下结论；若用户坚持要融资/经营拍板，只交指标、假设与验证清单，决策权交还用户与专业人士。
