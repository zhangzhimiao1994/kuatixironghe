---
name: lean-innovation-sandbox
description: 触发词：公司变大后创新变少、内部创业团队怎么搭、要不要搞秘密团队／skunkworks、创新者卡在维护老产品上、内部创新怎么考核激励、母公司怕被新业务拖累。用组合思维、三条结构属性与“影响受限、方法不受限”的创新沙盒，让颠覆式创新在明处可持续；不给具体股权、薪酬、法律方案。
input_schema:
  required: [org_context, innovation_goal, blockers]
  optional: [team_authority, incentives, parent_concerns]
output_schema:
  primary: {structure_gaps: string, sandbox_design: string, portfolio_plan: string}
  secondary: [accountability_model, reintegration_path, cautions]
---

# 内部创新沙盒：让颠覆式创新在明处、可持续地发生

**来源**：《The Lean Startup》第 12 章 Innovate｜证据等级：firsthand。R 节 12 条英文句逐字取自 `sources/lean-startup.txt`；未标原文的周期、客户占比与评分门槛均标“（补充）”。

**输出形状**：先用三条结构属性找出组织缺口 → 画四类工作的组合图 → 用“范围、时限、客户上限、统一指标、急停规则”做一张明处沙盒章程 → 配跨职能团队与有终审权的负责人 → 用创新核算问责 → 设计成功后的扩展、并入与人才去处。

**配套工作单**：[references/lean-innovation-sandbox.md](references/lean-innovation-sandbox.md)（三属性体检、七条规则核对、沙盒章程、标准报告与并入清单）。

## 触发条件

**应该触发**：
- “公司 800 人，老板想搞新业务，但总被老产品的预算、KPI 和审批压死。”
- “有人提议先秘密组个 10 人团队，做成了再让总部知道，值不值得？”
- “内部创新团队该给多少自治、预算、期限和客户范围？”
- “公司不给股权，怎么让内部创新团队像创始人一样对结果负责？”
- “我是创新者，却被卡在维护成熟产品上；创业在组织里算不算一条职业路径？”
- “我们同时有研发、增长、优化、老系统维护，资源与指标一团乱，怎么组合管理？”

**不应触发**：
- 只问“多久发一版、批次是否太大” → `lean-small-batches`。
- 只问“增长为什么停了、该看哪个引擎” → `lean-engines-of-growth`。
- 只问“同一个问题为何反复出现” → `lean-five-whys`。
- 只问“这个实验怎么设计判据、怎么记同期群” → `lean-experiment-as-product`／`lean-innovation-accounting`。
- 要具体期权比例、薪酬包、劳动合同或监管申报方案 → 先给本 skill 的结构诊断，再明确交专业 HR／法务／薪酬顾问；不代拟具体方案。

## R：原文锚点

1. “Internal or external, in my experience startup teams require three structural attributes: scarce but secure resources, independent authority to develop their business, and a personal stake in the outcome.” — Chapter 12: Innovate · How to Nurture Disruptive Innovation
   中译：无论内部还是外部，创业团队都需要三条结构属性：稀缺但有保障的资源、独立发展业务的权力、对结果的切身利益。
2. “How can we protect the parent organization from the startup?” — Chapter 12: Innovate · Protecting the Parent Organization
   中译：我们该如何保护母公司，免受（内部）创业团队的冲击？
3. “My suggested solution is to create a sandbox for innovation that will contain the impact of the new innovation but not constrain the methods of the startup team.” — Chapter 12: Innovate · Creating an Innovation Sandbox
   中译：我的建议是建一个创新沙盒：容纳新创新的影响，但不限制创业团队的方法。
4. “The challenge here is to create a mechanism for empowering innovation teams out in the open.” — Chapter 12: Innovate · Creating an Innovation Sandbox
   中译：这里的挑战是建立一种机制，让创新团队在明处获得授权。
5. “Hiding from the parent organization can have long-term negative consequences.” — Chapter 12: Innovate · Protecting the Parent Organization
   中译：向母公司隐瞒，会带来长期负面后果。
6. “Any team can create a true split-test experiment that affects only the sandboxed parts of the product or service (for a multipart product) or only certain customer segments or territories (for a new product).” — Chapter 12: Innovate · Creating an Innovation Sandbox
   中译：任何团队都可以做真正的拆分实验，只要只影响沙盒内的产品或服务部分，或只影响特定客群/区域。
7. “Every team that works inside the sandbox and every product that is built must use the same metrics to evaluate success.” — Chapter 12: Innovate · Creating an Innovation Sandbox
   中译：沙盒内每个团队、每个做出来的产品，都必须用同一套指标评估成败。
8. “Any team that creates an experiment must monitor the metrics and customer reactions (support calls, social media reaction, forum threads, etc.) while the experiment is in progress and abort it if something catastrophic happens.” — Chapter 12: Innovate · Creating an Innovation Sandbox
   中译：做实验的团队必须在进行中监控指标和客户反应，一旦出现灾难性情况就中止。
9. “Whenever possible, the innovation team should be cross-functional and have a clear team leader, like the Toyota shusa .” — Chapter 12: Innovate · Creating an Innovation Sandbox
   中译：只要可能，创新团队应是跨职能的，并有一位清晰的负责人，像丰田的 shusa（主查）。
10. “Unlike in a concept test or market test, customers in the sandbox are considered real and the innovation team is allowed to attempt to establish a long-term relationship with them.” — Chapter 12: Innovate · Creating an Innovation Sandbox
    中译：与概念测试或市场测试不同，沙盒里的客户被当作真实客户，创新团队可以尝试与他们建立长期关系。
11. “In fact, entrepreneurship should be considered a viable career path for innovators inside large organizations.” — Chapter 12: Innovate · Entrepreneur Is a Job Title
    中译：事实上，在大组织内部，创业应被视为创新者一条可行的职业路径。
12. “However, all companies engage in all four phases of work all the time.” — Chapter 12: Innovate · Cultivating the Management Portfolio
    中译：然而，所有公司其实一直在同时进行全部四类工作。

## I：核心解释

1. **组合思维，而非“创新还是守成”的二选一。** 公司变大不一定失去创新力。只要管理哲学改变，成熟公司可以同时照顾现有客户与寻找新客户、经营现有业务与探索新商业模式。四种工作不是四个部门的名号，而是同时存在的组合（R12）：新增长/创新、成长、优化、成本与遗留业务。
2. **创新团队需要三条结构属性（R1）。**
   - **稀缺但有保障的资源**：钱不必多，但要在约定周期内不被随意砍。成熟部门被临时削 10% 预算还能靠余量撑；独立创业团队常因一笔中途变动就致命。
   - **独立开发权**：在有限使命内有完整自治，能构思、执行实验，拥有完整跨职能团队和能拍板的 leader（像 Toyota 的 shusa），能造出、发出真实产品，少审批、少交接。
   - **对结果的切身利益**：可以来自股权、与长期表现挂钩的奖金，也可以来自署名、归属与“名字挂在门上”的荣誉。关键是有清晰、可预期的归属；靠管理层凭感觉发“神秘大奖”，团队不会真冒险。
3. **把问题反过来问（R2、R5）。** 常见问法是“怎么保护创业团队不受母公司干扰”；书里要求同时问“怎么保护母公司不受创业团队伤害”。若把创新藏进秘密 skunkworks，短期偶有成功（如 IBM PC），却很少带来可持续创新；被蒙在鼓里的经理会感到被背叛、变得多疑，把精力花在防内斗上。责任在没设计支持系统的高管，不在那些经理。
4. **沙盒的两条边界（R3、R4）。** 它不是放养，也不是黑箱：**影响受限**（范围、时间、客户数、急停规则），**方法不受限**（团队可以真做实验、真改动、真接触客户）。目标是让授权发生在明处。
5. **沙盒七条规则。**
   1. 任何团队可做真正的拆分实验，但只影响沙盒内的产品部分/客群/区域（R6）；
   2. 一个团队端到端负责整个实验；
   3. 实验不超过规定时长（简单功能实验通常几周，颠覆式创新可更长）；
   4. 实验影响的客户不超过规定数量（通常以主流客户基数的百分比表示）；
   5. 每个实验都用同一份 5–10 个（不多）可行动指标的标准报告评估；
   6. 沙盒内所有团队和产品使用同一套指标（R7）；
   7. 实验中持续监控指标与客户反应，出现灾难性情况立即中止（R8）。
6. **小、真、有长期关系（R10）。** 沙盒起初要很小：可以只是定价页、某条用户流程、几家门店、某地区或某客群；但盒内客户是真实的，团队可以与之建立长期关系。它不是概念测试，也不是市场调查。
7. **问责沿用创新核算。** 内部团队也按同一顺序：基于客户原型建立理想模型 → 用 MVP 建立基线 → 调校引擎靠近理想；报告用标准可行动指标和创新核算，每个团队有明确 leader、跨职能、端到端负责（R9）。
8. **创业是一种职位（R11）。** 产品跨阶段时在团队间交接，个人可选择跟随产品进入新阶段，或留在原处开新事；创新者不必离开公司，也不必假装挤进职能层级。晋升和认可应与创新问责结果相连，而不仅是“升成更多人的经理”。

## A1：来源应用 — 书里给的具体做法

- **三条属性的反例：预算、权威与归属各缺一角。** 大组织部门预算看着大，却随时可能因别处危机被砍 10%；创业团队对此极敏感，所以要“稀缺但安全”。若创新团队只有头衔没有最终决定权，交接与审批会拖慢反馈循环。若奖励由高层凭感觉发放、没有客观标准，团队只敢押“老板会喜欢的项目”，不敢碰真正高风险的方向。
- **Toyota 的 shusa（主查）。** 对一款新车从概念到量产全程负责的跨职能负责人，对开发各环节有最终、绝对的权威；书里把它作为内部创新团队 leader 的样板，而不是只会在部门间协调的项目经理。
- **IBM PC 的 skunkworks：一次性成功，不等于可持续。** 书里承认秘密团队偶有战绩，但把它当警示故事：靠隐藏绕开结构问题，会制造“还有多少事瞒着我”的偏执与政治防御，母公司难以持续复制这种创新。
- **一开始只放开一个定价页。** 书里举了一个公司：沙盒最初只包含定价页；随后才扩到首页、搜索、整体设计等。线上服务可按页面/用户流程划界，零售可按门店/地区，新产品可按客群划界。边界小不是胆小，是让错误便宜、反馈快、母体风险可控。
- **Intuit 的 SnapTax 与“实验平台”。** 第 12 章回指第 2 章的“自由岛”：一个能容纳自主创业团队、又由支持系统约束风险的平台，才是沙盒要复制的东西；不是把团队藏起来，而是让多个团队在明处的规则内做实验。
- **并入与政治现实。** 沙盒产品成功后要重新并入母公司。书里提醒高管要考虑：原来在沙盒里工作的团队，并入后是否具备在母公司“政治上自保”的支持。若没有，成功也可能被内部流程、预算与地盘争夺吃掉。

## A2：典型触发场景

- 800 人公司想开新业务，现有业务负责人已经开始猜疑；有人提议“先秘密组 10 人团队，成了再说”。
- 内部创新团队有预算但没有用人权、发版权，做任何改动都要过三层审批。
- 公司不给股权，想知道长期奖金、署名、创新职位、晋升路径能否替代。
- 创新者做出成绩后被安排去管成熟产品，或成熟产品负责人不愿放人；人才通道堵住。
- 多个内部团队各用各的指标，各自宣布成功，母公司却担心品牌、客户与核心收入被拖累。
- 一个沙盒项目跑成了，下一步是全公司铺开、并入现有业务，还是另开新沙盒，内部争论不清。

## E：执行步骤

🛑 **STOP — 先排除两种错误入口**：若方案是“先秘密推进、瞒着母公司”，停止将其当长期机制，按步骤 1–3 改造成明处沙盒（R4–R5）；若用户索要具体股权比例、薪酬包或法律文本，明确本 skill 只做结构与规则设计，定稿交专业 HR／法务／薪酬顾问。完整章程与核对表见 [references/lean-innovation-sandbox.md](references/lean-innovation-sandbox.md)。

1. **体检三条结构属性并定位首要缺口**　输入：`org_context`、`innovation_goal`、当前预算/授权/激励状况 → 输出：`structure_gaps`（三属性各 0–2 分证据体检表 + 首要缺口）。
   - 依据 R1，逐项核查：① 稀缺但有保障的周期预算；② 独立开发权（含终审 leader 与自主发布）；③ 清晰可预期的切身利益（长期激励/署名/晋升）。
   - 🔴 **CHECKPOINT**：三属性是否均附事实证据？总分 < 6 或任一项为 0（如预算随时可砍、无终审权）时，停止启动完整沙盒，先补缺口或将范围缩到可公开兑现的最小试点。

2. **画四类工作组合图并起草明处沙盒章程**　输入：四类工作清单（R12）、产品形态、客群、风险承受度 → 输出：`portfolio_plan` + `sandbox_design`（含范围、排除项、时长上限、客户上限、灾难急停条件、硬护栏的一页章程）。
   - 依据 R2–R4，同时保护母公司与赋能团队：影响受限、方法不受限；参考默认规模（补充）：功能实验 2–4 周、颠覆式 8–12 周，客户上限 ≤ 主流基数 1% 或 50 户（B2B 用具名试点）。
   - 🔴 **CHECKPOINT**：章程是否齐全五要素（范围、排除项、时限、客户上限、急停条件）？缺项或触及全量核心系统一律退回切小。

3. **落细沙盒七条规则与统一标准报告**　输入：沙盒章程、现有指标、监控能力 → 输出：七条规则责任核对表 + 统一 5–10 个可行动指标的一页报告模板。
   - 依据 R6–R8、R10，确保真实拆分实验、端到端负责、期限/客户上限、所有沙盒团队共用同一套 5–10 指标（R7）、实验中实时监控并在灾难性事件时立即中止（R8），盒内客户按真实长期关系服务（R10）。

4. **组建跨职能团队并明确 shusa 式终审负责人**　输入：可调动人力、职能缺口、既有审批链 → 输出：团队章程（成员、全职投入比例、leader 终审权与边界内自主发布权）。
   - 依据 R9，leader 须像丰田 shusa 拥有开发/发布/报告终审权，而非传话协调员；若核心业务担心地盘被抢，在章程中写清排除区与归属规则。

5. **按学习里程碑与固定节拍问责**　输入：客户原型、理想模型、MVP 基线、周期目标 → 输出：`accountability_model`（基线→目标表 + 周期末继续/迭代/停止决定）。
   - 评审须将完整数据报告与客户对话分开呈现，由 sponsor 或独立负责人主持；到期无证据不默认续期。
   - 🔴 **CHECKPOINT**：是否具备真实 MVP 基线与到期评审规则？无基线先补数据；连续 1–2 周期无改善即重设计、缩小或转 `lean-pivot-or-persevere`。

6. **设计扩展、并入母公司与人才去向**　输入：周期证据、母公司承接能力、成员意愿 → 输出：`reintegration_path`（小步扩展门槛 + 接收 owner/预算/汇报线/政治支持 + “跟随产品或留在原处开新事”的人才选择）。
   - 依据 R11，把创业设为正式职位与职业路径；缺接收 owner 或成功归属不清时，暂停并入核心业务。

**一页沙盒章程与三属性速查**

```text
沙盒名称：____　高管 sponsor：____　shusa 负责人：____
四类工作定位（R12）：新增长__／成长__／优化__／遗留__
沙盒范围：仅限 ____（页面/流程/门店/区域/客群）；明确排除 ____
时长上限：____（到期自动评审）｜客户上限：____（占比 __% 或 __ 户）
统一指标（5–10 个，R7）：____｜灾难急停条件与判断人（R8）：____
```

| 指标 | 口径 | 触发动作 |
|---|---|---|
| 结构就绪分 | 三属性各 0–2 分，满分 6（R1） | < 6 不启动完整沙盒，先补最大缺口 |
| 边界完整度 | 范围/排除/时限/客户上限/急停各 1 分 | < 5 退回补齐，禁止无边界开跑 |
| 标准报告一致性 | 5–10 个同口径可行动指标（R7） | 任一团队另搞口径 → 统一后再评审 |
| 客户风险事件 | 伤害、重大投诉、合规/安全事件（R8） | 任一重大事件 → 立即中止并保全记录 |
| 并入准备度 | 接收 owner、预算、汇报线、署名 | 缺任一项 → 暂停扩入核心业务 |

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 秘密 skunkworks | “先瞒着总部和业务线，做成了再说” | 按 R4–R5 改明处沙盒，写清保护母公司边界、公开节奏与归属 |
| 三属性缺角硬启动 | 预算随时被砍、改动过五层审批、奖励看心情 | 按 R1 补书面周期预算、shusa 终审权（R9）与清晰归属，或缩成小试点 |
| 沙盒无边界/无急停 | 无限期、碰全量客户、出事没人叫停 | 补齐范围、时限、客户上限与灾难急停人（R3、R6、R8） |
| 指标各自为政 | 各创新团队挑好看数字各自宣布成功 | 按 R7 强制统一 5–10 个可行动指标与同一份标准报告 |
| 只保护团队不管母公司 | 母公司担心品牌与核心收入被拖累而反扑 | 回到 R2 反向设计母公司护栏与排除项，提前定并入路径 |
| 成功后被母体免疫系统吃掉 | 跑通却无接收 owner、团队被边缘化 | 提前落实接收 owner、汇报线、署名与“跟随/留下”职业路径（R11） |

**如果 X 失败 → Y**：
- **如果缺少组织授权、预算周期或母公司关切信息** → 标明 `[待确认]` 并先做 0–2 分三属性体检，只追问最影响首要缺口的 1 个问题。
- **如果用户索要具体股权比例、薪酬包、劳动合同或监管申报定稿** → 停在结构原则层，明确不代拟具体条款，交专业 HR/法务/薪酬顾问。
- **如果问题实际属于小批次发布、增长引擎、五问根因或创新核算** → 路由 `lean-small-batches`、`lean-engines-of-growth`、`lean-five-whys` 或 `lean-innovation-accounting`。
- **如果引文或书中七条规则核验未命中** → 回查 `sources/lean-startup.txt` 与 [references/lean-innovation-sandbox.md](references/lean-innovation-sandbox.md)，删改未核内容。
- **如果沙盒实验触发客户伤害、重大合规/安全事故或核心服务中断** → 立即触发安全分流（R8），中止实验、保全记录并通知 sponsor 与法务/安全团队。

**边界规则**：
1. 沙盒必须同时满足“影响受限”与“方法不受限”（R3），缺一不可。
2. 创新须在明处靠支持系统运转，秘密团队只作警示案例（R4–R5）。
3. 盒内客户是真实客户，可建立长期关系，不是概念测试道具（R10）。
4. 本 skill 不代拟具体股权、薪酬、劳动合同或监管申报方案。

**自查清单**：
- [ ] 三条结构属性均有事实评分，首要缺口已落实补救方案（R1）？
- [ ] 沙盒章程齐全范围、排除项、时限、客户上限与急停人（R2–R3、R6、R8）？
- [ ] 所有沙盒团队统一使用 5–10 个可行动指标与同一份标准报告（R7）？
- [ ] 跨职能团队配有 shusa 式终审 leader 且边界内可自主发布（R9）？
- [ ] 成功后的并入 owner、政治支持与“创业职位”去向已提前写清（R11）？

## 📖 练习手册

1. **三属性体检**：用 0–2 分给当前内部创新团队打分并附证据，针对最低分写出本周可补动作。
2. **沙盒一页纸**：为手头新业务填完范围、时限、客户上限、排除项、急停条件与 5–10 个统一指标，作为开跑门槛。
3. **黑箱代价推演**：假设秘密推进六个月，列出被瞒业务负责人可能采取的 5 个防御动作，逐条写明处沙盒如何化解。
4. **七条规则核对**：对照步骤 3 逐条找证据，缺据项标明谁在何时补齐。
5. **并入演练**：假设 12 周后达标，写出接收 owner、汇报线、指标切换日与团队去向，请成熟业务负责人挑刺修改。

## 🚫 反例黑名单（不要做的事）

1. **搞秘密 skunkworks“做成了再让总部知道”**：R5 明确隐瞒会带来长期政治猜疑，必须改明处沙盒。
2. **给“随时可被砍”的浮动预算**：创业团队对中途断粮极敏感（R1），必须锁定周期内稀缺但有保障的预算。
3. **只给创新头衔、改按钮却要五层审批**：缺乏独立开发权与 shusa 终审权（R1、R9），必须授予边界内自主发布权。
4. **靠老板拍脑袋发“神秘大红包”替代切身利益**：不透明激励让团队只押安全项目，必须建立清晰长期激励或署名/晋升规则（R1）。
5. **只护创业团队、不设保护母公司的硬边界**：违背 R2–R3，必须写死范围、客户上限与灾难急停条件（R8）。
6. **允许各创新团队自选指标各自报喜**：违背 R7，必须统一 5–10 个可行动指标并保留失败记录。
7. **把创新者永远锁在维护老产品上或代拟期权/法律协议**：须开通创业职业路径（R11），具体股权与法律文本交专业顾问。

## 灰色地带

- **母公司文化极度不信任**：管理者的防御是理性的，更不能退回黑箱；须由高管公开担责、写清边界与归属，先做低风险可见效试点。
- **非营利与政府机构**：切身利益可用署名、使命归属与长期认可实现，但不能用口号掩盖预算与授权缺口。
- **颠覆式项目周期较长**：允许比功能实验周期更长，但必须设阶段检查点，到期按证据评审、不默认续期。
- **物理产品、零售与受监管行业**：按门店、地区、产线或客群划界，安全与监管护栏写入不可妥协硬约束。
- **并入后的政治可行性**：若团队无法在母体自保，先补 sponsor、汇报线与署名再扩入核心业务。
- **多沙盒并存**：不同沙盒边界与指标可不同，但同一沙盒内必须统一（R7）；跨沙盒仅在组合层比较学习进展与资源分配（R12）。
