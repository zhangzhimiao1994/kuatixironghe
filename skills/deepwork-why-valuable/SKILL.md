---
name: deepwork-why-valuable
description: 判断自己在新经济劳动力市场分水岭的哪一侧、该把力气投向哪种能力。当用户说“我会不会被机器或外包取代”“为什么别人越赚越多我原地不动”“我该学什么才不被落下”“我每天加班到很晚却没人觉得我产出高”时使用。先把问题缩到具体任务（可自动化/可外包，还是与智能机器协作/领域前列），在可及的两类赢家（高技能者、超级明星）里定位，用可核证据给两种核心能力打 0–3 分，用“高质量产出 = 时间 × 专注强度”诊断靠时长还是靠专注，检查窄例外资格，最后落到一个可练的方向和本周首步。不预测某个行业何时消失，不替用户做转行/跳槽决定；选排程走 deepwork-depth-philosophy，浅层封顶走 deepwork-shallow-shutdown，练专注走 deepwork-embrace-boredom，工具取舍走 deepwork-craftsman-tools。
input_schema:
  required: [job_output, skills_now, competition_scope]
  optional: [career_stage, learning_habit, weekly_hours]
output_schema:
  primary: {divide_side, winner_group, ability_gap, intensity_diagnosis}
  secondary: [investment_direction, exemption_check, first_action]
---

# 深度工作为何值钱：给自己的经济处境定位，并决定往哪投力气

**来源**：《Deep Work》Chapter 1: Deep Work Is Valuable（第 1 章整章） ｜ **配套**：[来源地图与工作纸](references/deepwork-why-valuable.md)

R 节 12 条为英文原文直引，逐条按归一化规则回核 `sources/deep-work.txt`。

## 触发条件

**应该触发**：
- “机器和 AI 越来越强，我会不会被取代？该把时间投在哪才不被落下？”
- “为什么身边有人越赚越多，我原地不动？”
- “我每天加班到很晚，绩效却只是‘还行’，是不是方法不对？”
- “我该学点什么、练什么能力，才更有议价权？”
- “同龄人里有人做出了被认可的东西，我是不是天赋不行？”

**不应触发 / 路由**：
- 要选深度工作的排程方式（禁欲/双峰/节奏/记者） → `deepwork-depth-philosophy`。
- 要给浅层工作封顶、定固定下班点 → `deepwork-shallow-shutdown`；下班后关不掉 → `deepwork-shutdown-ritual`。
- 要练坐下来能专注多久 → `deepwork-embrace-boredom`。
- 只问某个工具/账号该不该继续用 → `deepwork-craftsman-tools`。
- 只要“接不接这个 offer / 要不要立刻转行”的最终决定 → 本 skill 只给任务层面的事实、能力差距与验证实验，决定权留给用户。
- 被“会被淘汰”的焦虑压到长期失眠、持续低落或出现自伤念头 → 🛑 STOP，先转专业支持，不继续职业分析。

## R：原文锚点

1. "Our technologies are racing ahead but many of our skills and organizations are lagging behind."（Chapter 1, Deep Work Is Valuable，引 Brynjolfsson & McAfee）
2. "In this new economy, three groups will have a particular advantage: those who can work well and creatively with intelligent machines, those who are the best at what they do, and those with access to capital."（Chapter 1, *The Owners*）
3. "The key question will be: are you good at working with intelligent machines or not?"（Chapter 1, *The High-Skilled Workers*，引 Tyler Cowen）
4. "The ability to quickly master hard things."（Chapter 1, *Two Core Abilities for Thriving in the New Economy*）
5. "The ability to produce at an elite level, in terms of both quality and speed."（Chapter 1, *Two Core Abilities for Thriving in the New Economy*）
6. "To learn hard things quickly, you must focus intensely without distraction. To learn, in other words, is an act of deep work."（Chapter 1, *Deep Work Helps You Quickly Learn Hard Things*）
7. "High-Quality Work Produced = (Time Spent) x (Intensity of Focus)"（Chapter 1, *Deep Work Helps You Produce at an Elite Level*）
8. "People experiencing attention residue after switching tasks are likely to demonstrate poor performance on that next task."（Chapter 1, *Deep Work Helps You Produce at an Elite Level*，引 Sophie Leroy）
9. "If you can’t learn, you can’t thrive."（Chapter 1, *Two Core Abilities for Thriving in the New Economy*）
10. "If you don’t produce, you won’t thrive—no matter how skilled or talented you are."（Chapter 1, *Two Core Abilities for Thriving in the New Economy*）
11. "if you’re a high-level executive at a major company, you probably don’t need the advice in the pages that follow."（Chapter 1, *What About Jack Dorsey?*）
12. "Deep work is not the only skill valuable in our economy, and it’s possible to do well without fostering this ability, but the niches where this is advisable are increasingly rare."（Chapter 1, *What About Jack Dorsey?*）

## I：核心解释

1. **分水岭是“劈开”，不是整体消失**（R1）。技术跑在前面，技能与组织落在后面；可自动化、可外包的任务被挤到受损一侧，能驾驭复杂工具或做到领域前列的人分到更多回报。所以问题要从“这个行业会不会没了”缩到“我的哪些具体任务在哪一侧”。
2. **三类赢家，两类可及**（R2）：高技能者（与智能机器协作，回答 R3 的问题）、超级明星（全球市场里排到前面，赢家通吃）、所有者（有资本投入新技术）。书里明说前两类可及，第三类给不出捷径；本 skill 只在前两类里定位。
3. **两种核心能力**（R4、R5）：快速掌握困难事物；以精英水平产出（质量与速度都要）。两句话很硬：学不会就长不起来（R9），不产出也长不起来（R10）。两种能力都依赖深度工作：学习需要高强度专注（R6）；产出遵循公式 R7，因为任务切换留下的注意力残留会压低下一件事的表现（R8）。
4. **工时 ≠ 产出**：书里访谈的顶尖学生往往比下一档学得少，靠的是专注强度；Adam Grant 把工作压成长而不被打断的脉冲。公式要的是同一小时里灌进多少专注，不是无限拉长时间。
5. **例外真实但很窄**（R11、R12）：高管、部分销售与游说者的岗位价值就包含持续被打断；书里说这类人“probably don’t need the advice”，但这是岗位特殊性，不宜外推到别人。深度不是唯一值钱的技能，只是不靠深度的生态位越来越窄。

## A1：来源应用 — 书里给自己定位的尺子

- **分水岭尺子**：任务能否被机器自动化、被更便宜的人外包？另一侧是能把复杂工具里的价值榨出来，或在领域里排到前列。书里用 Nate Silver（数据库、Stata、选举预测）、David Heinemeier Hansson（Ruby on Rails，全球人才市场）、John Doerr（资本所有者）作三类例子。
- **高技能者**：Tyler Cowen 的问题——“are you good at working with intelligent machines or not?”；书里强调这些智能机器复杂、难掌握，不是打一句提示词就能用。
- **超级明星**：远程协作把本地市场变成全球市场；Sherwin Rosen 的“赢家通吃”数学指出才能有“imperfect substitution”——连续听一群平庸歌手，加不出一个杰出表演。第一名哪怕只强一点，市场也可能把大头给第一名。
- **两种能力与公式**：快速掌握困难事物；以精英水平产出。学习靠刻意练习与高强度专注；产出靠“时间 × 专注强度”。Sophie Leroy 的注意力残留解释为什么切换任务后下一件事表现更差。作者访谈的顶尖本科生往往比下一档学得少；Adam Grant 靠把工作压成长而不被打断的脉冲来高产。
- **窄例外**：书里用 “What About Jack Dorsey?” 回答“为什么有人分心还很成功”：高管是难以自动化的“决策引擎”，需整天接收输入并当场拍板；部分销售、游说者以随时可被打断为核心价值。这些模式只属于其具体岗位（R11），且不靠深度的可行生态位越来越少（R12）。
- **（补充）操作化**：把上述内容排成“任务分水岭 → 赢家定位 → 两能力证据打分 → 专注强度诊断 → 例外资格 → 一个投入方向”六步，是本 skill 的执行顺序，不是书里的原文结构。

## A2：典型触发场景

| 用户具体场景 | 先缩到哪一层 | 容易走偏 |
|---|---|---|
| “公司用 AI 后，我这个行政岗会不会被替代？” | 列出岗位的 3–6 个具体任务，分别标可自动化/可外包/需人判断/可借助工具放大 | 直接预测行业消失或劝马上转行 |
| “每天加班到十点，年底评优还是没我” | 用公式与注意力残留诊断：靠时长还是靠专注强度；看是否有连续不被打断的产出段 | 只劝“多休息”或“再努力一点” |
| “为什么同龄人越赚越多，我原地不动” | 用三类赢家与全球人才市场解释；再在可及的两类里找自己的位置 | 把“所有者”当唯一解释，或嫉妒式归因 |
| “我该学点什么才不被落下” | 落到一个与任务相关、能同时练两种能力的困难工具/项目 | 给“学 AI/提升不可替代性”的空话 |
| “Dorsey 天天开会回消息也很有钱，我干嘛要练深度？” | 查岗位例外资格：即时响应是否真是其岗位核心价值、有无证据 | 照抄名人习惯，或反过来说深度对所有人都必要 |
| “我们整个行业要消失了，我该马上转行吗？” | 说是“劈开”不是清空；先看任务，再给验证实验；决定权交还用户 | 接住末日叙事、替用户辞职 |

## E：执行步骤

**先复述再给判断**：开头用用户的话点出具体岗位、产出、最近一次绩效/学习经历。没有证据的分数标“暂定”，不要把自评当事实；一次最多问一个会改变判断的问题；工作纸与来源地图见 [references/deepwork-why-valuable.md](references/deepwork-why-valuable.md)。

1. **把“我会不会被取代”缩到任务层**　输入：岗位、近 1 个月实际产出、技能现状、竞争范围 → 输出：`divide_side`（3–6 个具体任务逐项标注可自动化/可外包/与机器协作/领域前列/混合及证据，参照 R1、R3，填入 [references/deepwork-why-valuable.md](references/deepwork-why-valuable.md)）。
   - 🔴 **CHECKPOINT 1（末日叙事无具体任务）**：先把问题缩到 3–6 个具体任务再谈处境；用户只说“行业要消失”且举不出任务 → 只做概念澄清，不给个人判决。
   - 🛑 **STOP（焦虑影响睡眠／情绪）**：持续耗竭、失眠、焦虑或自伤念头 → 停止职业分析，先陪伴并指向专业资源（心理援助热线 12356；紧急情况拨 120/110），不做诊断。
2. **在可及的两类赢家里定位**　输入：步骤 1 任务清单、市场范围、职业阶段 → 输出：`winner_group`（高技能者／超级明星／暂不在任一类＋依据＋差距，参照 R2、R3）。
   - 涉及“所有者／资本”只说明超出本 skill，不给财务规划；两者都不像时明确说明“不等于你不行”，只选一个较近方向。
3. **用可核证据给两种核心能力打 0–3 分**　输入：最近 6 个月学到的、做成的具体事 → 输出：`ability_gap`（两项分数＋最强证据＋最小证据缺口，参照 R4–R6、R9、R10）。
   - 🔴 **CHECKPOINT 2（无证据打高分或归因天赋）**：两个分数必须带日期、产出与外部使用/认可证据；无证据按 0/1 暂定。两项都低且归因天赋 → 拉回刻意练习与深度投入，不贴“没天赋”标签。
4. **用公式诊断工时 vs 专注强度**　输入：典型一周安排、2–3 段实际工作的切换次数与最长连续段 → 输出：`intensity_diagnosis`（最长不被打断段＋主因判断＋下周连续段改动，参照 R7、R8）。
   - 🔴 **CHECKPOINT 3（时长拉满却无连续段）**：“时长已拉满”时不追加小时，只查专注强度与注意力残留（R8）；一条连续段都排不出 → 转 `deepwork-depth-philosophy` 或 `deepwork-shallow-shutdown`。
5. **检查窄例外资格**　输入：岗位角色、职责说明、绩效标准、即时响应证据 → 输出：`exemption_check`（是／不是／部分属于＋职责打断与可回收打断拆分，参照 R11、R12）。
   - 🔴 **CHECKPOINT 4（用名人习惯当通行证）**：例外资格必须有岗位证据，名人习惯不可外推（R11）；确属窄例外则不硬推深度，只拆分职责打断与可回收分心并转 `deepwork-shutdown-ritual`／`deepwork-shallow-shutdown`。
6. **给一个投入方向、本周首步与复盘信号**　输入：步骤 1–5 结论 → 输出：`investment_direction`＋`first_action`（1 个困难工具/项目＋本周连续时段＋2–4 周可交付成果＋验证信号，记入 [references/deepwork-why-valuable.md](references/deepwork-why-valuable.md)）。
   - 🔴 **CHECKPOINT 5（方向太宽或要求代做转行决定）**：方向若为“学 AI/提升自己”即退回缩成 1 个具体工具＋1 个可交付成果；不替用户做转行、辞职、接 offer 或投资决定。

**两种核心能力的 0–3 锚点（评分只用证据，不用自我感觉）**：

| 分 | 快速掌握困难事物 | 以精英水平产出（质量 + 速度） |
|---|---|---|
| 0 | 近 6 个月没学过本领域的新困难工具/领域；只有意愿 | 拿不出可展示的产出；或只在别人主导下参与 |
| 1 | 跟教程做过一次，离开教程就做不出来；或需大量帮助 | 有参与但没有可指认的个人贡献；质量/速度未被验证 |
| 2 | 近 6 个月独立学会一个难工具/领域，并做出小成果 | 近 6 个月有 1 件可衡量成果，被他人使用/认可；质量或速度至少一项稳定 |
| 3 | 近 6 个月多次快速掌握新难工具/领域，能迁移、能教人 | 近 6 个月多件成果被外部认可；质量与速度均稳定，有可复述的方法 |

**投入方向模板（可直接照填）**：

```text
投入方向：[一个与当前任务直接相关的困难工具/项目，能同时练“快速掌握”与“精英产出”]
本周首步：[周X HH:MM–HH:MM，连续 __ 分钟，只做 __]
2–4 周可交付：[一个他人可检查的成果]
验证信号：[质量/速度/被采用/返工率，至少一项可举证]
复盘日期：[2 周后] → 保留 / 调整 / 停止
```

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把分水岭当末日预言 | “我们这个行业整体要消失了” | 用 R1 说明技术是“劈开”不是清空，缩到 3–6 个具体任务看哪部分可被替代 |
| 用名人开脱或例外泛化 | “Dorsey 天天被打断也很有钱”或普通岗拿随时响应当免死金牌 | 走步骤 5 核岗位证据（R11、R12）；非窄例外则回归步骤 3–4 |
| 拿工时当产出证明或把公式当少干活借口 | “我加班最久”或“质量＝时间×专注，那我就少干” | 用 R7、R8 查最长连续段与切换次数；排不出连续段转排程／浅层封顶 |
| 赢家三类混成空话 | “我要变强／学 AI／提升不可替代性” | 只选高技能者或超级明星之一，用 0–3 锚点落到一个可交付微项目 |
| 把低分归因天赋或无证据自评虚高 | “两项都低我就是笨”或无成果却打 3 分 | 拉回刻意练习与外部证据（日期、产出、谁认可），无证据按 0/1 暂定 |
| 持续焦虑／失眠／危机 | 被“被淘汰”恐惧压到睡不着、提不起劲、自伤念头 | 🛑 停止职业分析，先确认安全，指向 12356（紧急 120/110），不做诊断 |

**如果 X 失败 → Y**：
- 如果用户给不出 3–6 个具体任务或近 6 个月可核产出 → 停在步骤 1/3 做概念澄清或标“暂定 0/1 分”，不凭印象下个人职业判决。
- 如果用户核心诉求是选排程、浅层封顶、收工仪式、练专注或工具取舍 → 分别转 `deepwork-depth-philosophy`、`deepwork-shallow-shutdown`、`deepwork-shutdown-ritual`、`deepwork-embrace-boredom` 或 `deepwork-craftsman-tools`。
- 如果经济定位或能力框架与原书（R1–R12）不符 → 回到 `sources/deep-work.txt` 与 [references/deepwork-why-valuable.md](references/deepwork-why-valuable.md) 核验，明确标注六步与 0–3 锚点为补充操作。
- 如果用户要求替其决定“要不要辞职／转行／接 offer／做投资” → 停在证据与代价层，把最终决定交还用户。
- 如果对被替代的焦虑已影响睡眠、情绪或出现自伤念头 → 🛑 停止职业分析，只做陪伴与提醒，指向专业资源（12356；紧急 120/110）。

**边界规则**：

1. 不预测具体行业何时消失，不给投资、财务或“该不该辞职”的结论。
2. 能力分是证据快照，不是对人的价值判决；低分只说明这两项能力还缺可验证的练习成果。
3. 例外必须讲岗位证据；名人的分散注意力不宜当自己的通行证（R11）。
4. 先给定位与一个可验证的投入方向；执行层面的排程、浅层封顶、收工、练专注分别转对应 skill。

**自查清单**：
- [ ] 已将“会不会被取代”缩到 3–6 个具体任务并附证据
- [ ] 已在高技能者／超级明星两类可及赢家中完成定位
- [ ] 两种核心能力的 0–3 分均附外部证据（无证据已标暂定）
- [ ] 已用最长连续段与切换次数完成强度诊断，并核查窄例外资格
- [ ] 已产出 1 个具体投入方向＋本周首步＋2–4 周可交付成果，且未越权替用户做职业决定

## 📖 练习手册

1. **任务分水岭盘点（20 分钟）**：写最近一个月的 5 项任务，逐项标“可自动化/可外包/与机器协作/领域前列/混合”，并写一条证据；圈出最值得挪向另一侧的一项。
2. **能力证据日志（连续两周，每周 10 分钟）**：给两项能力各记 1–3 条最近证据：日期、做了什么、产出是什么、谁使用/认可、质量/速度如何。周末按 0–3 锚点打分，标出最小缺口。
3. **专注强度实测（3 段工作）**：选 3 段 45–90 分钟工作，记录起止、计划任务、实际切换次数、查收件箱次数、实际产出。算一算“最长连续分钟 / 总分钟”，对比最碎与最整的两段，结论写给步骤 4。
4. **两周微项目（每周 3 次，每次 45–60 分钟）**：选一个与当前任务直接相关的困难工具/项目，提前关掉通知，产出 1 个可检查的成果（一页分析、一个小工具、一次试验报告）。按“质量、速度、是否被采用”复盘，不按工时复盘。
5. **例外资格核查（10 分钟）**：写下岗位最重要的 3 项交付；逐项标记“必须即时响应/可延后/可批量”。若没有一项必须即时响应，试一次 60 分钟免打扰连续段；若确属值班/一线，写清职责时段与可回收打断。

## 🚫 反例黑名单（不要做的事）

1. **“你们行业要消失了，赶紧转行”**：技术是把劳动力市场“劈开”（R1）而非整体清空；必须缩到具体任务，不预测行业死期、不替人转行。
2. **给出“学 AI／提升不可替代性／多读书”的空口号**：缺少对象、动作与验证信号；必须落到 1 个困难工具＋1 个 2–4 周可交付成果。
3. **把“三类赢家”当身份等级，或拿“当不了所有者”躺平**：R2 明确前两类可及，不可用资本路径否定深度能力路径。
4. **照抄 Dorsey 等名人的分心作息**：R11 说明那是特定高管岗位的窄例外，不可无证据外推到普通岗位。
5. **“我每天加班最久，所以我最努力”**：产出公式是时间 × 专注强度（R7），频繁切换会产生注意力残留（R8）。
6. **把低分归因成“没天赋／我完了”或把公式当“少干活”借口**：低分只是证据快照，应做 30–60 分钟可验证微项目，而非放弃或减少必要投入。
7. **越权替用户做辞职、接 offer 或投资决定**：只摆任务事实、能力缺口、交换代价与验证实验，由用户拍板。

## 灰色地带

- **岗位一半可自动化、一半靠协作/判断**：按任务分，不按岗位整天贴标签。先定位“最像哪一侧”，再把时间偏向较难替代的那半；同时保留必要协作。
- **既不是高管又确实要随时响应（一线运维、急诊、客服、值班）**：把“职责要求的分心”与“自己加上的分心”拆开。职责内的即时响应不硬推深度；可回收的部分用 `deepwork-shallow-shutdown` 或 `deepwork-shutdown-ritual` 处理。需要更完整的例外判断时回 `deepwork-why-valuable` 的步骤 5。
- **早期职业/学生，近 6 个月拿不出 2 分以上证据**：分数只是暂定基线，不代表天赋或未来。用 2–4 周微项目制造第一份证据，再重打一次；不要把“没证据”当“没能力”。
- **想走所有者/投资/创业路径**：书里承认资本是一条赢家路径，但本 skill 的重心是前两类的深度能力，不给资本积累或投资方案。若这是主问题，如实说明超出范围，转相关财务/职业决策支持。
- **用户当下没有换岗条件**：先聚焦一项可迁移能力与一个可交付成果，不把“无力改变环境”变成“先辞职再说”；等有证据后再谈岗位选择。
- **对“被替代”的焦虑已影响睡眠或情绪**：先 🛑 STOP，休息与专业支持优先；恢复后再用任务分水岭与能力证据做较窄的判断。
