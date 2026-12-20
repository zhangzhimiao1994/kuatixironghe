---
name: lean-small-batches
description: 小批量与单件流诊断。当用户问“该多久发一版”“要不要攒一个大版本”“周期太长老在返工”“半成品堆着”“老板要每天发 10 次才叫敏捷”时使用。用单件流、拉式而非推式、把假设当拉力信号，把工作批次缩到能最快拿到反馈的最小单位，更快走完 Build-Measure-Learn 循环；不把发布次数当 KPI，不替用户做经营决定，不提供投资/财务/法律意见。
input_schema:
  required: [release_practice, batch_pain, goal]
  optional: [cycle_time, team_shape, current_process]
output_schema:
  primary: {batch_diagnosis: string, next_small_batch: string, feedback_plan: string}
  secondary: [wip_list, pull_signal, cautions]
---

# 小批量与单件流：把发布和开发切成能最快拿到反馈的最小批次

**来源**：《The Lean Startup》CHAPTER 9 BATCH（Part Three ACCELERATE）｜全表速查与工作纸：[references/lean-small-batches.md](references/lean-small-batches.md)｜证据等级：firsthand。R 节 12 条英文句逐字取自 `sources/lean-startup.txt`；未标原文的阈值、样本线与节奏均标“（补充）”。

## 触发条件

**应该触发**：
- “我们每两周把所有做好的功能攒成一次大版本，上线总有一两个隐藏 bug，要回滚。”
- “老板要求每天发 10 次，说这才是真正的敏捷，怎么回应？”
- “设计做完才交给工程，来回改五六次，周期越拖越长。”
- “半成品堆着，越来越不敢上线。”
- “我们一周才开一次评审，其它时间都在等。”
- “该怎么定发布节奏？要不要学别人每天发好几次？”

**不应触发**：
- 问“该不该继续做这个产品 / 该不该转向” → `lean-pivot-or-persevere`。
- 问增长停滞、留存或病毒系数 → `lean-engines-of-growth`。
- 问“同一个问题反复出现怎么查根因” → `lean-five-whys`。
- 问内部创新团队怎么搭、怎么隔离 → `lean-innovation-sandbox`。
- 问“怎么衡量经证实的进展 / 复盘是否自欺” → `lean-validated-learning`。
- 要具体财务、投资或法律判断 → 不在本 skill，提示找专业人士。

## R：原文锚点

**R1.** "The one envelope at a time approach is called “single-piece flow” in lean manufacturing. It works because of the surprising power of small batches."（第9章 Batch，章首）

**R2.** "When we do work that proceeds in stages, the “batch size” refers to how much work moves from one stage to the next at a time."（第9章 Batch，章首）

**R3.** "The essential lesson is not that everyone should be shipping fifty times per day but that by reducing batch size, we can get through the Build-Measure-Learn feedback loop more quickly than our competitors can."（第9章 Batch，SMALL BATCHES IN ENTREPRENEURSHIP）

**R4.** "The ability to learn faster from customers is the essential competitive advantage that startups must possess."（第9章 Batch，SMALL BATCHES IN ENTREPRENEURSHIP）

**R5.** "This is called the large-batch death spiral because, unlike in manufacturing, there are no physical limits on the maximum size of a batch."（第9章 Batch，THE LARGE-BATCH DEATH SPIRAL）

**R6.** "Startups struggle to see their work-in-progress inventory."（第9章 Batch，PULL, DON’T PUSH）

**R7.** "For example, all the work that goes into designing the minimum viable product is—until the moment that product is shipped—just WIP inventory."（第9章 Batch，PULL, DON’T PUSH）

**R8.** "Almost every Lean Startup technique we’ve discussed so far works its magic in two ways: by converting push methods to pull and reducing batch size. Both have the net effect of reducing WIP."（第9章 Batch，PULL, DON’T PUSH）

**R9.** "As soon as we formulate a hypothesis that we want to test, the product development team should be engineered to design and run this experiment as quickly as possible, using the smallest batch size that will get the job done."（第9章 Batch，PULL, DON’T PUSH）

**R10.** "Thus, it is not the customer, but rather our hypothesis about the customer, that pulls work from product development and other functions. Any other work is waste."（第9章 Batch，PULL, DON’T PUSH）

**R11.** "He did this, not by asking workers to work faster, but by reimagining and restructuring the work that needed to be done."（第9章 Batch，章首）

**R12.** "We called this our product’s immune system because those automatic protections went beyond checking that the product behaved as expected."（第9章 Batch，SMALL BATCHES IN ENTREPRENEURSHIP）

## I：核心解释

1. **批量是“一次从一个阶段移到下一个阶段的工作量”**（R2）；一次只装一个信封是单件流，批次大小为 1；先折完一百封再装，批次大小就是 100。单件流更快，是因为直觉没算上大堆半成品要排序、堆放、搬运和返工的成本（R1）。
2. **目的不是更快生产，而是更快学习**：小批量让公司更早发现“客户不想要”，从而少浪费；能更快从客户学习，才是创业公司的核心优势（R3、R4）。发布次数只是表象：“人人都该每天发 50 次”不是书的教训。
3. **创业公司的 WIP 是隐形的**：从开始设计 MVP 到它真正交付前的一切——未完成设计、未验证假设、商业计划——都是 WIP（R6、R7）。工厂的 WIP 堆在地上，创业公司的 WIP 藏在脑子里和 backlog 里，所以要主动把它画出来。
4. **减 WIP 的两条路：推式改拉式 + 缩小批次**（R8）。但创业里的“拉”不是“客户点名要什么就做什么”（客户常不知道自己要什么），而是“我们需要跑哪个实验、验证哪条假设”（R9、R10）。一切不被假设拉动的工作都是浪费。
5. **质量护栏是速度的一部分**：小批次能更早暴露质量问题；但“更早发现”要靠免疫系统——自动测试盯功能、业务健康监控盯生意，异常时移除缺陷改动、通知全团、冻结后续改动，直到根因修好（R12 与同节免疫系统四步）。
6. **换型时间靠重构，不靠催人**：丰田的 SMED 把换模从数小时压到十分钟以内，不是让工人更快，而是重新想象和重构工作（R11）。对团队来说，这对应投资工具、自动化、接口重构，而不是催工程师加班。
7. **大—批次死亡螺旋**：制造业的批次受物理限制，创业公司没有；推进批次本身会带来额外工作、返工和延迟，于是人人有动机把批次越做越大，最后变成“赌上公司”的大版本（R5）。

## A1：来源应用 — 书里的具体做法

- **IMVU 一次做一个功能**：设计与工程不再分部门，并肩做同一个功能；可测就立刻发布给小部分用户，马上评估影响、决定下一步。IMVU 平均每天约 50 次改动（第9章 Small Batches at IMVU）。
- **产品免疫系统**：自动测试确认产品按设计工作；业务健康监控确认生意没坏——例如工程师误删结算按钮，或把按钮改成白底白字，测试都“通过”但生意已经垮了。免疫系统发现异常后的四步是：立即自动移除缺陷改动；通知相关团队；阻止继续引入变更；直到根因被找到并修好（第9章 SMALL BATCHES IN ENTREPRENEURSHIP）。
- **丰田 andon cord 与 SMED**：任何工人发现问题都可拉绳求助、必要时停线；Shigeo Shingo 用几分钟换模（SMED）让小批量可行（第9章章首）。
- **Apple iPhone 4 的反例**：一次年度发布里捆了 1,500 多处改动；设计、工程、验证的内部交接也按月/季度进行（第9章 Small Batches at IMVU）。
- **SGW Designworks 的物理产品**：为军用野战 X 光系统做支撑框架；3 天交付首个实物原型，5 天完成下一轮设计迭代，3.5 周交付首批 40 套；12 个月做了 8 个产品，其中一半已在创收（第9章 SMALL BATCHES IN ACTION）。
- **Wealthfront**：在受 SEC 监管的环境里仍做真正的持续部署，每天十几次以上发布（第9章，Continuous Deployment Beyond Software）。

## A2：典型触发场景

- 团队按季度或年度发大版本，上线前堆一堆半成品，每次回滚后大家更怕发布。
- 设计与工程分属不同部门，交接靠文档，来回返工五六轮。
- 老板把“每天发 N 次”当敏捷考核，团队开始刷发布次数却不看反馈。
- 产品/运营/工程各自排单，WIP 越积越多，没人能说清现在到底在验证什么假设。
- 硬件、医疗、合规等物理限制大的团队，想找可行的小批量切入点。

## E：执行步骤

**先复述再分析**：开头用用户给的发布节奏、团队分工与返工数字复述处境，不先背单件流定义；一次最多问 1 个必要问题。流程映射与工作纸见 [references/lean-small-batches.md](references/lean-small-batches.md)。

1. **画出交付流程并量化批大小、WIP 与反馈延迟**　输入：`release_practice`、`batch_pain`、最近 2 次发布的交接与返工记录 → 输出：`batch_map`（各阶段批大小、等待时长、在制项数 WIP、返工轮数、从假设成形到拿到用户反馈的总延迟）+ 一句话瓶颈诊断。
   - 依据 R1–R2、R6–R7，把藏在 backlog 与脑子里的隐形 WIP 全部摊开；无记录时用最近 2 次工单日期估算并标“估”。
   - 🔴 **CHECKPOINT**：`batch_map` 中的批大小、等待与返工数字是否已获用户确认？未确认前不下“批次过大”结论。

2. **切出“下一个最小可反馈纵向切片”**　输入：待验证假设/功能清单、步骤 1 批大小 → 输出：`slice_card`（唯一假设、贯穿设计—工程—真实用户的最小切片、对象、观察信号、期限 ≤ 1–2 周、停止阈值）。
   - 依据 R3–R4、R9，只切“能最快拿到可判定信号”的最小块；功能切不开时改做手工/代办测试并路由 `lean-minimum-viable-product`。

3. **把推式改成假设拉动（Pull）并设 WIP 硬上限**　输入：现有排期、backlog、各岗位 WIP、实验清单 → 输出：`pull_board`（统一“假设→实验→最小切片”队列 + WIP 上限 + 本周停掉项）。
   - 依据 R8–R10，由假设而非部门排单或客户点名拉动工作；默认每个学习目标 ≤ 1 个在制切片、团队同时 ≤ 2–3 个实验，超限即冻结新开项。
   - 🔴 **CHECKPOINT**：是否写死了 WIP 上限与“本周停掉什么”？没有上限的拉式只是换名目的推式，退回补齐。

4. **建立产品免疫系统与质量护栏**　输入：现有自动测试、业务监控、回滚能力、发布流程 → 输出：`guardrail_card`（核心“金钱路径”自动冒烟检查、业务健康监控阈值、自动/人工回滚触发、通知对象、冻结后续变更规则）。
   - 依据 R12，无自动化时先补 3 项人工 smoke check + 回滚演练 + feature flag 小范围发布，并把自动化列入换型投资（R11）。
   - 🛑 **STOP**：团队要求“先上线、质量以后补”且无回滚能力 → 停止提速，先补最小免疫护栏；涉不可逆/合规/医疗/硬件安全上线决定交专业负责人拍板。

5. **按反馈延迟定发布节奏并启动首批试点**　输入：步骤 1–4 输出、团队承载能力 → 输出：`cadence_plan`（发布节奏、首轮试点日、2 周复盘日、五项基线指标：批大小/反馈延迟/WIP/返工率/回滚率）。
   - 依据 R3，严禁机械照抄“每天发 50 次”，按“每轮是否产生可判定学习”定节奏。

6. **两周复盘并决定保持、继续缩批或投资换型**　输入：首轮小批量五项数据、团队反馈 → 输出：`next_cycle`（保留项、调整项、下轮只改 1 个变量、换型重构投资项）。
   - 依据 R11，换型成本高时投资工具、接口解耦与自动化，绝不靠催工程师加班解决。
   - 🔴 **CHECKPOINT**：复盘是否核对反馈延迟、回滚率与有信号实验数三项？若批次变小但反馈更慢，先查交接等待而非继续切碎。

**一步工作纸与可行动指标（默认起点，补充）**

```text
最大批量瓶颈：__ 阶段（每批 __ 项；WIP __ 项；返工 __ 轮；反馈延迟 __ 天）
最小可反馈切片：假设 __｜切片 __｜对象 __｜信号 __｜期限 __｜停止阈值 __
拉式规则（R8–R10）：WIP 上限 __｜本周停掉 __
质量护栏（R12）：核心路径检查 __｜业务监控阈值 __｜回滚触发 __｜冻结规则 __
首轮发布日 __｜2 周复盘日 __｜下轮换型投资（R11）：__
```

| 指标 | 算法 | 默认阈值 / 判读 | 越线动作 |
|---|---|---|---|
| 批大小 | 每次跨阶段交接的功能/改动数 | 默认 1 个学习单元；> 2 且无独立反馈 → 切 | 切到最小可反馈块 |
| 反馈延迟 | 假设成形到看到真实用户行为天数 | 默认 ≤ 2 周（R3–R4） | 定位最大等待/交接段 |
| WIP | 已开始未交付/未验证项数（R6–R7） | 每学习目标 ≤ 1，团队 ≤ 2–3 | 冻结新开项，先收尾或弃掉 |
| 回滚/变更失败率 | 导致回滚或急修发布 ÷ 总发布 | 默认 ≤ 10% | > 10% 先回步骤 4 补护栏 |
| 每周有信号实验数 | 拿到可判定反馈的实验数 / 周 | ≥ 1 | 为 0 则回步骤 2 重切学习单元 |

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把小批量当发布频率 KPI | “老板要求每天发 10 次”，团队刷发布却不看反馈 | 按 R3–R4 把指标换回反馈延迟与每周有信号实验数 |
| 为提速砍掉质量护栏 | “先上线，bug 以后补”，无监控无回滚 | 按 R12 停止加速，先补 3 项核心路径检查、业务监控与回滚冻结 |
| 把客户点名当拉动信号 | 客户/老板要什么就直接排期进开发 | 按 R10 改写成待检验假设由实验拉动；合同硬约束单列 |
| 陷入大批量死亡螺旋 | “再加一个功能/再修一个 bug 一起发” | 按 R5 设批大小与 WIP 上限，只发当前最小学习单元 |
| 切得太碎却拿不到信号 | 每个按钮改动都单独实验，毫无可判定反馈 | 合并为一个能检验完整假设的学习单元并配明确指标 |
| 设计与工程分部门接力返工 | 文档交接来回改五六轮，隐形 WIP 越堆越高 | 按 R1、R11 试点设计+工程并肩做一个功能的单件流 |

**如果 X 失败 → Y**：
- **如果缺少历史周期、返工率或交接耗时记录** → 用最近 2 次发布的日期与工单回填估算并标“估”，下次发布前补测，不编造基线。
- **如果用户要求替其拍板上线、砍项目、裁人或定预算** → 停在批量与反馈结构层，说明经营与人事决定归用户与专业负责人。
- **如果问题实际属于转向决策、增长引擎、五问根因或创新沙盒** → 路由 `lean-pivot-or-persevere`、`lean-engines-of-growth`、`lean-five-whys` 或 `lean-innovation-sandbox`。
- **如果引文或书中案例（IMVU/SGW/Wealthfront/iPhone 4）核验未命中** → 回查 `sources/lean-startup.txt` 与 [references/lean-small-batches.md](references/lean-small-batches.md)，删改未核表述。
- **如果发布涉及医疗、硬件安全、金融合规或不可逆线上变更且无回滚手段** → 立即触发安全分流，停止提速上线，先补合规评估、安全验证与回滚预案。

**边界规则**：
1. 本 skill 只做批量、WIP、拉式、反馈回路与质量护栏的诊断与设计，不替用户做经营、财务或法律决定。
2. 小批量是手段，唯一目的是更快、更早、更省地从客户学到真相（R3–R4）。
3. 换型成本通过重构与工具投资降低（R11），不靠压榨工时或牺牲质量换速度（R12）。

**自查清单**：
- [ ] 已画出各阶段批大小、隐形 WIP 与总反馈延迟，并定位最大瓶颈（R2、R6–R7）？
- [ ] 已切出 1 个贯穿端到端的最小可反馈纵向切片（R9）？
- [ ] 已切换为假设拉动并设明 WIP 上限与本周停掉项（R8、R10）？
- [ ] 已落实核心路径检查、业务监控、回滚与冻结规则组成的免疫护栏（R12）？
- [ ] 节奏指标绑定反馈延迟与有信号实验数，未把发布次数当 KPI（R3–R4）？

## 📖 练习手册

1. **信封练习（10 分钟）**：拿 100 个信封分别按“先折 100 封再装”与“一次一个”列步骤，标出单件流省掉的排序、搬运与返工（R1）。
2. **WIP 盘点（15 分钟）**：列出手上“已开始未交付/未验证”的全部半成品，每项标明卡在哪个阶段、等谁（R6–R7）。
3. **批量基线测量**：记下下次发布的批大小、各阶段等待天数与反馈日期，算出总反馈延迟基线。
4. **换型投资清单（20 分钟）**：列出 3 个降低小批量成本的工具/自动化/重构项，按省时排序并选 1 个两周内落地（R11）。

## 🚫 反例黑名单（不要做的事）

1. **把“小批量”曲解为“每天必须发 50 次”**：R3 明确重点是更快穿过学习闭环，必须改看反馈延迟与有信号实验数。
2. **喊着“先上线、质量以后补”跳过护栏**：缺陷会以回滚与投诉反噬，必须先建最小产品免疫系统（R12）。
3. **把“客户要什么就做什么”当拉式生产**：R10 明确拉动工作的是关于客户的假设，不是客户口头点单。
4. **把每个微小改动都拆成无信号的碎片实验**：无反馈即非学习单元，必须按“最快拿到可判定信号”切块。
5. **靠催工程师加班来缩短发布周期**：R11 明确换型靠重构工作与投资工具，而非催人更快。
6. **认为大版本更专业而不断往里塞需求**：无物理上限会诱发大批量死亡螺旋（R5），必须设批大小与 WIP 上限。
7. **发完版本就结束、反馈拖到下周再看**：无测量即无学习，必须在发布前写死观察信号与 48 小时复盘机制。

## 灰色地带

- **无自动化/监控的小团队**：先用 3 项人工 smoke check、书面回滚步骤与每周 3 项核心指标起步，逐月补自动化。
- **物理、硬件与强合规产品**：不照抄软件日更，按 R11 投资换型能力并选最小可行发布单元（如 SGW 的 3 天原型）。
- **老板强制要求“每天发 N 次”**：接住“更快更稳”目标，用 R3–R4 把口径切到反馈延迟 + 有信号实验数 + 回滚率；已具备高频能力则保持。
- **固定审核/开模成本高**：可将共同检验同一条假设的改动合成 1 个学习单元，不机械追求最小。
- **一两人的极小团队**：一次“发布”可以是一次客户演示或手工服务测试，仍按 1 个学习单元计批大小。
- **WIP 上限过紧导致空转**：按瓶颈等待时间适度调高上限，上限用于消除隐形积压而非制造闲置。
