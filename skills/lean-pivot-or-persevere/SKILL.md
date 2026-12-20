---
name: lean-pivot-or-persevere
description: 触发词：该坚持还是换方向、要不要转向、投入这么多舍不得停、实验效果越来越差、会议开成互相打气、转向后怎么落地。用书里的“转向还是坚持”会议与十类转向目录，把“改不改”变成有节奏、有数据、有假设可验的决定；只给决策结构与新假设，不替用户拍板关停、裁员或融资。
input_schema:
  required: [当前策略与进展, 支持继续的证据, 支持改变的证据]
  optional: [最近一次同类决定的时间, 可用的转折选项, 关键资源余量, 团队情绪]
output_schema:
  primary: {转向信号: string, 候选转向类型: string, 会议与判据安排: string}
  secondary: [勇气的障碍, 该守的边界, 下一步]
---

# 转向还是坚持：把“改不改”变成有节奏、有假设可验的决定

**来源**：The Lean Startup（Eric Ries），Part Two STEER，第8章 Pivot (or Persevere)｜全表速查与工作纸：[references/lean-pivot-or-persevere.md](references/lean-pivot-or-persevere.md)｜证据等级：firsthand。R 节 12 条英文句逐字取自 `sources/lean-startup.txt`；未标原文的阈值、样本线与节奏均标“（补充）”。

## 触发条件

**应该触发**：
- “产品做了 8 个月、付费用户只有 30 个，最近两次改版转化率还下降了，该坚持还是换方向？”
- “已经投进去这么多，现在停太可惜了。”
- “实验效果越来越差，总觉得产品开发本该更有产出。”
- “每次讨论方向都变成互相打气、表决心，没人敢说‘是不是走错了’。”
- “如果要转，转成什么？怎么保证不是乱转？”
- “已经成功过一轮了，还要不要转？”

**不应触发**：
- 还没做过任何实验或 MVP，只在纠结“要不要转向” → `lean-minimum-viable-product` / `lean-leap-of-faith-assumptions`。
- 缺的是取数、同期群或可行动指标 → `lean-innovation-accounting`。
- 问的是“怎么把批次缩小、加快反馈” → `lean-small-batches`。
- 问的是增长引擎、留存或病毒系数 → `lean-engines-of-growth`。
- 问“这算不算创业、要不要用创业管理” → `lean-entrepreneurial-management`。
- 要一个“该不该关停/裁员/投资”的裁决 → 本 skill 只给决策结构与专业意见提示，决定权在用户与团队。

## R：原文锚点

**R1.** "That change is called a pivot: a structured course correction designed to test a new fundamental hypothesis about the product, strategy, and engine of growth."（第8章 Pivot (or Persevere)，章首）

**R2.** "There is no way to remove the human element—vision, intuition, judgment—from the practice of entrepreneurship, nor would that be desirable."（第8章 Pivot (or Persevere)，章首）

**R3.** "A pivot is better understood as a new strategic hypothesis that will require a new minimum viable product to test."（第8章 Pivot (or Persevere)，A PIVOT IS A STRATEGIC HYPOTHESIS）

**R4.** "A pivot is a special kind of change designed to test a new fundamental hypothesis about the product, business model, and engine of growth."（第8章 Pivot (or Persevere)，A CATALOG OF PIVOTS）

**R5.** "I recommend that every startup have a regular “pivot or persevere” meeting."（第8章 Pivot (or Persevere)，THE PIVOT OR PERSEVERE MEETING）

**R6.** "In my experience, less than a few weeks between meetings is too often and more than a few months is too infrequent."（第8章 Pivot (or Persevere)，THE PIVOT OR PERSEVERE MEETING）

**R7.** "The product development team must bring a complete report of the results of its product optimization efforts over time (not just the past period) as well as a comparison of how those results stack up against expectations (again, over time)."（第8章 Pivot (or Persevere)，THE PIVOT OR PERSEVERE MEETING）

**R8.** "The business leadership should bring detailed accounts of their conversations with current and potential customers."（第8章 Pivot (or Persevere)，THE PIVOT OR PERSEVERE MEETING）

**R9.** "First, vanity metrics can allow entrepreneurs to form false conclusions and live in their own private reality."（第8章 Pivot (or Persevere)，PIVOTS REQUIRE COURAGE）

**R10.** "Second, when an entrepreneur has an unclear hypothesis, it’s almost impossible to experience complete failure, and without failure there is usually no impetus to embark on the radical change a pivot requires."（第8章 Pivot (or Persevere)，PIVOTS REQUIRE COURAGE）

**R11.** "Third, many entrepreneurs are afraid."（第8章 Pivot (or Persevere)，PIVOTS REQUIRE COURAGE）

**R12.** "The true measure of runway is how many pivots a startup has left: the number of opportunities it has to make a fundamental change to its business strategy."（第8章 Pivot (or Persevere)，STARTUP’S RUNWAY IS THE NUMBER OF PIVOTS IT CAN STILL MAKE）

## I：核心解释

1. **两个可观察信号**：产品实验的效果递减，以及团队普遍觉得“产品开发本该更有产出”。看到这两个症状就该考虑转向，而不是等到资金耗尽（第8章 THE PIVOT OR PERSEVERE MEETING）。
2. **转向是新的根本假设，不是换方向或喊口号**：它是一次结构化航向修正，必须有产品、战略与增长引擎层面的新根本假设（R1、R4）；因此它需要一个新 MVP 来检验（R3），不能只靠“大家更努力”。
3. **没有公式，但不能没有尺**：书里明确说人的因素——愿景、直觉、判断——移不走（R2）。本 skill 在 E 节给的操作阈值（3 个周期、≥30 个可判定用户、4–8 周会议间隔、4–6 周试点）是**补充的默认起点**，用来把争论落到事实上，不是书里的定律；样本或现金状况不同就调。
4. **十类转向目录**（书里的完整目录，第8章 A CATALOG OF PIVOTS）：单点放大（Zoom-in：一个功能变整个产品）、单点缩小（Zoom-out：整个产品降级为大产品的一个功能）、客户细分（Customer Segment：问题对，但客户不是原来那批人）、客户需求（Customer Need：客户对，但问题不是原来那个）、平台（Platform：应用↔平台）、商业架构（Business Architecture：高毛利低量↔低毛利高量）、价值捕获（Value Capture：变现/收入模式）、增长引擎（Engine of Growth：病毒/粘性/付费）、渠道（Channel：交付或销售渠道）、技术（Technology：同一方案换一种技术）。
5. **会议要有节奏、有分工、有外部视角**：预先排期，间隔“几周到几个月”（R5、R6）。产品负责人带跨时间的完整结果及与预期的对比（R7）；业务负责人带与现有及潜在客户的详细对话（R8）；可以加一位不在业务线内的顾问，帮助看见盲点。
6. **该转却不转的三个原因**：毛指标让人活在自己的现实里（R9）；假设不清楚就无法体验“完整失败”，也就没有转向动力（R10）；害怕公开失败（R11）。所以转向流程要同时处理数据口径、假设写法与心理成本。
7. **跑道按“还能转几次”算**：剩余跑道 = 现金 ÷ 月净消耗；但更真实的度量是还剩多少次转向机会（R12）。缩短每一次学习循环，本身就是在延长跑道；削减成本时别先砍掉反馈循环。
8. **成功后仍要继续转**：书里说即便取得初步成功也要继续转向。IMVU 早期成功后忽视了让自己成功的原理，错过客户细分转向——把早期采用者做成功的那套动作，恰恰可能不适合主流客户（第8章 FAILURE TO PIVOT）。

## A1：来源应用 — 书里的具体做法

- **IMVU 的“该转未转”**：公司月收入超过 100 万美元、积累两千万个虚拟形象后，被“你不能跟成功争辩”的论调包围，错过了向主流客户迁移的客户细分转向（第8章 FAILURE TO PIVOT）。
- **Wealthfront（前身 kaChing）**：最初是在线游戏，吸引 45 万玩家；准备上线付费产品时，只有 7 名业余经理人达标（模型预期更多），付费转化人数只有 14 人（模型预期数百，实际转化率接近零）。他们在“转向还是坚持”会议上摆出数据与两路客户对话（专业经理人、玩家），决定不再坚持游戏模式，转而服务想投资专业经理人的客户；保留了最有价值的经理人评估技术，最终平台投资额超过 1.8 亿美元、40 多位专业经理人（第8章 THE PIVOT OR PERSEVERE MEETING）。
- **Path 的公开失败**：高知名度创始人 2010 年发布 MVP，早期用户却不是技术早期采用者，科技博客的早期反应很负面；他们选择公开面对批评。书里的评语是：真要转向时，不会受恐惧牵制（第8章 PIVOTS REQUIRE COURAGE）。
- **目录里的例子**：Votizen 把“一个选民联系功能”做成整个产品（Zoom-in）；Potbelly 从古董店卖三明治做起，转向完全不同的生意（客户需求/业务重定位）（第8章 A CATALOG OF PIVOTS）。

## A2：典型触发场景

- 产品实验数据连续几轮没有起色，团队还在加功能、加班。
- 开会讨论方向时，大家只汇报努力与投入，不摆期望与实际的对比。
- 明知早期采用者不是目标客户，却因为“已经为他们做了很多”而拖着不承认。
- 融来的钱还能撑几个月，需要决定：继续原假设、改一个根本假设，还是先补证据。
- 第一次成功之后，质疑“我们是不是也该变了”却被当成不忠诚。

## E：执行步骤

**先复述再分析**：开头用用户给的原话、数字与时间复述处境，不先背定义，也不先劝坚持或放弃；一次最多问 1 个必要问题。十类转向目录与会议工作纸见 [references/lean-pivot-or-persevere.md](references/lean-pivot-or-persevere.md)。

1. **锁定事实、双信号与“按转向次数计”的跑道**　输入：`当前策略与进展`、最近 3 轮实验/同期群、客户对话、现金与月净消耗 → 输出：`decision_card`（实验效果递减与开发产出感两信号、期望 vs 实际、跑道月数与剩余可试转向次数、证据缺口）。
   - 依据 R12，把沉没成本改写为 `runway = 现金 ÷ 月净消耗` 与剩余可承受转向次数；缺完整学习循环或每组样本 < 30（补充默认）时，先补证据再判去留。
   - 🔴 **CHECKPOINT**：复述的数字与 runway 是否已获用户确认？若只有累计总账毛指标（R9），先路由 `lean-innovation-accounting` 建基线。

2. **排期并组织“转向还是坚持”专题会议**　输入：产品与业务负责人、外部顾问、两份书面材料 → 输出：`meeting_brief`（预设每 4–8 周固定节奏、产品跨时间完整结果对比预期、业务详细客户对话、外部视角、先写证据再发言议程）。
   - 依据 R5–R8，间隔控制在“几周到几个月”（R6），产品方带跨时间对比报告（R7）、业务方带客户详细对话（R8），用外部视角防打气和假和谐。

3. **按明尺判定“坚持 / 转向候选 / 暂缓补证”**　输入：`decision_card`、`meeting_brief` → 输出：三选一倾向 + 3 条事实证据 + “为何不是另外两项”。
   - 默认明尺（补充）：① 双信号连续 ≥ 2 周期出现；② 至少 1 条根本假设被客户行为证伪；③ 动作是改关键变量而非“更努力”。三缺一不宣布转向；runway < 8 周优先缩试点，不砍反馈循环。
   - 🔴 **CHECKPOINT**：倾向与代价是否清晰交还用户与团队拍板（R2）？证据矛盾时让正反双方各写 1 条一周可证伪预测，不靠表决心定调。

4. **对照十类转向目录，写出 1–2 个新根本假设与新 MVP**　输入：倾向判定、现有策略假设、行为证据 → 输出：`pivot_hypotheses`（选定 1–2 类转向、新假设、所需新 MVP、kill criterion、期限、保留资产 kernel）。
   - 依据 R1、R3–R4，转向必须改变产品、商业模式或增长引擎的根本假设，并由新 MVP 检验；写不出可证伪新假设就不算转向。
   - 🔴 **CHECKPOINT**：候选转向是否收敛在 1–2 类且每条带指标阈值与截止日？超过 2 类或无 kill criterion 一律退回缩减。

5. **逐项排查三个勇气障碍并落本周破障动作**　输入：`团队情绪`、指标口径、假设文本 → 输出：`courage_unblocker`（识别毛指标 R9 / 假设不清 R10 / 害怕失败 R11 + 本周 1 个破障动作 + 所需支持）。
   - 🛑 **STOP**：若讨论触及关停公司、裁员、合伙人纠纷、融资/资金链或法律税务处置 → 立即停止代办，只交决策结构与选项代价，转财务/法务/HR 专业顾问。

6. **设定下一场复查日与试点护栏**　输入：前五步输出 → 输出：`next_review`（4–6 周试点期限、1 个核心可行动指标 + 1 个护栏指标、成功/停止阈值、负责人、下次会议日期）。
   - 到期无改善回步骤 3 重判，不自动关停也不无限续命。

**一步工作纸与可行动指标（默认起点，补充）**

```text
事实与双信号：实验效果 __｜开发产出感 __｜期望 vs 实际 __
runway（R12）：现金 __ ÷ 月净消耗 __ = __ 月（约可试 __ 次转向）
会议（R5–R8）：每 __ 周｜产品报告 __｜客户对话 __｜外部视角 __
倾向：坚持 / 转向候选 / 暂缓补证（证据：__；不是另两项因为：__）
候选转向（1–2 类，R3–R4）：类型 __｜新假设 __｜新 MVP __｜kill criterion __｜保留 __
勇气破障（R9–R11）：障碍 __｜本周动作 __｜复查日与指标阈值：__
```

| 指标 | 算法 | 默认阈值 / 判读 | 越线动作 |
|---|---|---|---|
| 实验有效性趋势 | 近 3 轮核心可行动指标相对预期改善幅度 | 连续 2 轮改善 < 5% 或低于预期 → 转向候选 | 进步骤 3，不做“再努力一季” |
| 跑道（按转向次数） | `(现金 ÷ 月净消耗) ÷ 试点月数` | < 8 周或 < 1 次可承受尝试 | 缩试点周期，不砍反馈循环 |
| 证据样本 | 同期群可判定用户数与时间点数 | 每组 ≥ 30 且 ≥ 2 时间点（默认） | 不足则标方向信号并先补样本 |
| 假设可证伪率 | 带指标/阈值/期限新假设 ÷ 全部新假设 | 目标 100%（R3–R4） | < 100% 改写后再进试点 |

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 沉没成本绑架 | “已投这么多钱和时间，现在停太可惜” | 按 R12 把历史投入改写为 runway 与剩余可试转向次数，只看证据 |
| 该转却硬撑 | 双信号连现 ≥ 2 周期仍只靠加班打气 | 按 R9–R11 逐项排查毛指标、假设不清与害怕失败，各配本周破障动作 |
| 频繁乱转无判据 | 每几周凭感觉换方向，从不写假设与阈值 | 按 R3–R4 强制补新根本假设、新 MVP 与 kill criterion，缺一不算转向 |
| 会议走过场/假和谐 | 老板已定调，团队只报努力不报预期差 | 按 R7–R8 分开产品跨时间报告与客户对话，加外部视角并先写后说 |
| 成功后陷入惯性 | “别跟成功争辩”，拒绝面向主流客户调整 | 用 IMVU 客户细分案例警示，做 1 周新客群访谈核查变化 |
| 越界代做关停/裁员/融资裁决 | “直接告诉我该不该关停、裁谁、投不投” | 守住边界，只交付决策结构、选项与代价，专业处置交财务/法务/HR |

**如果 X 失败 → Y**：
- **如果缺少完整学习循环、同期群基线或样本 < 30** → 标明证据缺口，不给去留结论，先路由 `lean-innovation-accounting` 或 `lean-minimum-viable-product` 补 2 周基线。
- **如果用户要求直接宣布关停、裁员或投资裁决** → 立即停在决策结构层，说明决定权在用户与团队（R2），相关法律/财务/人事事务交专业顾问。
- **如果问题实际属于小批次提速、增长引擎诊断或创业管理定位** → 路由 `lean-small-batches`、`lean-engines-of-growth` 或 `lean-entrepreneurial-management`。
- **如果引文或书中案例（IMVU/Wealthfront/Path）核验未命中** → 回查 `sources/lean-startup.txt` 与 [references/lean-pivot-or-persevere.md](references/lean-pivot-or-persevere.md)，删改未核表述。
- **如果现金流即将断裂（runway < 8 周）或引发合伙人/劳动纠纷与团队严重情绪危机** → 立即触发安全分流，优先处理财务应急、法务咨询或人员关怀，再谈策略转向。

**边界规则**：
1. 本 skill 负责“改不改 + 怎么改”的决策结构；取数见 `lean-innovation-accounting`，MVP 见 `lean-minimum-viable-product`，批次见 `lean-small-batches`。
2. 不替用户做关停、裁员、股权、融资、法律或税务决定；本 skill 只输出倾向、判据与代价。
3. 转向必须落到可证伪的新根本假设与新 MVP（R3–R4），不能用换口号替代。

**自查清单**：
- [ ] 已把沉没成本换算为“剩余可试转向次数”的跑道（R12）？
- [ ] 转向会议具备固定节奏、产品跨时间结果对比预期、业务客户对话与外部视角（R5–R8）？
- [ ] 候选转向收敛在 1–2 类，且每条带新假设、新 MVP、kill criterion 与保留资产（R3–R4）？
- [ ] 已排查毛指标、假设不清、害怕失败三大勇气障碍并定本周动作（R9–R11）？
- [ ] 守住不代办关停/裁员/融资裁决的边界（R2）？

## 📖 练习手册

1. **10 分钟·runway 改写**：把“已经投了多少”换算成“现金 ÷ 月净消耗 = 几个月；按 6 周试点还能试几次”，向团队同步观察讨论变化。
2. **20 分钟·十类扫描**：对照十类转向目录各写一句假设，挑 2 个最值得测的配指标、阈值与期限。
3. **15 分钟·反对派发言**：每人写下“如果当前策略错了，最早会看到什么信号”，放进下次会议议程。
4. **会议彩排**：照工作纸开 30 分钟模拟会——产品带跨时间结果、业务带客户原话、外部视角追问“若为假怎么知道”。

## 🚫 反例黑名单（不要做的事）

1. **把转向等同于“承认失败”**：R1、R3 明确转向是用新假设换可验证路径，必须改写成“哪条假设被证伪”。
2. **用“投入这么多了必须坚持”绑架决策**：沉没成本不是证据，必须按 R12 看剩余可试转向次数与近 3 轮趋势。
3. **凭感觉频繁换方向却无新假设与判据**：没有新 MVP 与 kill criterion 只是乱转（R3–R4）。
4. **把改名或换宣传口径包装成转向**：未改变产品、商业模式或增长引擎的根本假设不算转向（R4）。
5. **每周开一次转向会或半年才开一次**：R6 明确太密无新数据、太疏错过窗口，须按学习循环定在几周到几个月。
6. **认为“成功过一次就不用再转”**：IMVU 反例证明早期采用者打法可能不适配主流客户，须定期复审。
7. **要求本 skill 直接宣布关停、裁人或投资**：越出决策结构边界，必须转专业财务/法务/HR 顾问并由团队拍板。

## 灰色地带

- **小样本 + 短期下降**（如 30 个付费用户、2 次改版）：仅算转向候选信号，先确认同口径持续下降并补 2–4 周同期群再定新假设。
- **阈值与人的判断**：书里明确没有固定公式（R2），E 节默认阈值须按行业周期与现金在开跑前写定，严禁事后改判。
- **资源将尽（runway < 8 周）**：决策会快于数据，不假装确定；列出最小可逆下一步与代价并接入财务顾问。
- **多元业务资源取舍**：跨业务线砍留牵涉全局资源与人事，本 skill 只做单条线的决策结构。
- **成功后的转向窗口**：成功本身常构成最大惯性障碍（IMVU 例），须用新客群短访谈持续校验。
- **团队情绪承压**：害怕公开失败（R11）可用小范围可逆试点缓解；若情绪已影响日常功能，优先关怀人再谈策略。
