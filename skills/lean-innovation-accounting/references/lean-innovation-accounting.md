# lean-innovation-accounting 工作单与来源地图

- 主来源：`../../../sources/lean-startup.txt`，Chapter 7: Measure。
- 对应正文：`../SKILL.md`；触发用例：`../test-prompts.json`。
- 用法：从 A 填到 E。标“（补充）”的样本门槛、轮数与节奏是执行默认值，开跑前改定，一轮内不改。

## A. 来源地图（R 编号 ↔ 原文位置 ↔ 正文用途）

| R | 原文定位（Chapter · 小节） | 关键句开头 | 正文用途 |
|---|---|---|---|
| R1 | Ch7 Measure · An Accountability Framework That Works Across Industries | “Innovation accounting enables startups…” | 创新核算的目的：证明可持续生意学习 |
| R2 | Ch7 Measure · How Innovation Accounting Works—Three Learning Milestones | “Innovation accounting works in three steps…” | 三步里程碑的起点：MVP 建基线 |
| R3 | Ch7 Measure · Optimization Versus Learning | “I call the traditional numbers…” | 虚指标的定义与诱惑 |
| R4 | Ch7 Measure · Vanity Metrics: A Word of Caution | “That’s why I call these vanity metrics…” | 虚指标为何最乐观 |
| R5 | Ch7 Measure · Vanity Metrics: A Word of Caution | “Innovation accounting will not work…” | 毛数会破坏创新核算 |
| R6 | Ch7 Measure · The Value of the Three A’s | “Actionable metrics are the antidote…” | 可行动指标的解药作用 |
| R7 | Ch7 Measure · The Value of the Three A’s | “When cause and effect is clearly understood…” | 因果清晰才能学习 |
| R8 | Ch7 Measure · The Value of the Three A’s | “For a report to be considered actionable…” | 可行动性的判据 |
| R9 | Ch7 Measure · The Value of the Three A’s | “All too many reports are not understood…” | 可访问性的问题 |
| R10 | Ch7 Measure · The Value of the Three A’s | “That’s why the third A of good metrics…” | 可稽核性与数据可信度 |
| R11 | Ch7 Measure · Cohort Analysis | “Instead of looking at cumulative totals…” | 同期群取代累计毛数 |
| R12 | Ch7 Measure · Optimization Versus Learning | “If you are building the wrong thing…” | 优化错方向不会出结果 |

**原文核验**：以上 12 条按“只保留英文字母与数字、忽略大小写/空白/标点”的规则，逐条核为 `sources/lean-startup.txt` 的子串。书里例子与数字（5 美元/天、100 点击/天、IMVU 漏斗、Grockit）来自同一章相应段落；未写进 R 的阈值均属（补充）。

## B. 学习问题与量化模型

| 项目 | 填写 |
|---|---|
| 本轮周期（建议 1–2 周，补充） |  |
| 学习问题（哪个同期群的哪个行为，从多少到多少，才能说明哪条假设？） |  |
| 模型变量 1：获客/入口 | 当前基线：____　本轮目标：____ |
| 模型变量 2：激活（首个价值动作定义） | 当前基线：____　本轮目标：____ |
| 模型变量 3：留存/复购（观察窗） | 当前基线：____　本轮目标：____ |
| 模型变量 4：付费/推荐 | 当前基线：____　本轮目标：____ |
| 若达到目标，哪个决定会改变？ |  |
| 若未达到，哪个假设会被削弱？ |  |

## C. 同期群基线表（按相同生命周期比较）

| 同期群（进入周/月） | 规模 N | 激活率 | 第 4 周留存 | 复购/付费率 | 推荐率 | 人均收入 | 每客月毛利 | 备注（渠道/地区） |
|---|---:|---:|---:|---:|---:|---:|---:|---|
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |

**定义（补充，可按业务替换）**

- 激活率 = 完成首个价值动作人数 ÷ 同期群规模
- 第 4 周留存 = 第 4 周仍活跃同批人数 ÷ 同期群规模
- 推荐率 = 同批带来的有效新客 ÷ 同期群规模
- 回本期（月） = 获客成本 ÷ 每客月毛利
- 单个同期群 N < 30 时标“方向性信号”，合并相邻批次或延长观察窗，不下强结论。

**读表**

- 最新成熟群比前 3 群同期中位数：激活差 ____，留存差 ____，付费差 ____（附 N）。
- 总盘同期在涨吗？____　若在涨而同期群持平/下滑，写下“引擎未改善”的证据：____

## D. 三 A 审计与标准报告

| 候选指标 | 可行动（0/1） | 可访问（0/1） | 可稽核（0/1） | 总分 | 保留 / 修口径 / 只作背景 |
|---|---:|---:|---:|---:|---|
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |

- 规则（补充）：3/3 才进标准报告；2/3 先修再评；标准报告最多 5–10 个指标。
- 一页报告抬头：周期 ____；负责人 ____；数据核对人 ____。
- 本周期预测：____ → 实际：____ → 命中 / 未命中（未命中也必须写）。
- 下一步（只选一个）：优化 ____ / 继续学习 ____ / 准备转向证据包 ____。
- 交接：`lean-pivot-or-persevere`（转向会议）／`lean-experiment-as-product`（下一实验）／`lean-minimum-viable-product`（先建基线）。

## E. 优化 / 学习 / 转向准备判定

| 条件 | 判断 | 动作 |
|---|---|---|
| 方向未受挑战；目标同期群指标朝模型移动 | 继续优化 | 写下轮一个改动、预测值、观察窗 |
| 指标动了但证据混杂，核心假设未定 | 继续学习 | 交 `lean-experiment-as-product`；只缩到最危险假设 |
| 连续 3 轮针对同一驱动因素的实验未达预设目标（补充） | 准备转向 | 交 `lean-pivot-or-persevere` 开转向/坚持会议；不直接拍板 |
| 新群全部指标接近理想模型 | 进入增长/优化 | 交 `lean-engines-of-growth`；别用更多指标掩盖下一步问题 |
| 样本未成熟或 N 太小 | 暂不下结论 | 等成熟/补样本；同类证据合并 |
| 报表被要求用于扣奖金、裁员、排名 | 用途越界 | 拆开学习复盘与人事决策；聚合数据；人事规则找专业 HR／法务 |

## F. 收口检查

- [ ] 本轮只有一个学习问题，且写明支持/推翻哪条假设
- [ ] 模型每个变量都有当前基线和口径，标了“待检验”
- [ ] 同期群表按相同生命周期比较，N 与分母写清
- [ ] 标准报告 ≤10 个指标，全部过三 A
- [ ] 报告中包含未命中的预测，不只报喜
- [ ] 结论是“优化/继续学习/准备转向”之一，且交接对象明确
- [ ] 没有把学习报表直接用作惩罚或对外财务依据
