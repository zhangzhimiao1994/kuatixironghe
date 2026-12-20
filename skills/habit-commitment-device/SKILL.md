---
name: habit-commitment-device
description: 承诺机制与自动化。当用户出现「光靠意志力总失败、想一次性把未来锁死、想让坏习惯在结构上做不成、低频重要事项总忘成不了习惯、想把正确行为交给技术自动发生」时使用；基于《Atomic Habits》第14章（第三定律反演：make it difficult），通过承诺装置、一次性动作与技术自动化，让退出好习惯比开始更费力、让坏习惯不可行。不替代成瘾或危机治疗，不设计自伤自困或侵犯他人权益的锁死方案。
input_schema:
  required: [target_behavior, willpower_failures, automation_context]
  optional: [bad_habit_to_block, resources_available, frequency]
output_schema:
  primary:
    commitment_device_plan: string
    onetime_actions: string
    automation_plan: string
  secondary: [inevitability_design, tech_guardrails, cautions]
---

# 承诺机制与自动化：让好习惯不可避免、坏习惯不可能

**来源**：`sources/atomic-habits.txt`（《Atomic Habits》第14章 How to Make Good Habits Inevitable and Bad Habits Impossible）｜证据等级：firsthand｜速查与工作纸：[references/habit-commitment-device.md](references/habit-commitment-device.md)

## 触发条件

**应该触发**：
- 用户说「我光靠意志力根本撑不住，想从结构上锁住」
- 用户说「我想让某个坏习惯变成做不成、没得选」
- 用户问「有没有一劳永逸的办法，一次决定管很久」
- 用户说「这件事必须做，可总是忘、频率太低成不了习惯」
- 用户想把正确行为交给技术或自动流程，不再每回都做决定

**不应触发**：
- 用户只是想给好习惯降摩擦、给坏习惯加一点日常麻烦 → `habit-least-effort`
- 用户要的是公开代价、找人监督、签习惯契约 → `habit-accountability-contract`
- 用户连启动句都还没有、要的是「何时何地开始」 → `habit-starter-design`
- 用户要的是「哪一环断了」的机制诊断 → `habit-four-laws-audit`
- 用户处在成瘾急性期、赌债或危机中，想靠「锁死」自救 → 先转 B 节安全分支

## R：原文锚点

1. "Sometimes success is less about making good habits easy and more about making bad habits hard. This is an inversion of the 3rd Law of Behavior Change: make it difficult."（《Atomic Habits》· 第14章，第 281 行）
2. "A commitment device is a choice you make in the present that controls your actions in the future. It is a way to lock in future behavior, bind you to good habits, and restrict you from bad ones."（《Atomic Habits》· 第14章，第 281~283 行）
3. "Commitment devices are useful because they enable you to take advantage of good intentions before you can fall victim to temptation."（《Atomic Habits》· 第14章，第 283 行）
4. "The key is to change the task such that it requires more work to get out of the good habit than to get started on it."（《Atomic Habits》· 第14章，第 283 行）
5. "The best way to break a bad habit is to make it impractical to do. Increase the friction until you don't even have the option to act."（《Atomic Habits》· 第14章 · HOW TO AUTOMATE A HABIT AND NEVER THINK ABOUT IT AGAIN，第 285 行）
6. "Technology can transform actions that were once hard, annoying, and complicated into behaviors that are easy, painless, and simple. It is the most reliable and effective way to guarantee the right behavior."（《Atomic Habits》· 第14章，第 289 行）
7. "Onetime choices—like buying a better mattress or enrolling in an automatic savings plan—are single actions that automate your future habits and deliver increasing returns over time."（《Atomic Habits》· 第14章 · Chapter Summary，第 293 行）
8. "When working in your favor, automation can make your good habits inevitable and your bad habits impossible. It is the ultimate way to lock in future behavior rather than relying on willpower in the moment."（《Atomic Habits》· 第14章，第 291 行）

## I：核心解释

1. **第三定律反演（make it difficult）**：当反复败给诱惑时，重心不在让好习惯更轻松，而在让坏习惯难以执行（R1）。
2. **承诺装置 = 趁清醒时锁住未来的自己**：在当下做出一个不可轻易撤销的选择，趁还保有好意图时就把未来行为框定下来，而不是等诱惑来袭再拼意志力（R2、R3）。
3. **反转任务成本**：让「退出好习惯」比「开始好习惯」更费力、更费钱或更麻烦（如预付课程、提前约人、点餐前先打包一半）（R4）。
4. **把摩擦拉到「没有选项」**：打破坏习惯最彻底的方法是增加摩擦直到压根做不成（R5）。
5. **一次性动作与技术自动化**：单次决定持续自动产出回报（买好床垫、开自动储蓄），而技术能把困难、烦琐、低频（按月/按年）的正确行为变成自动发生，且必须同时给「自动播放、一键下单」等反噬便利装上闸门（R6、R7、R8）。

## A1：来源应用

- **经典承诺装置**（第14章）：Victor Hugo 让助理锁起外出衣物迫使自己写完《巴黎圣母院》；买小包装代替大包装；主动申请加入赌场与线上扑克黑名单；控重运动员称重前一周把钱包留在家中。
- **把退出变贵**（第14章）：点餐时先请服务员把一半装盒打包再上菜；提前预付瑜伽课；预约尊敬的前辈做咨询通话，临阵反悔成本高于赴约。
- **技术自动化与一次性动作清单**（第14章）：Nir Eyal 用插座定时器每晚 10 点自动断路由器的电；作者每周一让助理重置社交账号密码、周五再发回；完整六大领域（营养、睡眠、生产力、快乐、健康、财务）一次性动作清单见 [references/habit-commitment-device.md](references/habit-commitment-device.md)。

## A2：典型触发场景

- 反复立志戒掉某个坏习惯却总在冲动瞬间破功，想从物理/结构上断掉入口
- 按月、按季、按年才做一次的重要事项（定投、缴费、体检、续药）总忘，无法靠日常习惯覆盖
- 每次发工资都忍不住花光，想把储蓄和账单扣款自动化
- 想把工作与睡眠时段的手机、社交软件、视频网站彻底隔离在外
- 想通过预付、预约等方式逼自己按时赴约健身或学习

## E：执行步骤

1. **判别场景并匹配三类机制**　输入：目标行为（`target_behavior`）、意志力失败记录（`willpower_failures`）与可用环境/工具（`automation_context`）→ 输出：机制选型结论（承诺装置 / 一次性动作 / 技术自动化，或组合），对照 [references/habit-commitment-device.md](references/habit-commitment-device.md) 选型表（R1、R2、R7）。
   - 🛑 **CHECKPOINT（安全闸）**：若用户想要的「锁死」会伤及自身或他人（押上全部积蓄、断掉紧急通讯、极端断食），或用户正处于酒精/药物/赌博成瘾急性期与戒断风险中 → 立即停止设计，转 B 节安全分支并指向专业医疗与心理服务。
2. **设计承诺装置，把退出成本拉高**　输入：步骤 1 选型 + 待拦截坏习惯（`bad_habit_to_block`）→ 输出：`commitment_device_plan`（当下做的锁定动作 + 未来受约束的触发点，R2、R3、R4、R5）。
   - 套用 R4 标准：让「退出」比「开始」更费力（花钱、动手、当面失信）；趁当下清醒立刻下手，不等「准备好再锁」（R3）。
   - 🔴 **CHECKPOINT**：若方案只是「设一个提醒」「心里默念别破戒」，退出时毫无外部阻力 → 判为不合格，退回重设，必须加入物理隔离、预付或第三方托管等真实外部阻力（R4、R5）。
3. **挑选 1–3 个高回报一次性动作**　输入：用户的核心生活域（睡眠/饮食/生产力/财务）→ 输出：`onetime_actions`（本周可做完、持续生效的 1–3 个单次动作，R7）。
   - 从 [references/habit-commitment-device.md](references/habit-commitment-device.md) 一次性动作表中精准挑 1–3 项（如换遮光窗帘、删社交 App、设工资自动转储蓄）。
   - 🔴 **CHECKPOINT**：若用户沉迷「买装备、调插件」却未改变任何未来行为 → 立刻叫停：如果一个一次性动作在未来半年内不能自动改变行为路径，剔除它，只留真正自动化的动作（R7）。
4. **配置技术自动化与反向防反噬闸门**　输入：低频必做事项（`frequency`）+ 现有数字诱惑源 → 输出：`automation_plan` 与 `tech_guardrails`（自动执行工具 + 关停反噬便利的清单，R6、R8）。
   - 把按月/按年事项交由自动扣款、日历自动提醒、定时断电或网站拦截器接管（R6）；同时关闭自动播放、无限推送、一键下单等让冲动零摩擦的技术反噬（R8）。
5. **双向压力测试并输出终稿**　输入：步骤 2–4 的完整设计 → 输出：`inevitability_design` 验收结论 + `cautions`（R4、R5、R8）。
   - 用两问终审：① 我此刻最没动力时，好习惯会不会自动发生？② 我此刻最想破戒时，坏习惯在结构上还能不能做到？同时保留一个「正当事由可解锁、但足够费事」的安全阀，避免装置过于刚性逼人彻底弃用。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 伪承诺装置（无外部阻力） | 「设个壁纸提醒自己别熬夜」 | 🛑 不合格：改为会花钱、费力或物理断连的外部结构（R4、R5） |
| 一次性动作沦为消费拖延 | 一直研究装备、买收纳、折腾软件却不动行为 | 🛑 回到 R7：只留一次做完就能自动改行为路径的动作，砍掉纯购物项 |
| 技术反噬变成新诱惑源 | 保留自动播放、推送弹窗、一键下单 | 🛑 反向应用 R8：给冲动入口加闸门，关自动播放与免密支付 |
| 锁死过度导致自伤或自困 | 押全部积蓄、断掉紧急通讯、极端断食 | 🛑 **安全出口**：立刻停用，承诺装置只调结构方向，不伤基本生活与安全 |
| 拿锁死替代成瘾治疗 | 试图靠删软件、藏酒戒除重度酒精/药物/赌博成瘾 | 🛑 **安全出口**：本 skill 不是成瘾治疗，指向专业医疗与心理援助 |
| 装置毫无弹性逼人撒谎全弃 | 锁死后遇真实突发事件无法处理，索性全拆 | 🛑 留一个「正当事由解锁通道」，保持费事但不致死锁 |
| 永远等「准备好再锁」 | 计划写得很全，当下却一步不执行 | 🛑 回到 R3：趁现在还保有好意图，立刻锁定最小的一道闸门 |

**如果 X 失败 → Y**：
- 如果用户给不出过去意志力失守的具体场景 → 追问「最近一次破功是在什么时间、用了哪台设备或进了哪个房间」，先锁准最漏水的入口再选装置（R5）。
- 如果用户要求用极端锁定方式治重度成瘾、赌债或自罚 → 立即终止装置设计，转安全兜底并指向专业医疗与心理资源。
- 如果用户真正需要的只是「日常把好习惯顺手化、坏习惯多两步麻烦」而非彻底锁死 → 路由到 `habit-least-effort`。
- 如果用户需要靠「有人看着 + 公开违约代价」来约束 → 路由到 `habit-accountability-contract`。
- 如果引用的原书条目在 R1–R8 中未命中 → 回查 `sources/atomic-habits.txt` 第 14 章核验；未载明则明说，不编造出处。

**边界规则**：
1. **外部阻力优先**：承诺装置依靠结构成本（时间、金钱、物理隔离），不靠临场决心（R4）。
2. **双刃技术须装闸**：让技术自动化正确行为的同时，切断自动播放与一键冲动消费（R6、R8）。
3. **低频事项不强求习惯化**：按月/按年发生的事项直接交由技术自动化（R6）。
4. **不侵犯他人与自身安全**：涉及共同账户、家庭网络或同住者时须事先协商同意；严禁自伤自困条款。
5. **安全兜底**：涉就医、用药、成瘾戒断、赌债或心理危机时只做提醒与陪伴，不做诊断，指向专业医疗与心理援助（中国大陆 12356；紧急 120 / 110）。

**自查清单**：
- [ ] 我的承诺装置让「退出」比「开始」更费力（R4）
- [ ] 我已选定 1–3 个本周就能做完、长期生效的一次性动作（R7）
- [ ] 我的低频重要事项已交给技术自动化，不再靠记性（R6）
- [ ] 我的坏习惯入口已加摩擦到结构上极难触发（R5）
- [ ] 我已关掉自动播放、推送或免密下单等反噬便利（R8）
- [ ] 方案不伤及基本生活与安全，未替代成瘾治疗

## 📖 练习手册

1. **本周执行 1 项一次性动作**：从 [references/habit-commitment-device.md](references/habit-commitment-device.md) 六大领域表中挑 1 件今天就能完成的事（如开自动储蓄、装插座定时器、删掉手机高耗电 App），今天落地。
2. **双人互锁实验**：找 1 位信任的朋友互约，每周一互相托管或重置一个高频分心账号的密码，周五恢复，实测一周的专注变化。
3. **技术双刃审计**：列 3 件替你自动做对事的工具和 3 件替冲动开门的便利，保留前者、给后者逐一装闸门。

## 🚫 反例黑名单（不要做的事）

1. **把口头提醒或桌面壁纸当成承诺装置** —— 毫无外部阻力，冲动一来瞬间失效（R4）。
2. **把「一次性动作」做成买买买和折腾配置** —— 不改变未来行为路径的消费只是拖延（R7）。
3. **只享受技术便利却不关自动播放与一键下单** —— 技术会反过来把坏习惯自动化（R8）。
4. **拿物理锁死去硬扛酒精、药物或赌博成瘾** —— 存在戒断与危机风险，必须走专业医疗路径。
5. **单方面锁死家人共用的网络、账户或物品** —— 侵犯他人权益，易引发家庭冲突。
6. **一次性装十道复杂闸门** —— 结构越繁琐越容易全面崩盘，先锁最关键的一两道。

## 灰色地带

- **锁定措施波及家人或室友权益**：如路由器每晚 10 点断电会影响他人加班或学习；改为只锁个人设备（应用限额、个人路由器定时、卧室禁手机），涉及公共设施必须先获一致同意。
- **用户正处高压或急性低潮期（失业、丧亲、重度焦虑）**：此时上刚性锁死装置容易变成自我惩罚；优先照顾身心状态，只保留极轻量的防分心设置。
- **需要为突发紧急情况保留出口**：任何承诺装置都不应切断紧急联系、医疗或必要财务通道；保留「需他人协助或等待 24 小时才能解锁」的费事通道即可。
- **锁死入口后用户绕路寻找替代坏习惯**：说明深层渴望未处理，协同 `habit-bad-habit-reframe` 拆解表层渴望背后的真实动机。
