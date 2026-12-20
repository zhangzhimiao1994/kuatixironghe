---
name: consequences-table
description: 构建后果表（Consequences Table，Smart Choices Ch 5）。当用户有多个备选方案、需要系统对比优劣时使用（“帮我比较这几个方案”“哪个方案最好”“列出每个选择的利弊”“做一张横向对比表”）。通过统一行尺度、保留软性目标、纳入维持现状基准列并检测支配关系，筛除明显劣项并为后续权衡打底。不适用于只有一个方案或纯事实查询的场景。
source_book: Smart Choices (Hammond, Keeney & Raiffa, 1999)
source_chapter: Ch 5 Consequences
input_schema:
  required:
    - 至少 2 个待比较备选方案（并补齐“维持现状”基准列至 ≥3 列）
    - 用户在意的根本目标清单
  optional:
    - 每个目标可用的衡量尺度（数字 / 分级 / 文字）
    - 各方案在目标上的已知数据或区间
output_schema:
  primary:
    - 后果表（行=根本目标，列=方案含现状，格=同尺度后果）
  secondary:
    - 被支配与实际被支配（可排除）方案清单
    - 下一步分流路径（定案 / 转 even-swaps / 转 risk-profiles）
---

# 后果表（Consequences Table）

**来源**：Hammond, Keeney & Raiffa, *Smart Choices* (1999), Ch 5 ｜ **配套**：[references/consequences-table.md](references/consequences-table.md)

R 节 9 条为英文原文直引；按英文归一化规则回核 `sources/smart-choices.txt`（Ch 5，第 133~161 行）。

## 触发条件

**应该触发**：
- 用户有 ≥3 个备选方案（或 2 个方案 + 维持现状），需要系统横向比较优劣。
- 用户有多个互相冲突的目标，凭直觉拿不准，或想检验直觉是否漏项。
- 用户需要向团队、家人或上级解释选择依据，需要一页可核对的对比表。
- 显式触发词：比较方案、哪个最好、利弊、优劣、对比、选哪个、做一张表横向比。

**不应触发**：
- 只有一个方案且没有“维持现状”以外的替代路径 → 先扩充备选，或单方案看风险转 `risk-profiles`。
- 纯事实查询、计算题，或已有唯一目标且只需排序的场景。
- 涉及急性安全/医疗/法律危机 → 先按 B 节安全分流处理。

## R：原文锚点

1. "Now, to make a smart choice, you need to compare the merits of the competing alternatives, assessing how well each satisfies your fundamental objectives."（Ch 5, Consequences，第 133 行）
2. "The main benefit to be derived from describing consequences is understanding. You will gain a better understanding not only of the consequences themselves, but also of your objectives and even of your decision problem."（Ch 5, Consequences，第 133 行）
3. "If your descriptions are inaccurate, incomplete, or imprecise, the three biggest pitfalls, you risk making a poor choice."（Ch 5, Consequences，第 135 行）
4. "If you don’t define the consequences well, you may arrive at a decision quickly, but it probably won’t be the right choice."（Ch 5, Consequences，第 137 行）
5. "The trick is to describe the consequences with enough precision to make a smart choice, but not to go into unnecessary and exhausting detail."（Ch 5, Consequences，第 137 行）
6. "The important thing is to use consistent terminology in describing all the consequences for a given objective—in other words, use consistent terms across each row."（Ch 5, Consequences，第 141 行）
7. "As you can see, a consequences table puts a lot of information into a concise and orderly format which allows you to easily compare your alternatives, objective by objective. It gives you a clear framework for making comparisons and, if necessary, tradeoffs. Moreover, it imposes discipline, forcing you to bring together all your thinking about your alternatives, your objectives, and your consequences into a single, concise framework."（Ch 5, Consequences，第 143 行）
8. "Don’t rely only on hard data. By all means use hard data whenever they are reliable, consistent, and relevant. But don’t gravitate toward hard data simply because they seem ‘‘objective’’ or easy to obtain."（Ch 5, Consequences，第 149 行）
9. "Choose scales that reflect an appropriate level of precision. Too often, the terms used in describing consequences imply a level of precision that is higher or lower than is reasonable or useful."（Ch 5, Consequences，第 151 行）

## I：核心解释

后果表是 PrOACT 框架的核心对比工具，核心作用是**把散落的直觉变成逐目标可核对的证据矩阵**（R1、R7）。建表的最大收益不只是出答案，更是逼出你对后果、目标乃至问题本身的真正理解（R2）。

四条硬原则：
1. **防三大坑**：不准确（听错事实）、不完整（漏掉关键后果或目标）、不精确（“贵一点”到底贵多少）（R3、R4）。
2. **同行同尺度，拒绝假精度**（R5、R6、R9）：同一行必须用同一把尺子（数字、分级或一句话描述），够区分方案差异即可；给“幸福感”打 7.3 分属于假精度，用区间（如 `¥5,000~7,000`）或具体描述更可靠。
3. **软硬目标并列**（R8）：不能因为成本、面积容易量化就忽略“家庭陪伴”“工作弹性”等软性目标。
4. **先排支配，再谈权衡**：方案 A 在所有目标上都不差于 B 且至少一项更优 → B 被支配，直接出局；差得微不足道而其余全面落后 → 实际支配，同样排除。

## A1：来源应用

- **Vincent Sahid 选临时工作（Ch 5，第 141~143 行）**：为照顾生病的父亲休学找工作，列出 5 份工作与薪资、福利、假期、工作弹性、商业技能成长等目标，把硬数字（薪资/假期天数）和软评估（工作愉悦度/弹性）装进同一张单页表，一眼看清差异（R7、R8）。
- **Darlene & Drew 选房（Ch 5，第 153~161 行）**：五套备选房笔记堆了十几页看不下去，Darlene 把 6 大目标与 5 套房（含原住宅扩建折算价 $175,000）收进一页后果表，立刻淘汰全面落后的 Eaton Street（R7）。
- **公路桥梁三档分级教训（Ch 5，第 151~153 行）**：工程师把误差 ±20% 的造价硬压缩成 A/B/C 三档，结果 B 档跨度高达 300 万~1000 万美元，抹掉了原本已有的有效精度（R9）。

## A2：典型触发场景

- “我手上有三个 offer，工资、加班、城市各不相同，帮我做张表比一下。”
- “看了三个楼盘，首付、通勤、学区纠缠在一起，列个利弊表看哪个最好。”
- “凭直觉觉得方案 B 好，但要向团队/家人交代，需要一张清晰的横向对比。”
- “目标太多互相打架，我想先把明显差的方案筛掉。”

## E：执行步骤

> 配套尺度指南、空白填表模板与原书行号索引见 [references/consequences-table.md](references/consequences-table.md)。

1. **筛选根本目标作行（对应 R1、R8）**　输入：用户原话中的诉求与目标清单 → 输出：3~6 条根本目标行（已剥离手段目标，并保留软性目标）。
   - 检验手段 vs 根本：逐条问“为什么这个重要？”若答案是“为了实现 X”，则用 X 替换；确保既含硬指标（成本/时间）也含软目标（陪伴/成长）。
2. **列全备选方案作列（对应 R7）**　输入：用户认真考虑的所有方案 → 输出：≥3 列方案清单（强制包含「维持现状」作为基准列）。
   - 若方案 < 2 个 → 停止建表，追问“如果不能选这个，你还能做什么？”扩充备选，或单方案风险转 `risk-profiles`。
3. **为每行选定唯一衡量尺度（对应 R5、R6、R9）**　输入：第 1 步的目标行 → 输出：每行唯一尺度表（金钱/数量用数字+单位；体验用 A/B/C 或高/中/低；关系/感受用一句话具体描述；不确定用区间）。
   - 同一行严禁混用尺度；粗估数字用区间（如 `¥33,000 ± 10%`）防假精度。
4. **逐格填写并标注相对现状方向（对应 R2、R3、R4）**　输入：目标行 + 方案列 + 行尺度 + 用户已知事实 → 输出：完整后果表初稿（已知格填实、未知格填区间并标「待核实」，并标相对现状的 `↑ / ↓ / →`）。
   - 鼓励“置身未来法”：想象自己已经选了这个方案，半年后工作日与周末长什么样；有条件可先“试后再买”（试跑通勤、短租体验）。
   - 🔴 **CHECKPOINT 1（完整性与精度核验）**：向用户展示后果表初稿并核对三项：①是否混入手段目标或漏掉关键软目标？②每一行尺度是否一致且无假精度？③空白或「待核实」格是否超过 20%？若漏目标回第 1 步，若关键未知格会翻转排序则标出核实成本。
5. **检测支配与实际支配并排除劣项（对应 R7）**　输入：经确认的后果表 → 输出：逐行排名对照 + 被支配 / 实际被支配方案清单与排除理由。
   - 支配判据：A 在所有行 ≥ B 且至少一行 A > B → 排除 B；实际支配：B 仅在一项微弱领先而其余全面落后 → 标注差异量并排除 B。
   - 🔴 **CHECKPOINT 2（排除确认判据）**：向用户展示拟排除方案及理由：“方案 X 在所有目标上都不如 Y，确认排除吗？”若用户反对排除 → 立刻追问“它还有哪一点是你很在乎但没写进表的？”把隐藏目标补回第 1 步。
6. **按剩余方案数收口分流（对应 R2、R7）**　输入：排除支配后的剩余方案集合 → 输出：明确分流结论（剩 1 个 → 直接定案；剩 2 个且各有所长 → 转 `even-swaps`；剩 ≥3 个 → 先做一轮 `even-swaps` 消目标；关键格存在重大不确定性 → 转 `risk-profiles`）。
   - 🛑 **STOP（专业与安全边界）**：涉及医疗方案、法律诉讼、大额杠杆投资或人身安全时，只呈现对比结构与待核实变量，不给买卖/医疗/法律结论，转交合格专业人士核实。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 目标列不出来或过多（R1） | 用户说“不知道在乎什么”，或一口气列了 12 条指标 | 列不出时反问“最不想失去什么”先定 2~3 条；超过 8 条时问“删掉哪条最难接受”，强制只保留前 5 条 |
| 同行尺度混用或假精度（R6、R9） | A 方案写“¥5,000”，B 方案写“比较贵”；或给幸福感打 7.3 分 | 统一该行尺度（全改数字区间或全改高/中/低）；把假精度改回合理区间或具体文字描述 |
| 关键格数据大面积空白（R3、R4） | 超过 20% 格子写“不知道”，表格无法比较 | 用“最低___~最高___”区间估计并标「待核实」，绝不编造精确数字；区分低成本可查项与高成本未知项 |
| 漏掉软性目标或现状列（R8） | 表里只有钱和面积，没有陪伴/成长，且没有“维持现状”基准 | 补入“维持现状”列，并强制加入至少 1 条用户最在乎的软性目标（允许文字描述） |
| 用户拒绝排除被支配方案 | 方案 X 各项都不如 Y，用户仍说“别删 X” | 不硬删；这说明表里漏了隐藏目标，立刻问清用户舍不得 X 的具体原因并补成新行 |
| 建完表直接陷入权衡僵局 | 没有任何支配关系，剩余方案互相咬合 | 属正常现象，停止死盯表格，直接转 `even-swaps` 逐行等价交换 |

**如果 X 失败 → Y**：
- **如果用户缺方案（仅 1 个方案）或缺数据 →** 单方案先扩充备选或转 `risk-profiles`；缺数据时用区间/文字并标「待核实」，不编造精确数（R3、R9）。
- **如果用户越界要求把软性感受硬折成精确打分或要投资买卖结论 →** 拒绝假精度打分与单向金融结论，保留文字描述并只用用户自己给的数字算账（R8、R9）。
- **如果用户偏题（问题本身没定清、目标全是手段） →** 停止继续填表，回退到 `problem-definition` 重新定义问题（R2）。
- **如果引文或尺度案例回核未命中 →** 回查 [references/consequences-table.md](references/consequences-table.md) 与 `sources/smart-choices.txt`（Ch 5），按原文修正或删除。
- **如果涉及医疗、法律、人身安全或心理危机 →** 触发 🛑 STOP，只输出变量对照表与待问专业人士清单，不作专业判断。

**自查清单**：
- [ ] 行全是根本目标（含软性目标），没有混入手段目标（R1、R8）？
- [ ] 列包含「维持现状」基准列，且建表前未凭直觉提前剔除方案？
- [ ] 同一行使用同一尺度，且精度恰当（无假精度也无过度粗糙）（R6、R9）？
- [ ] 填满率 ≥80%，未知项用区间并标「待核实」？
- [ ] 已完成支配与实际支配检测，并给出明确下一步分流？

## 📖 练习手册

1. **建一张 4×3 后果表**：挑一个有 ≥3 个方案的真实决定，列 4 条根本目标（至少 1 条软性目标）作行、3 个方案（含“维持现状”）作列，逐格填写并标 `↑↓→`（R7、R8）。
2. **尺度体检**：检查刚建的表——有没有哪一行混用了不同单位？有没有把粗估写成精确到个位的假精度？改写成统一尺度与合理区间（R6、R9）。
3. **排名表找支配**：把后果表转成 1/2/3 排名表，找出严格支配或实际支配的方案，写出排除依据（R7）。
4. **置身未来法**：选定剩余最纠结的一个方案，写下“如果我已经选了它，6 个月后一个普通工作日和周末分别是什么样”，看是否冒出遗漏的新目标（R2）。

## 🚫 反例黑名单（不要做的事）

1. **同一目标行混用不同尺度**：A 列写数字、B 列写形容词等于无法比较，表等于白建（R6）。
2. **省略“维持现状”基准列**：没有基准就看不出改变究竟带来了多少净增益或净损失。
3. **把所有目标强行数字化制造假精度**：给“家庭和谐”打 7.3 分只会制造虚假确定感，能算的用数字，不能算的用分级或具体文字（R8、R9）。
4. **建表前就凭直觉刷掉方案**：后果表的价值正是暴露直觉盲区，必须先全部入表再按支配关系筛选。
5. **格子大面积留空或编造精确数据**：空太多等于退回直觉，编数字等于误导决策；未知项一律用区间并标「待核实」（R3）。
6. **建完表不做支配检测就直接跳去权衡**：把已被支配的劣项带进等价交换只会浪费精力并引入干扰。

## 灰色地带

- **尺度粗细**：精度以“能区分方案实质差异”为度（R5、R9）；过细是假精度，过粗（如桥梁造价三档）会掩盖真实差距。
- **目标动态增删**：后果表是活文档，填表时常会发现隐藏目标（R2），随时补行；但超过 8 行会拖垮可读性，需先合并归类。
- **软性目标入表方式**：工作氛围、陪伴质量无法用钱精确计量，仍必须入表；用具体场景描述（“每周 4 天 19 点前到家”）优于抽象打分。
- **建表 vs 直觉决策**：2 个简单选项且单目标时直觉足够；一旦 ≥3 个方案或目标冲突，建表的收益远高于时间成本。

## 相关 Skills

- `problem-definition` — 建表时发现目标全是手段或问题框太窄时回退
- `even-swaps` — 排除支配项后仍剩 ≥2 个互有胜负的方案时转入
- `risk-profiles` — 表中关键格存在重大不确定性、不能用单值/小区间代表时转入
- `psychological-traps` — 填表时警惕确认偏差高估偏好方案、锚定扭曲尺度选择
