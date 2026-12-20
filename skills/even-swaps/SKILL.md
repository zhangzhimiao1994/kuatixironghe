---
name: even-swaps
description: 等价交换权衡法（Even Swaps，Smart Choices Ch 6）。当后果表排除被支配项后仍有 ≥2 个方案各有优劣、目标互相冲突时使用（“牺牲 A 换 B 值不值”“各有优劣不知道怎么权衡”“两个方案怎么取舍”）。通过逐轮把某目标调平并消去该行、反复触发新支配关系，直到胜出唯一方案或厘清最终价值优先级。不适用于只有一个目标、各方案在目标上完全相同或尚未建立后果表的场景。
source_book: Smart Choices (Hammond, Keeney & Raiffa, 1999)
source_chapter: Ch 6 Tradeoffs
input_schema:
  required:
    - 一张已建立的后果表（行=目标，列=方案，格=同尺度后果）
    - 排除明显被支配方案后仍剩余的 ≥2 个方案
  optional:
    - 用户对可货币化目标的心理换价（如多少钱换多少通勤时间）
    - 用户对各目标的底线与定性价值取向
output_schema:
  primary:
    - 经逐轮等价交换后胜出的方案（或最终两项定性价值的二选一澄清）
  secondary:
    - 每轮交换比例、被消去的目标行与新排除的被支配方案
    - 交换一致性检验结果
---

# 等价交换法（Even Swaps）

**来源**：Hammond, Keeney & Raiffa, *Smart Choices* (1999), Ch 6 ｜ **配套**：[references/even-swaps.md](references/even-swaps.md)

R 节 10 条为英文原文直引；按英文归一化规则回核 `sources/smart-choices.txt`（Ch 6，第 163~207 行）。

## 触发条件

**应该触发**：
- 后果表建完并排除明显被支配方案后，仍剩 ≥2 个方案互有胜负、无法直接选出。
- 用户说“牺牲 A 换 B 值不值”“不知道该放弃什么换取什么”“各有优劣怎么权衡”“二选一很纠结”。
- 需要在定量与定性目标之间做取舍（如薪水换假期、月租换通勤时间）。
- 显式触发词：牺牲 A 换 B、各有优劣、不知道怎么权衡、等价交换、取舍、值不值。

**不应触发**：
- 只有一个目标，或所有方案在冲突目标上完全相同 → 无需交换，直接比较即可。
- 尚未建立后果表 → 先调用 `consequences-table` 建表并排支配项。
- 核心矛盾是概率与下行风险 → 转 `risk-profiles`。

## R：原文锚点

1. "Important decisions usually have conflicting objectives—you can’t have your cake and eat it, too—and therefore you have to make tradeoffs."（Ch 6, Tradeoffs，第 163 行）
2. "Making wise tradeoffs is one of the most important and most difficult challenges in decision making."（Ch 6, Tradeoffs，第 165 行）
3. "The process of determining dominance also protects you from mistakenly selecting inferior alternatives, because they are removed from contention."（Ch 6, Tradeoffs，第 171 行）
4. "The even swap method provides a way to adjust the consequences of different alternatives in order to render them equivalent in terms of a given objective. Thus this objective becomes irrelevant. As its name implies, an even swap increases the value of an alternative in terms of one objective while decreasing its value by an equivalent amount in terms of another objective."（Ch 6, Tradeoffs，第 177 行）
5. "Whereas the assessment of dominance enables you to eliminate alternatives, the even swap method allows you to eliminate objectives."（Ch 6, Tradeoffs，第 177 行）
6. "In making even swaps, you should always seek to create dominance where it didn’t exist before, thus enabling you to eliminate an alternative."（Ch 6, Tradeoffs，第 189 行）
7. "Make the easier swaps first. Determining the value of some swaps will be more difficult for you than determining the value of others."（Ch 6, Tradeoffs，第 191 行）
8. "The point is this: when you make even swaps, concentrate not on the importance of the objectives but on the importance of the amounts in question."（Ch 6, Tradeoffs，第 193 行）
9. "Value an incremental change based on what you start with."（Ch 6, Tradeoffs，第 195 行）
10. "Although the value of what you swap is relative, the swaps themselves should be logically consistent. If you would swap A for B and B for C, you should be willing to swap A for C."（Ch 6, Tradeoffs，第 195 行）

## I：核心解释

重要决策几乎都有冲突目标，无法既要又要（R1、R2）。**支配关系用于消去列（方案），等价交换用于消去行（目标）**（R3、R5）：只要把某一行所有方案调成等价，这一行就不再影响决定，可以划掉；每划掉一行，就可能冒出新的支配关系把某个方案淘汰掉（R4、R6）。

四条核心准则：
1. **先做容易的交换**（R7）：先把容易货币化的目标（如月租换办公服务、机票价换里程）换平，往往不用碰最难的定性目标就能分出胜负。
2. **盯住具体交换量，不谈抽象重要性**（R8）：“家庭比钱重要”无法指导选择；必须具体到“每周少加班 5 小时换少拿 ¥2,000/月，愿不愿意”。
3. **增量价值取决于起点**（R9）：从 700 平方英尺加 300 平方英尺（从拥挤变舒适）的价值，远高于从 1000 加到 1300。
4. **交换必须前后自洽**（R10）：若愿用 A 换 B、用 B 换 C，则应愿用 A 换 C；每 2~3 轮做一次一致性核对。

## A1：来源应用

- **巴西可乐公司特许经营（Ch 6，第 179~181 行）**：特许经营利润 $10M / 份额 26%，不特许利润 $25M / 份额 21%。为了把利润调平（减 $15M），评估出需增加 3% 市场份额作为补偿，于是把“不特许”调整为 `$10M + 24%`，消去利润行后，特许经营（26% > 24%）胜出（R4）。
- **Alan Miller 选办公室（Ch 6，第 183~191 行）**：先用支配和实际支配淘汰 Pierpoint 和 Parkway，剩 Lombard、Baranov、Montana 三家。第 1 轮把 Baranov 通勤从 20 分钟调到 25 分钟，换客户可达性从 70% 升至 78%，消去通勤行；第 2 轮用月租把三家办公服务统一调成 B 级，Baranov 随即被 Lombard 支配出局；第 3 轮把 Lombard 面积从 700 补到 950 平方英尺并加 $250 月租，Montana 全面支配 Lombard 胜出（R5、R6）。
- **图书馆开放时长与预算（Ch 6，第 193 行）**：双方争“文化重要还是省钱重要”无解；一旦落到具体量（每周少开 2 小时省 $25 万 vs 只省 $2.5 万），立场立刻达成共识（R8）。

## A2：典型触发场景

- “方案 A 离家近但工资低，方案 B 工资高但通勤两小时，少拿多少钱换近一点才值？”
- “后果表建完了，三个方案各赢两项，谁也没支配谁，下一步怎么比？”
- “我想保留尊严/陪伴时间，但另一边给的钱多很多，不知道怎么权衡。”
- “这两个方案在四个维度上互相咬合，我来回改主意好几天了。”

## E：执行步骤

> 配套交换记录表、一致性检验表与原书行号索引见 [references/even-swaps.md](references/even-swaps.md)。

1. **核验前置后果表并选起手目标（对应 R3、R7）**　输入：后果表 + 排除支配后剩余的 ≥2 个方案 → 输出：前置检查结果 + 选定的首个交换目标（优先选最易货币化或差异最小的行，目标是尽快制造新支配关系）。
   - 若用户尚未建后果表 → 先调用 `consequences-table`；若某行所有方案差异微不足道（最小可察觉差异），直接视作等价并划掉。
   - 🔴 **CHECKPOINT 1（起手方向判据）**：向用户展示剩余方案数、冲突目标数与起手目标及理由；确认用户同意从该目标开始，若不同意则改由用户指定起手目标。
2. **提出具体换价问题（对应 R8、R9）**　输入：选定的目标行 A + 补偿目标行 B + 两方案起点值 → 输出：一条具体换价问句（“在当前起点下，为了在目标 A 上把 [起点值] 改善到 [目标值]，你愿意在目标 B 上牺牲多少？”）。
   - 换价基于用户的个人价值而非市场价；严禁由 AI 替用户填写换价数字。
3. **复核换价比例与尺度直觉（对应 R4、R8）**　输入：用户给出的初步换价 → 输出：换算到日常尺度的复核表述（如“按每月 22 个工作日算，花 ¥500 买 440 分钟通勤，每分钟约 ¥1.14，确认吗？”）。
   - 🔴 **CHECKPOINT 2（换价确认判据）**：只有在用户明确认可该换算比例后，才允许改表；若用户犹豫 → 用极端值试探法（“¥100 愿不愿意？¥5,000 呢？”）夹逼边界；若仍无法定价（如尊严换钱）→ 跳过该目标，留到第 5 步做综合判断。
4. **执行交换、消去目标并重查支配（对应 R4、R5、R6）**　输入：经确认的换价比例 + 当前后果表 → 输出：更新后的后果表（该目标行已调平并划掉）+ 新一轮支配关系检查结果（淘汰新被支配的方案）。
   - 每轮只消除 **1 个**目标行；每完成 2~3 轮执行一次传递性一致性检查（R10：若 A→B、B→C，核对 A→C 是否自洽）。
5. **循环收敛或做最终价值二选一（对应 R2、R10）**　输入：更新后的剩余方案与目标集合 → 输出：唯一胜出方案，或针对最后 1~2 个不可货币化定性目标的直接二选一结论。
   - 若剩余方案 > 1 且剩余可交换目标 > 1 → 回到第 1 步继续下一轮（通常 3~5 轮收敛）。
   - 若仅剩不可货币化的定性目标（如个人尊严 vs 金钱）→ 停止强行换算，直接问用户：“其余条件已全部拉平，在‘少拿 X 保住尊严’和‘多拿 X 接受妥协’之间，你优先选哪边？”
   - 🔴 **CHECKPOINT 3（终局复盘判据）**：展示完整交换链与胜出方案，让用户复核“回顾这 N 轮交换，有没有哪一轮的换价你现在觉得不对？”；若无异议则定案，若有反悔则回溯到该轮重算。
   - 🛑 **STOP（安全与专业边界）**：涉及医疗方案、法律和解、人身安全或心理危机时，只呈现交换结构与代价对照，不做医疗/法律/投资拍板，转交合格专业人士。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 未建后果表就硬做交换（R3） | 连有哪些方案、各目标数值都不清就开始问“值不值” | 立刻暂停，先转 `consequences-table` 建表并淘汰明显被支配方案 |
| 用户说不清换价比例（R8） | 反复回答“我也不知道多花多少钱合适” | 用极端值试探法夹逼上下限（“花 100 愿不愿意？5000 呢？”）；仍卡住则换另一个更易货币化的目标起手 |
| 前后交换比例自相矛盾（R10） | 第 1 轮说 10 分钟通勤值 ¥500，第 3 轮又折算成 ¥1,500 | 摊开矛盾数字让用户选更准确的一版；不强辩，以用户复核后较保守的一版为准 |
| 交换做完后用户反悔 | 看到胜出方案 A 后用户说“不对，我其实更想选 B” | 把反悔视为有效信息——说明某轮换价不准或漏了隐藏目标，回溯定位哪一轮换价失真并重算 |
| 定性与定量强行定价 | 硬问“个人尊严/孩子陪伴值多少钱” | 立刻停止货币化，把定性目标留到最后，在其余目标全拉平后做直接二选一 |
| 最后两方案差距微乎其微 | 全部交换后仅剩极小差额，用户仍僵持 | 视为最小可察觉差异（近似等价），按未量化的偏好或最小可逆试错动作收口 |

**如果 X 失败 → Y**：
- **如果用户缺后果表或方案数据 →** 不凭空估算换价，先补齐最小后果表（未知格用区间并标「待核实」），再挑已有确定数据的目标起手（R3、R7）。
- **如果用户越界要求 AI 替其定换价比例或直接拍板 →** 拒绝代定价值观，用极端值试探帮用户报出自己的换价区间，拍板权始终留给用户（R8）。
- **如果用户偏题（只剩单目标 / 主要矛盾是未来概率不确定） →** 单目标直接比高低；概率主导转 `risk-profiles`；怀疑理由受沉没成本污染转 `psychological-traps`。
- **如果引文或案例细节回核未命中 →** 回查 [references/even-swaps.md](references/even-swaps.md) 与 `sources/smart-choices.txt`（Ch 6），修正或删去。
- **如果涉及医疗、法律、人身安全或心理危机 →** 触发 🛑 STOP，只厘清权衡变量与代价，不替用户作专业判断。

**自查清单**：
- [ ] 已确认存在后果表且已先排除明显被支配方案（R3）？
- [ ] 每轮只消去 1 个目标，且优先从容易货币化的目标起手（R5、R7）？
- [ ] 每次换价都落到了具体数量与起点，而非空谈抽象重要性（R8、R9）？
- [ ] 换价比例全部由用户确认，未强行把尊严/健康等定性价值折成钱？
- [ ] 每 2~3 轮做了传递性一致性检查，并在终局做了交换链复核（R10）？

## 📖 练习手册

1. **一轮可乐式交换**：拿两个互相咬合的方案（如两个 offer），选薪水与通勤两行，算出“为拉平通勤，我愿在月薪上增减多少”，划掉通勤行看谁胜出（R4、R8）。
2. **日常尺度复核**：把你刚定出的月度/年度换价折算成“每小时/每次值多少钱”，检验自己的直觉是否依然认可（R8）。
3. **起点敏感测试**：对比“通勤从 60 分钟降到 40 分钟”与“从 25 分钟降到 5 分钟”，分别写下你愿付出的代价，体会起点对增量价值的影响（R9）。
4. **传递性核对**：写下你对时间、金钱、舒适度三者间的两两换价，检查 A→B、B→C 是否与 A→C 自洽（R10）。

## 🚫 反例黑名单（不要做的事）

1. **没有后果表就直接启动等价交换**：底数不清时做交换只会越换越乱，必须先过 `consequences-table`（R3）。
2. **空谈“哪个目标更重要”代替具体换价量**：“健康比钱重要”解决不了任何取舍，必须问清具体增量（R8）。
3. **一轮同时修改多个目标**：多行齐动会导致出错时无法回溯是哪一笔换价失真；每轮严格只消去 1 个目标。
4. **忽略交换后的新支配关系与一致性检查**：不重查支配会多做无用功，不查一致性会让自相矛盾的偏好误导结论（R6、R10）。
5. **强行把不可货币化的价值折算成钱**：给尊严、亲情强行标价只会毁掉信任，必须留到最后做直接二选一。
6. **在用户犹豫时代替用户填写换价比例**：换价反映的是用户的价值观，AI 只能用极端值试探协助，绝不代填。

## 灰色地带

- **精确 vs 够用**：Even Swaps 的核心产出是“看清偏好”而非数学最优（R2）；一旦过程本身已经让你清楚选谁，即可提前收口。
- **可货币化 vs 不可货币化**：能算清价码的先换，尊严、健康、情感保留到最后做综合二选一，两种方式并存是常态。
- **换价反悔的性质**：用户在终局反悔不是流程失败，而是发现了此前未觉察的真实权重或隐藏目标，回溯修正即可。
- **最小可察觉差异**：当最后两方案在末项上的差异微不足道时，无需死抠微小换价，直接视作等价并按整体直觉或可逆性定案。

## 相关 Skills

- `consequences-table` — Even Swaps 的前置步骤，先建表并排支配项
- `proact-framework` — Even Swaps 对应 PrOACT 的第 5 步权衡环节
- `psychological-traps` — 交换中发现沉没成本或确认偏差扭曲换价时转入排查
- `risk-profiles` — 方案的后果本身存在重大概率不确定性时转入
