---
name: lean-waste-not
description: 不浪费：别让“精益/敏捷”变成新伪科学。当用户问“怎么避免 MVP、快速迭代变成口号”“团队用毛指标高亮图宣称成功”“用‘我们学到了’掩饰没结果”“出了事故要不要放慢、加大预防”时使用。分清“高效做错事”与“高效做对事”，用理论预测变更结果，把学习转成下一轮可验证；只作体检与验证设计，不提供投资/财务/法律意见（书里的 LTSE 等主张只作观点介绍）。
input_schema:
  required: [observed_practice, suspected_theater, goal]
  optional: [metrics_used, change_proposal, org_context]
output_schema:
  primary: {pseudoscience_verdict: string, waste_diagnosis: string, verification_plan: string}
  secondary: [system_vs_people_note, theory_check, cautions]
---

# 不浪费：防止“精益创业”退化成伪科学

**来源**：《The Lean Startup》第13章 Epilogue: Waste Not（Part Three ACCELERATE）；理论/变更部分兼取第12章 Innovate, Becoming the Status Quo｜全表速查与工作纸：[references/lean-waste-not.md](references/lean-waste-not.md)｜证据等级：firsthand。R 节 12 条英文句逐字取自 `sources/lean-startup.txt`；未标原文的阈值、样本线与节奏均标“（补充）”。

## 触发条件

**应该触发**：
- “我们每周都在讲快速迭代、MVP，但复盘时每个人只能说学到了很多，业务指标没变。这是不是自嗨？”
- “团队拿着毛指标的高亮折线图说‘看，我们成功了’。”
- “每次失败都说‘我们学到了’，但看不出学到了什么，下一轮行为也不变。”
- “出了事故后团队决定任何改动都要三层审批、每周只发一次，这是不是更稳？”
- “怎么避免我们把 MVP / pivot / 快速迭代做成口号或表演？”
- “你凭什么说精益那套一定行？怎么知道新流程是帮忙还是添乱？”

**不应触发**：
- 问“多久发一版、怎么拆批次” → `lean-small-batches`。
- 问增长为什么停了、增长引擎选哪个 → `lean-engines-of-growth`。
- 问“同一个问题反复出现怎么查根因” → `lean-five-whys`。
- 问内部创新团队怎么搭、怎么隔离 → `lean-innovation-sandbox`。
- 问“该不该转向/坚持、怎么开转向会” → `lean-pivot-or-persevere`。
- 问“什么算经证实的认知、怎么盘点学习” → `lean-validated-learning`。
- 要投资、上市、财务或法律意见（含 LTSE 类主张） → 不在本 skill，提示找专业人士。

## R：原文锚点

**R1.** "The big question of our time is not Can it be built? but Should it be built?"（第13章 Epilogue: Waste Not，章首）

**R2.** "There is surely nothing quite so useless as doing with great efficiency what should not be done at all."（第13章 Epilogue: Waste Not，章首，书中引 Peter Drucker）

**R3.** "This waste comes not from the inefficient organization of work but rather from working on the wrong things—and on an industrial scale."（第13章 Epilogue: Waste Not，章首）

**R4.** "Anytime a team attempts to demonstrate cause and effect by placing highlights on a graph of gross metrics, it is engaging in pseudoscience."（第13章 Epilogue: Waste Not，Product Development Pseudoscience）

**R5.** "Anytime a team attempts to justify its failures by resorting to learning as an excuse, it is engaged in pseudoscience as well."（第13章 Epilogue: Waste Not，Product Development Pseudoscience）

**R6.** "If learning has taken place in one iteration cycle, let us demonstrate it by turning it into validated learning in the next cycle."（第13章 Epilogue: Waste Not，Product Development Pseudoscience）

**R7.** "Only by building a model of customer behavior and then showing our ability to use our product or service to change it over time can we establish real facts about the validity of our vision."（第13章 Epilogue: Waste Not，Product Development Pseudoscience）

**R8.** "We cannot afford to have our success breed a new pseudoscience around pivots, MVPs, and the like."（第13章 Epilogue: Waste Not，Product Development Pseudoscience）

**R9.** "Can we use the theory to predict the results of the proposed change? Can we incubate the change in a small team and see what happens? Can we measure its impact?"（第12章 Innovate，Becoming the Status Quo）

**R10.** "Learning to tell the difference requires theory."（第12章 Innovate，Becoming the Status Quo）

**R11.** "You have to be able to predict the outcome of the changes you make to tell if the problems that result are really problems."（第12章 Innovate，Becoming the Status Quo）

**R12.** "Those who look to adopt the Lean Startup as a defined set of steps or tactics will not succeed."（第12章 Innovate，Becoming the Status Quo）

## I：核心解释

1. **泰勒的百年回声**：科学管理把“工作可以被自觉研究、改进”带进管理，但后世把它简化成时间动作研究、差别计件、把人当自动机器等僵化手法；精益制造纠正了其中一些，却继承了“科学地研究工作”的核心（第13章章首）。书里警告：精益创业的成功也可能催生围绕 pivot、MVP 的新伪科学（R8）；把精益当“一套固定步骤或战术”的人不会成功（R12）。
2. **当代最大的浪费是做错事**：21 世纪的产能远超“知道该造什么”的能力；问题从“能不能造”变成“该不该造”（R1）。最大的浪费不是把事做得低效，而是以工业规模在做错的事（R2、R3）。所以先问方向，再问效率。
3. **伪科学的两种长相**：① 在毛指标曲线上高亮一段来宣称因果（R4）；② 用“学习”为失败开脱（R5）。二者都绕开了真正的科学工作：建立客户行为模型，并证明产品/服务能随着时间改变这个行为（R7）。
4. **解药是下一轮的验证性学习**：如果这轮真的学到了东西，下一轮就把它变成经证实的认知（R6）；预先写下预测、指标、阈值，而不是事后挑数据或讲故事。
5. **变更也要用理论检验**：任何改进提案（包括“放慢、加审批、加大预防”）都先过三问：理论能预测结果吗？能在小团队孵化吗？能量出影响吗（R9）？能预测结果，才能判断新出现的问题是“真问题”还是新系统的过渡阵痛（R11）；区分特殊原因与系统原因需要理论（R10）。
6. **系统优先，人也重要**：泰勒原话在“系统必须优先”之后紧接着说，这绝不意味着伟人不需要；任何好系统的第一目标应是培养一流的人（第13章 Putting the System First: Some Dangers）。把科学管理读成“不需要优秀的人”是误读；僵化系统会丢掉一线工人的适应性、创造力与智慧。
7. **过渡期会先变差**：从职能卓越改成验证性学习，会让习惯“整天忙着本职”的专家感到效率下降；旧系统的成本看不见，新系统的问题却触手可及。理论的价值在于提前说明这是已知的过渡代价，主动管理预期，而不是一有问题就怪新系统。
8. **本书主张的边界**：作者提出 LTSE（长期证券交易所）等构想，属于书中的观点转述，不构成投资、上市或财务意见。

## A1：来源应用 — 书里的具体做法

- **“产品开发伪科学”**：书里批评三种表现——成功剧场（选择性找支持自己愿景的数据，而不是把愿景交给真实实验）；隐身模式制造“没有数据、没有客户反馈、没有外部问责”的无限实验区；把“学习”当失败借口，却不把学习变成下一轮验证（第13章 Product Development Pseudoscience）。
- **泰勒原话的完整语境**：作者特意引全：“In the past, the man has been first; in the future, the system must be first.” 紧接着是 “This in no sense, however, implies that great men are not needed. On the contrary, the first object of any good system must be that of developing first-class men.” 他并指出，后来的管理者忘了这一点，导致系统僵化、只看计划与流程、不重视人（第13章 Putting the System First: Some Dangers）。
- **用理论预测变更**：书里举“把团队的生产力定义从职能卓越改成验证性学习”为例：职能专家习惯用“有多少时间在忙本职”衡量效率（程序员期望整天写代码），新流程会带来会议、交接和解释，短期生产力必然下降。作者说，如果事先知道这种损失是过渡的一部分，就能提前设预期、主动管理，而不是慌乱地退回旧系统（第12章 Becoming the Status Quo）。
- **Deming 的特殊/系统原因**：新流程出问题时，人总想把问题归咎于新系统；有时对、有时不对。要靠理论预测变更结果，才能判断问题是不是真问题（第12章 Becoming the Status Quo）。
- **LTSE**：作者提议设立 Long-Term Stock Exchange，让公司用创新核算报告内部创业进展、把高管薪酬与长期表现挂钩、用更高的交易成本与费用降低日内交易和价格波动，交换条件是更大的长期治理自由。它只是书里的政策主张，不是给个人的投资意见（第13章 THE LONG-TERM STOCK EXCHANGE）。

## A2：典型触发场景

- 团队把 MVP、敏捷、快速迭代挂在嘴上，却从不预先写下可被推翻的预测。
- 汇报里全是总注册、总收入的高亮折线，宣称“数据证明我们对了”。
- 每次没做成都说“我们学到了”，但下一轮产品和行为毫无变化。
- 一出事故就想“放慢、加大预防、回到大计划/多层审批”。
- 被问“凭什么说这套一定行”，只能举别人的成功故事。
- 新实验流程上线后出现短期生产力下降，团队要求退回旧方式；需要分清过渡代价与真问题。

## E：执行步骤

**先复述再分析**：开头用用户给的实践、指标与那句“我们学到了/我们要放慢”复述处境，不先背伪科学定义；一次最多问 1 个必要问题。双线体检与变更理论卡见 [references/lean-waste-not.md](references/lean-waste-not.md)。

1. **分清“高效做错事”与“低效做对事”**　输入：`observed_practice`、`goal`、当前资源分配 → 输出：`waste_diagnosis`（主要浪费类型 + 1–2 个“做错事”候选与客户价值证据）。
   - 依据 R1–R3，先问“该不该造”再问“造得快不快”；若停掉它对客户价值与学习无损，优先止损方向浪费而非加班提速。
   - 🔴 **CHECKPOINT**：是否拿出了客户价值证据来区分方向浪费与效率问题？无证据时先用 1 周记录每项工作促成了哪条验证。

2. **执行伪科学双线体检（A 线毛指标因果 + B 线学习借口）**　输入：`suspected_theater`、`metrics_used`、近期汇报与复盘材料 → 输出：`pseudoscience_verdict`（A 线 0–8 分 + B 线 0–8 分 + 对应原话/图表证据 + 风险判定：0–3 合格 / 4–5 需修复 / ≥ 6 高风险）。
   - 依据 R4–R5、R8，逐项核查 A1–A4（毛指标高亮归因、无对照、忽略混杂因素、结论先行）与 B1–B4（学习不可证伪、无客户行为、未转下轮验证、同类问题重复）。
   - 🔴 **CHECKPOINT**：双线打分是否均附原始汇报句或图表，且明确指向“论证方式”而非人身贴标签？

3. **把“我们学到了”改写为下一轮可验证预测**　输入：“学到了”原话、当前指标基线 → 输出：`verification_plan`（客户行为模型 R7 + 改动项 + 可观察指标 + 基线→目标阈值 + 期限 + 失败后动作）。
   - 依据 R6–R7，实验前写死失败判据并记日期；无基线先转 `lean-innovation-accounting` 或 `lean-minimum-viable-product`。

4. **用变更理论卡预测流程改动并在小团队孵化**　输入：`change_proposal`（如三层审批、降频发布）、现状基线、试点团队 → 输出：`theory_check`（预测收益、预测过渡成本、2–4 周小范围试点、停止/回滚线、Deming 特殊/系统原因三问）。
   - 依据 R9–R11，没有理论预测与小范围试点不得全面铺开；出现未预测的客户/安全问题或超预测过渡成本 25% 立即停下诊断（必要时转 `lean-five-whys`）。
   - 🔴 **CHECKPOINT**：试点是否已写死过渡成本预期、对照机制与回滚线？涉不可逆、合规或重大资金变更交专业负责人拍板。

5. **守住“系统优先，人也重要”的落地护栏**　输入：变更方案、受影响团队、`org_context` → 输出：`system_vs_people_note`（一线参与设计方式、过渡期预期支持、不用于惩罚个人的指标清单）。
   - 依据 R12，精益不是僵化固定步骤，好系统的第一目标是培养一流的人，严禁把员工当自动机器或借体检惩罚个人。
   - 🛑 **STOP**：用户索要裁员/投资/上市方案，或问“LTSE 股票值不值得买” → 立即停止，明确只做流程体检与验证设计，投资、上市与人事决策交持牌专业人士与管理层。

**伪科学双线体检与可行动指标速查**

| 线 | 编号 | 检查项（是=2，部分=1，否=0） |
|---|---|---|
| A 毛指标因果（R4） | A1–A2 | 展示总注册/总收入等毛数；在曲线高亮一段宣称因果且无预注册预测或对照 |
| A 毛指标因果（R4） | A3–A4 | 未排除季节/渠道/促销等混杂解释；结论先行只挑支持叙事的数据 |
| B 学习借口（R5） | B1–B2 | “学到了”不可证伪；无客户行为证据，只剩故事或“很努力” |
| B 学习借口（R6） | B3–B4 | 下一轮未转为验证实验；同类问题重复或客户行为毫无变化 |

| 指标 | 算法 | 默认阈值 / 判读 | 越线动作 |
|---|---|---|---|
| 伪科学红线分 | A/B 各 4 项 × 0–2 分，满分 8 | ≥ 6 高风险，按伪科学处置 | 回步骤 3 改写预测或补对照 |
| 学习转化率 | 已转下轮验证的学习 ÷ 宣称学习 | 目标 100%（R6） | 未转则删掉该“学习”宣称 |
| 变更预测覆盖率 | 有理论卡与试点的变更 ÷ 全部变更 | 目标 100%（R9） | 无理论卡禁全面铺开 |
| 过渡成本偏差 | 实际过渡成本 vs 变更前预测 | 超 25% 或出现未预测异常（R11） | 停止试点并回滚或诊断 |

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| MVP/pivot 退化成口号表演 | 天天喊敏捷与转向，却无任何预注册实验 | 按 R6、R8、R12 强制转成下一轮可证伪预测，否则判表演 |
| 毛指标高亮曲线宣称因果 | “总注册涨了，就是我们改版做的” | 按 R4 做 A 线审计，换可行动指标并补对照，拒绝补证则降为猜测 |
| 用“我们学到了”掩饰失败 | 复盘满是自我安慰，下轮行为零改变 | 按 R5–R6 做 B 线审计，写成可证伪预测并在下轮验证 |
| 用高效率掩盖工业规模做错事 | “大家忙疯了、交付效率极高”，但客户不用 | 按 R1–R3 先审方向“该不该做”，停掉无价值产出 |
| 一遇事故就全面加审批/降频 | 未经预测直接全员三层审批、每周只发一次 | 按 R9–R11 填变更理论卡并先做 2–4 周小范围孵化试点 |
| 把“系统优先”误读成去人性 | “流程第一、人可替换”，借体检搞裁员追责 | 回到泰勒完整原话（培养一流的人），停止人事处置并交 HR/管理层 |

**如果 X 失败 → Y**：
- **如果用户缺少汇报原图、复盘原话或指标基线** → 先用人工记录、邮件或订单截图建最小基线，缺项标 `[待核实]`，不凭印象打分。
- **如果用户要求给 LTSE 投资判断、上市方案或直接裁员名单** → 停在流程体检与验证设计层，明确 LTSE 仅为书内观点转述，投资/法律/人事交持牌专业人士。
- **如果问题实际属于小批次发布、五问根因、增长引擎、转向会议或经证实认知盘点** → 路由 `lean-small-batches`、`lean-five-whys`、`lean-engines-of-growth`、`lean-pivot-or-persevere` 或 `lean-validated-learning`。
- **如果引文或书中泰勒/Deming/LTSE 论述核验未命中** → 回查 `sources/lean-startup.txt` 与 [references/lean-waste-not.md](references/lean-waste-not.md)，删改未核内容。
- **如果强监管或安全关键场景的流程变更涉及真实安全/合规红线** → 立即触发安全分流，先做专业风险评估与合规审查，不盲目放开也不盲目加层。

**边界规则**：
1. 本 skill 只做“反伪科学 / 反浪费”体检与变更验证设计，不做商业、投资、财务、法律或上市决策。
2. LTSE 等书中构想只作观点转述，不构成任何投资意见。
3. “系统优先”不等于去人性，“科学”不等于僵化照抄步骤（R12）。

**自查清单**：
- [ ] 已先区分“做错事”与“低效做事”，优先处理方向浪费（R1–R3）？
- [ ] A/B 双线伪科学体检均有原话或图表证据支撑（R4–R5）？
- [ ] 每条“学到了”均已改写为带阈值、期限和客户行为模型的下一轮验证（R6–R7）？
- [ ] 流程变更已配理论预测、过渡成本预期、小范围试点与回滚线（R9–R11）？
- [ ] 守住一线参与、不惩罚个人、不代办投资/上市/裁员决策的边界（R12）？

## 📖 练习手册

1. **伪科学体检（15 分钟）**：翻出最近一次“成功汇报”，按 A/B 8 项打 0–2 分并附原话/图表，识别超过 4 分的高风险线。
2. **“我们学到了”改写（10 分钟）**：挑一句最像借口的话，改写成“下一轮改 __，指标 __ 从 __ 到 __，在 __ 前未达到就 __”。
3. **变更理论卡（20 分钟）**：为一项拟推的流程变更写出预测收益、过渡成本、试点团队、周期、指标与回滚线。
4. **双读泰勒（10 分钟）**：分别写出“系统优先”与“培养一流的人”在团队中的具体落地动作，检查二者是否冲突。

## 🚫 反例黑名单（不要做的事）

1. **把 MVP、敏捷、pivot 当口号却无任何可验证实验**：违背 R8、R12，必须立刻写出下一轮可证伪预测。
2. **指着毛指标高亮折线宣称因果成功**：R4 明确这是典型伪科学，必须换可行动指标并加对照与行为模型（R7）。
3. **用“我们又学到很多”为连续失败开脱**：R5 明确把学习当借口即伪科学，必须按 R6 转为下轮验证。
4. **拿“效率很高、大家很忙”掩盖方向错误**：R2–R3 警示高效做错事是最大浪费，必须先问“该不该造”（R1）。
5. **把“系统优先”曲解为“流程第一、人可替换”**：违背培养一流人才的原意，必须让一线参与并保留判断空间。
6. **一遇事故就未经预测全面加三层审批、降频发布**：违背 R9–R11，必须先填变更理论卡并在小团队试点。
7. **把书中 LTSE 构想当个人投资意见，或把精益当固定招式照抄**：R12 明确照抄必败，投资与上市决策必须交持牌专业人士。

## 灰色地带

- **转型阵痛期 vs 真伪科学**：先用理论写下预期过渡成本（R11）；实际在预测内且先行指标改善则继续观察，超出即停下诊断。
- **强监管与安全关键场景的控速**：书里批评盲目加审批不等于否定真实安全风控，须先做专业风险评估再小范围试点。
- **诚实面对失败 vs 组织问责**：诚实用于学习，违纪或失职按组织制度独立处理，本 skill 不出人事处置方案。
- **早期探索缺乏清晰指标**：可保留为“探索性”并设预算与连接回核心假设的期限，严禁包装成经证实认知。
- **LTSE 类政策主张**：仅作书内观点介绍，不作任何投资、上市或财务指导。
- **小团队无正式数据看板**：先用人工记录、客户邮件与订单截图建最小基线，不因无系统就凭感觉宣称因果。
