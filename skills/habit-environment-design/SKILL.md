---
name: habit-environment-design
description: 环境设计与情境改造。当用户出现「靠意志力硬撑、总想不起来做某件好事（吃药/喝水/练琴/阅读）、一进家门就瘫沙发刷手机、在家或宿舍没法专注、想趁换环境重开习惯」时使用；基于《Atomic Habits》第6章（第一定律：make it obvious），通过把好提示搬到必经之路、落实「一空间一用途」、借新环境绕开旧提示与定期复位，让场地替行为做决定。不替代成瘾治疗，不做纯装修或购物推荐。
input_schema:
  required: [target_behavior, current_space, current_cues]
  optional: [friction_points, shared_space_constraints, new_environment_option]
output_schema:
  primary:
    obvious_cue_placement: string
    one_space_one_use_plan: string
    context_diagnosis: string
  secondary: [new_environment_move, stable_environment_rule, cautions]
---

# 环境设计：让场地替你决定提示与摩擦

**来源**：`sources/atomic-habits.txt`（《Atomic Habits》第6章 Motivation Is Overrated; Environment Often Matters More）｜证据等级：firsthand｜速查与工作纸：[references/habit-environment-design.md](references/habit-environment-design.md)

## 触发条件

**应该触发**：
- 用户反复「想不起来做」某件好事（吃药、喝水、练琴、写日记），而不是「不想做」
- 用户说「一进家门就瘫在沙发上刷手机」「躺在床上就睡不着、只顾着看手机」
- 用户在家或宿舍学习工作总走神，因为周围娱乐触手可及
- 用户想趁搬家、换工位、换城市，把一个习惯重新挂起来
- 用户想让某个习惯成为生活重心，却只在脑子里提醒自己

**不应触发**：
- 用户连一个带时间地点的启动句都还没有 → 先走 `habit-starter-design`
- 用户要的是「提示-渴望-反应-奖励哪一环断了」的机制诊断 → `habit-four-laws-audit`
- 用户卡在坚持一段后的中断、平台期或做腻了 → `habit-streak-plateau`
- 用户要处理的是「坏习惯的渴望到底从哪来」 → `habit-bad-habit-reframe`
- 用户只是要收纳、装修或买摆件的购物清单 → 不走本 skill

## R：原文锚点

1. "Environment is the invisible hand that shapes human behavior."（《Atomic Habits》· 第6章，第 145 行）
2. "People often choose products not because of what they are, but because of where they are."（《Atomic Habits》· 第6章，第 145 行）
3. "Every habit is initiated by a cue, and we are more likely to notice cues that stand out."（《Atomic Habits》· 第6章 · HOW TO DESIGN YOUR ENVIRONMENT FOR SUCCESS，第 149 行）
4. "Make sure the best choice is the most obvious one."（《Atomic Habits》· 第6章 · HOW TO DESIGN YOUR ENVIRONMENT FOR SUCCESS，第 153 行）
5. "Be the designer of your world and not merely the consumer of it."（《Atomic Habits》· 第6章 · HOW TO DESIGN YOUR ENVIRONMENT FOR SUCCESS，第 153 行）
6. "Every habit should have a home."（《Atomic Habits》· 第6章 · THE CONTEXT IS THE CUE，第 157 行）
7. "The mantra I find useful is \"One space, one use.\""（《Atomic Habits》· 第6章 · THE CONTEXT IS THE CUE，第 155 行）
8. "Our behavior is not defined by the objects in the environment but by our relationship to them."（《Atomic Habits》· 第6章 · THE CONTEXT IS THE CUE，第 153 行）
9. "It is easier to build new habits in a new environment because you are not fighting against old cues."（《Atomic Habits》· 第6章 · Chapter Summary，第 159 行）
10. "A stable environment where everything has a place and a purpose is an environment where habits can easily form."（《Atomic Habits》· 第6章，第 159 行）

## I：核心解释

1. **环境是塑造行为的无形之手**：大量行为开关不在内心而在场地；人挑的常常是物品的「位置」而非物品本身（R1、R2）。
2. **提示必须跳出来（stand out）**：习惯由提示启动，藏在抽屉、柜子、冰箱底层的东西等于没有提示；主动做世界的设计者，把最优选择摆到最显眼处（R3、R4、R5）。
3. **情境本身就是提示**：行为不由孤立物件定义，而由你与整个空间的关系定义；每个习惯都应有专属归属（R6、R8）。
4. **一空间一用途（One space, one use）**：混用情境等于混用习惯，而更容易的旧习惯通常会赢（如在床上刷手机会破坏「床 = 睡觉」的关联）（R7）。
5. **新环境最省力，稳定环境最持久**：新场地没有旧提示对抗，最容易长出新习惯；每样东西各有其位、各有其用的稳定环境，才能让习惯长期稳固（R9、R10）。

## A1：来源应用

- **必经之路显眼化清单**（第6章）：药瓶放浴室水龙头正旁、吉他架挪到客厅中央、感谢卡信纸摞在书桌上、早晨灌好几瓶水放在常待的几个位置、把苹果从冰箱底层移到台面中央的大碗。
- **经典实证案例**（第6章）：Anne Thorndike 医院自助餐厅仅把瓶装水放到收银台与餐台显眼处，3 个月汽水降 11.4%、水升 25.8%；荷兰同户型住宅电表装走廊比装地下室省电 30%；史基浦机场小便池贴苍蝇贴纸使外溅与清洁成本降 8%；完整案例与降级方案见 [references/habit-environment-design.md](references/habit-environment-design.md)。
- **小空间与数字空间降级**（第6章）：一室公寓可划分为活动区（一把椅子只读书、一张桌只写字、一张桌只吃饭）；数字设备同理（电脑只写作、平板只阅读、手机只通讯）。

## A2：典型触发场景

- 药、维生素、水总忘记，因为都收在「某个抽屉里」
- 想每天练琴、写字、阅读，器材和书却收在看不见的柜子里
- 晚上想早睡，卧室里却常驻电视和手机
- 在家办公或自习时，沙发、零食、游戏机全在手边导致频频分心
- 刚搬家、换工位或换城市，想趁机重塑日常习惯

## E：执行步骤

1. **绘制当前提示地图并分清缺口类型**　输入：目标行为（`target_behavior`）、当前空间（`current_space`）与现有提示（`current_cues`）→ 输出：`context_diagnosis`（列出进场最先看到的 3–5 样东西，判定是「无提示」还是「旧提示占屏」，R1、R2、R3）。
   - 🔴 **CHECKPOINT**：若用户给的只是抽象愿望（「我要更自律」「我要多运动」）而无具体行为 → 停在此步，先转 `habit-starter-design` 压成带时间地点的具体动作，再回来设计空间。
2. **把好提示搬到必经之路（一次只改 1–2 处）**　输入：步骤 1 的提示地图 + 共用空间限制（`shared_space_constraints`）→ 输出：`obvious_cue_placement`（精确到「什么物品放哪一个视线落点」，R3、R4、R5）。
   - 照 R4 让最优选择成为最显眼项（药放水龙头旁、跑鞋放门口、书放枕边），一次只改 1–2 处，拒绝贴满便签制造视觉噪音。
   - 🔴 **CHECKPOINT**：若空间与家人/室友共用且对方反对大改 → 严禁单方面替他人整理，改在自己独占的一格、一侧或桌面角落做显眼化；若空间完全不可动，转 `habit-four-laws-audit` 改用时间或既有动作作提示。
3. **划分「一空间一用途」或小空间/数字分区**　输入：步骤 2 摆放改动 + 用户日常活动时段 → 输出：`one_space_one_use_plan`（物理空间或数字设备 → 唯一用途对照表，参照 [references/habit-environment-design.md](references/habit-environment-design.md)，R6、R7、R8）。
   - 拆开混用区（床只睡觉、书桌只工作、餐桌只吃饭）；空间受限时按书里降级到「一把椅子 / 一个角落 / 一台设备只做一件事」。
4. **判定原地重排还是借新环境重开**　输入：旧环境拉力与可选新场地（`new_environment_option`）→ 输出：`new_environment_move`（原地重排方案或低成本新场景方案，如换咖啡馆、换超市、换工作角落，R9）。
   - 🔴 **CHECKPOINT**：若用户企图靠「搬家/换城市」逃避深层渴望问题 → 明确界定：新环境只负责移除旧提示（R9），若渴望未改，旧习惯会跟着人搬进新屋，渴望层同步转 `habit-bad-habit-reframe`。
5. **设定环境复位与每周维护规则**　输入：步骤 2–4 定稿方案 → 输出：`stable_environment_rule`（每日用后归位动作 + 每周 5 分钟检视点）与 `cautions`（R10）。
   - 明确「布置不是一次性工程，而是维护」：用完即复位，每周清理重新混入的干扰提示。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 只换地方不改渴望 | 搬了家、换了咖啡馆，照样刷手机不干活 | 🛑 新环境只去旧提示（R9），不消渴望；渴望层转 `habit-bad-habit-reframe` |
| 当成一次性大扫除 | 摆完三天就堆满杂物，提示重新消失 | 🛑 回到 R10：加设每日 1 分钟复位动作与每周检视，把布置当维护 |
| 共用空间单方面改造 | 擅自挪动家人/室友物品引发争吵 | 🛑 立即止步：只在协商范围内改动个人专属格/侧，不替他人做决定 |
| 显眼化做成视觉噪音 | 墙上桌角贴满十张提醒纸条，反而视而不见 | 🛑 回到 R3（stand out）：砍到 1–2 个真正跳眼的实物提示，撤掉多余纸条 |
| 买装备收纳代替改提示 | 逛三天购物软件买收纳盒，提示位置纹丝不动 | 🛑 停买装备，先用现有物品改视线落点（R2、R4） |
| 提示到位行为仍不动 | 跑鞋摆在门口一周还是不穿 | 🛑 卡点不在提示环，转 `habit-four-laws-audit` 排查渴望、摩擦或奖励环 |
| 伴随严重成瘾或危机 | 酒精/药物/赌博依赖或出现自伤念头 | 🛑 **安全出口**：环境改造不替代成瘾医疗与心理危机干预，指向专业资源 |

**如果 X 失败 → Y**：
- 如果用户说不清当前空间里有什么提示 → 让用户在屋里站一圈，报出眼睛最先看到的 5 样物品，以此作为步骤 1 的真实输入（R3）。
- 如果用户住一室一厅或合租、无法分出独立房间 → 按原书降级方案改划「角落 / 椅子 / 数字设备 / 时段」分区，不强求独立书房（R7）。
- 如果环境改完一周后习惯依然零启动 → 不在本 skill 反复挪家具，直接转 `habit-four-laws-audit` 诊断其余三定律，或转 `habit-least-effort` 降动作摩擦。
- 如果用户伴随重度成瘾或心理危机 → 停止空间改造，只做陪伴提醒并指向专业医疗与心理援助（中国大陆 12356；紧急 120 / 110）。
- 如果引用的原书说法在 R1–R10 中未命中 → 回查 `sources/atomic-habits.txt` 第 6 章核验；未载明则明说，不编造出处。

**边界规则**：
1. **只动提示层**：本 skill 解决「我注意到什么」（R3、R4），渴望与身份问题分别转 `habit-bad-habit-reframe`、`habit-identity-votes`。
2. **小步微调**：一次只改 1–2 个高显眼点，不搞全屋翻新。
3. **共用空间先协商**：绝不替同住者改造空间或强加个人秩序。
4. **安全兜底**：涉严重成瘾（酒精、药物、赌博）、心理危机或自伤时，只做提醒与陪伴，不做诊断，指向专业医疗与当地援助资源（中国大陆 12356；紧急 120 / 110）。

**自查清单**：
- [ ] 我已画出当前空间的提示地图，分清是「缺提示」还是「旧提示抢镜」（R3）
- [ ] 我已落地 1–2 处具体摆放改动，让最优选择最显眼（R4）
- [ ] 我已给该习惯划定专属空间、角落或数字设备（One space, one use）（R6、R7）
- [ ] 我已明确是否需要借新环境绕开旧提示（R9）
- [ ] 我已定好每日复位动作，确保环境长期稳定可预测（R10）

## 📖 练习手册

1. **5 样物品提示地图**：用 [references/habit-environment-design.md](references/habit-environment-design.md) 表格，在常待的房间转一圈，记下目光最先落到的 5 样东西，核对它们把你推向好习惯还是坏习惯。
2. **7 天「一空间一用途」实验**：挑一个混用最严重的区（床、书桌或餐桌），连续 7 天只允许它承担唯一用途，记录专注度或入睡速度的变化。
3. **每日 1 分钟复位**：给新摆好的好提示配一个睡前或用后归位动作（如水杯归位、书放回枕边、桌面清零），连续打卡一周。

## 🚫 反例黑名单（不要做的事）

1. **替家人或室友单方面收拾、强行推行自己的摆放秩序** —— 只改造自己可支配的空间。
2. **用买收纳盒、买高端装备代替调整物品位置** —— 环境设计的核心是视线与提示位置，不是消费（R2）。
3. **在屋里贴满十几个便签提醒** —— 全都抢眼等于全都不显眼，违背 R3（stand out）。
4. **把环境布置当成一次性大扫除、此后不再复位** —— 杂物回流会让旧提示卷土重来（R10）。
5. **借「搬家 / 换环境」逃避渴望或身份层问题** —— 换场地只去旧提示，不治深层动机。
6. **提示已显眼却依然不动时还在死磕挪家具** —— 应立即转 `habit-four-laws-audit` 查其他定律。

## 灰色地带

- **小空间、宿舍或一室多用**：无法分配独立房间时，按原书降级到「一把椅子只阅读、桌面左侧只工作、平板只看书」，同样落实 R7。
- **居家办公导致工作与生活同处一室**：用「固定工作时段 + 专属工作桌面 + 收工合电脑收走」建立情境切换边界。
- **合租或住院等环境物品不可移动**：承认不可控部分，只改造自己床头/桌角的一小格，其余提示改用时间或既有动作锚定（转 `habit-starter-design`）。
- **视觉显眼化与家庭审美冲突**：用美观容器（如书里的台面果碗）替代杂乱堆放，兼顾显眼度与家人接受度。
