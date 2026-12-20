---
name: mindset-leadership-culture
description: 当管理者或团队负责人想诊断组织是在「培养能力」还是在「逼人自证」、排查人才心态（talent mind-set）引发的隐瞒错误与群体思维（groupthink）时使用（触发词：组织文化、人才心态、团队不敢说真话、groupthink、群体思维、奖励明星还是团队、残酷老板、领导力培养）。依据《Mindset》第5章给组织文化照 X 光、定位 groupthink 机制并落到本周最小干预动作；不替代业务/法务判断，不处理职场骚扰与违法维权。
input_schema:
  required: [org_context, observed_practice, role]
  optional: [team_size, recent_failure_handling, leader_self_report]
output_schema:
  primary:
    mindset_audit: string
    risk_mechanism: string
    intervention: string
  secondary: [groupthink_check, leader_development_view, cautions]
---

# 组织心态审计：你的公司是在培养人，还是在逼人自证？

**来源**：《Mindset: The New Psychology of Success》第5章 BUSINESS: MINDSET AND LEADERSHIP ｜ 证据等级：firsthand ｜ 速查表与实操工作纸：[references/mindset-leadership-culture.md](references/mindset-leadership-culture.md)

## 触发条件

**应该触发**：
- 管理者说「我们高薪挖了一批聪明人，结果没人愿意认错、没人敢说真话」
- 团队「开会一致沉默、散会私下抱怨」，想排查是不是文化机制出了问题
- 负责人纠结「到底该奖励明星个人，还是奖励团队协作」
- 招聘或晋升时纠结「要不要只看名校光环和天生聪明」
- 观察到自己或上级靠公开贬低下属来维持权威，想看清背后机制

**不应触发**：
- 改写某一句具体的表扬或批评话术 → 走 `mindset-process-praise`
- 诊断「我个人此刻在证明自己还是在发展」 → 走 `mindset-reaction-diagnosis`
- 审计团队是不是在口头「表演成长型」 → 走 `mindset-false-growth-check`
- 纯业务、财务、税务或合规决策，与组织心态文化无关
- 出现职场霸凌、性骚扰、歧视或违法实况 → 先走 B 节安全兜底，转向 HR/法务/合规与心理支持，不做心态说服

## R：原文锚点

1. "This ‘talent mind-set’ is the new orthodoxy of American management."（《Mindset》第5章 ENRON AND THE TALENT MINDSET）
2. "It created a culture that worshiped talent, thereby forcing its employees to look and act extraordinarily talented."（《Mindset》第5章 ENRON AND THE TALENT MINDSET）
3. "These were not the larger-than-life, charismatic types who oozed ego and self-proclaimed talent."（《Mindset》第5章 ORGANIZATIONS THAT GROW）
4. "they use it as an engine of growth—for themselves, the employees, and the company as a whole."（《Mindset》第5章 GROWTH-MINDSET LEADERS IN ACTION）
5. "The members of the growth-mindset groups were much more likely to state their honest opinions and openly express their disagreements as they communicated about their management decisions."（《Mindset》第5章 A STUDY OF GROUP PROCESSES）
6. "It’s hard for courage and innovation to survive a companywide fixed mindset."（《Mindset》第5章 Brutal Bosses）
7. "leaders are made, not born, and made more by themselves than by any external means."（《Mindset》第5章 ARE LEADERS BORN OR MADE?）
8. "Create an organization that prizes the development of ability—and watch the leaders emerge."（《Mindset》第5章 ARE LEADERS BORN OR MADE?）

## I：核心解释

1. **「人才心态」是组织级的固定型思维**：把公司成败归因于崇拜「天生天才」（R1），会逼迫员工把精力花在「看起来极其聪明」上（R2），最终像 Enron 一样没人敢承认缺陷、公司丧失自我纠错能力。
2. **成长型组织把公司当成长引擎，而非个人纪念碑**：从优秀到卓越的领导者不是自带光环的强人（R3），他们把组织当成自我、员工与公司共同成长的引擎（R4）。
3. **组织心态直接决定会议质量**：把管理能力看成可发展的团队，成员更敢表达真实观点与公开分歧（R5）；反之则怕丢面子、滑向 groupthink。
4. **残酷老板会把恐惧传染成全公司固定型**：靠羞辱威慑管理会让全员切换到「怕被评判」模式，勇气与创新难以存活（R6）。
5. **领导者是造就的，不是天生的**：领导力更多靠后天自我锻造（R7）；要让领导者涌现，先建一个珍视能力发展的组织（R8）。

## A1：来源应用

- **Wood & Bandura 心态说明书实验（第5章）**：对照组织发出的实际信号——是在告诉员工「任务用于测量你的底层天赋」，还是「管理技能靠练习与反馈养成」。
- **成长型领导者五项标杆动作（Gerstner / Welch / Mulcahy）**：① 打开全员直达的反馈通道；② 关掉精英小圈子（解散特权委员会）；③ 清理业绩达标但破坏文化的「残酷老板」；④ 奖金从「明星个人」转向「团队整体与创意共享」；⑤ 既讲冷酷事实，又保护员工成长与士气。
- **Groupthink 四大成因（第5章 GROUPTHINK VERSUS WE THINK）**：把领导神化 / 团队自封特殊天赋 / 压制异议 / 为取悦领导而附和。

## A2：典型触发场景

- 高薪挖来的高绩效团队开会鸦雀无声，真问题全在茶水间发酵
- 公司只重奖「明星个人」，跨部门协作没人愿意干
- 上级靠公开贬低、挑动下属互相比较来「保持危机感」
- 招聘只卡名校与光环，进来的人却怕犯错、互相甩锅
- 一次项目失利后全员忙着找替罪羊，没人做真实复盘

## E：执行步骤

先打开组织审计工作纸 [references/mindset-leadership-culture.md](references/mindset-leadership-culture.md)，按以下 5 步推进：

1. **收集组织的「实际心态说明书」**
   输入：近期的招聘口径、绩效晋升标准与最近一次失败的处理原话（`org_context`、`observed_practice`、`recent_failure_handling`） → 输出：一句定性结论（`mindset_audit`：组织实际发出的信号是「崇拜天生天才/自证（R1、R2）」，还是「珍视能力发展（R4、R8）」）。
   - 🔴 **CHECKPOINT（事实证据检验）**：若用户只给情绪评价（「公司很 toxic / 很官僚」），必须追问最近一次失败里谁被表扬、谁被罚、原话是什么；拿不出具体事件 → 转 B 节「只有情绪没有事件」分支。

2. **对照五项标杆给文化照 X 光**
   输入：步骤 1 的事实证据 → 输出：工作纸 [references/mindset-leadership-culture.md](references/mindset-leadership-culture.md) §B 五栏对照表（对话通道 / 精英主义 / 残酷老板 R6 / 奖励对象 / 失败复盘），标出当前最突出的风险机制（`risk_mechanism`）。
   - 若用户说「我们就是无可救药的固定型公司」，立即纠偏——Welch 是先在自己身上根除固定型再改组织，审计是起点不是判决书。

3. **排查 Groupthink 与真实分歧度**
   输入：团队最近一次重大决策的讨论经过 → 输出：`groupthink_check`（判定属于 we think 还是 groupthink，对照 R5 并指认命中 A1 四大成因中的哪一项）。
   - 🔴 **CHECKPOINT（虚假一致警报）**：若用户说「我们开会都很和谐，从没分歧」，标记为高危信号，追问「上一次有人公开反对一号位是什么时候、后来发生了什么」。

4. **锁定本周 1 个最小干预动作**
   输入：步骤 2–3 定位出的核心卡点 → 输出：唯一一个本周可落地的干预动作（`intervention`：如在决策会指定反对派 devil's advocate / 组织正反两方辩论 / 启用匿名提问并公开回应 / 把本次项目奖金从单人改为团队共享）。
   - 🔴 **CHECKPOINT（单点约束与角色匹配）**：若用户想一口气改造全公司，立即收缩到其职权（`role`）可控的 1 个动作；若为中层或一线员工，只落到自己带的小组或自己可控的会议流程，不让个人背全公司的账。

5. **校准人才观与领导力培养口径**
   输入：现有招聘与晋升标准 → 输出：`leader_development_view`（把「找天生好苗子」改写成「怎么在当前团队里创造发展土壤让领导者冒出来」，依据 R3、R7、R8）。

> **输出纪律**：先给 2–3 句结论速览（组织实际说明书 + 最大风险机制 + 本周唯一干预动作），再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 只有情绪没有事件 | 「我们公司就是有毒、固定型」，给不出具体案例 | 停在步骤 1，先补齐最近一次失败处理的经过与原话，不套框架 |
| 把审计当批斗武器 | 拿「你是固定型老板」去公开攻击上级或同事 | 立即叫停：引 R3/R4 说明本工具只审计「奖励什么行为」，只落到自己可控的那一半 |
| 把成长型变成新 KPI | 团队表面背诵成长型口号，私下仍怕认错 | 点出这是换皮固定型，直接分流到 `mindset-false-growth-check` |
| 用文化解释一切经营问题 | 拿心态掩盖产品定位失败、现金流断裂或财务造假 | 明确切割：心态只解释「为什么人不学、不说真话（R5、R6）」，不替代业务与法务判断 |
| 职场霸凌、骚扰或违法 | 存在人身羞辱、打击报复、性别/年龄歧视或违法合规问题 | 🛑 停止心态说服，直接指向 HR、工会、法务与心理援助资源 |

**如果 X 失败 → Y**：
- 如果出现职场霸凌、性骚扰、歧视、打击报复或违法行为 → 立即停止心态审计，转向人身安全、取证与 HR/法务/心理支持渠道。
- 如果用户给不出任何具体招聘、会议或失败处理事实 → 退回步骤 1 补事实，不凭空下结论。
- 如果用户要求用本框架预测营收、融资或股价 → 明确声明边界，不作商业结果承诺。
- 如果用户问的是单句表扬/批评话术 → 分流到 `mindset-process-praise`；问个人受挫读法 → 分流到 `mindset-reaction-diagnosis`。

**边界规则**：
1. **只审机制与奖励，不判人格**：不给任何高管或员工贴「固定型人格」标签。
2. **一次只动一个点**：所有真实文化转变都从管理者自身和 1 个具体机制开始，不许诺一次性重塑全公司。
3. **不替代业务与法务决策**：不保证业绩增长、融资成功或组织零流失。
4. **安全兜底**：若用户正遭受职场霸凌、骚扰或高压报复导致严重心理困扰，停止心态说服，优先安全与现实资源（HR、法律援助），并指向当地心理援助资源（中国大陆可拨 **12356** 或 **010-82951332**，紧急拨 **110 / 120**）。

**自查清单**：
- [ ] 已用至少 1 件具体事件说明组织实际在奖励自证还是成长（R1、R2、R8）
- [ ] 已完成五项文化 X 光对照，并定位了 groupthink 成因（R5、R6）
- [ ] 本周干预动作唯一、具体且落在自身职权范围内
- [ ] 审计聚焦于「机制与我可控的一半」，未变成人身攻击或贴标签
- [ ] 已确认无职场霸凌、骚扰、违法或重度心理危机需要优先分流

## 📖 练习手册

1. **五格文化 X 光卡**（对应工作纸 §B）：列出「对话通道 / 精英主义 / 残酷老板 / 奖励对象 / 失败复盘」五格，每格填 1 条本周真实证据与 1 条成长型替代做法。
2. **从自己开始（Welch 练习）**：写下自己最近一次在会议中「下意识护面子/压掉异议」的瞬间，重写一句如果把能力看成可发展（R5、R7）当时会问的话。
3. **一次会议的反对派实验**：在下一次关键决策会中提前指定 1 位 devil's advocate 专找风险，会后公开感谢其提出的最尖锐问题。

## 🚫 反例黑名单（不要做的事）

1. 把「你是固定型领导」当攻击武器去贴上级或同事标签。
2. 把 Enron、Iacocca 等案例讲成八卦嘲讽，而不是提取「崇拜天赋 → 掩盖缺陷（R2）」的组织机制。
3. 把「成长型文化」做成新绩效口号，逼员工表演热爱犯错。
4. 用「文化心态」为经营造假、职场霸凌或违法违规洗白。
5. 要求一线员工或中层独自背负全公司文化改造的责任。

## 灰色地带

- **创始人真心偏好强人明星文化**：不强行说教，把「崇拜天才导致无人说真话、创新枯竭（R2、R6）」的延迟代价摆清，选择权留给决策者。
- **短期业绩靠恐惧驱动且暂时亮眼**：先指出恐惧驱动的代价常以核心人才流失与创新萎缩的形式延迟爆发（R6），再按其风险承受度讨论是否试点 1 个小团队。
- **用户只是普通员工、改不了公司大盘**：把动作严格收口在自己可控的一半（如在个人周报主动写复盘与求教、在小组内建立安全讨论氛围），不制造无力感。
- **需要同时做硬性绩效淘汰**：参照 Mulcahy 与 Welch 案例，成长型文化不等于烂好人——清晰标准与淘汰破坏价值观者，与「不羞辱人、重视培养」并行不悖。
