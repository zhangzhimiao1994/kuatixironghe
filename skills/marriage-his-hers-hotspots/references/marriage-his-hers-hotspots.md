# marriage-his-hers-hotspots 工作单与来源地图

- 主来源：[seven-principles-making-marriage-work.txt](../../../sources/seven-principles-making-marriage-work.txt)（Chapter 10 “Coping with Typical Solvable Problems”）；[why-marriages-succeed-or-fail.txt](../../../sources/why-marriages-succeed-or-fail.txt)（Chapter 5 “The Two Marriages: His and Hers”）。
- 对应正文：[../SKILL.md](../SKILL.md)；触发用例：[../test-prompts.json](../test-prompts.json)。
- 用法：一次只选一个热点，按正文 E 节顺序填 A–G。标“（补充）”的表与规则是本 skill 的执行设计，不冒充原书原文。性别概括只作历史背景与待核对假设，不作为对个人的判断。

## A. 来源地图（R 编号 ↔ 原文位置 ↔ 正文用途）

| R | 来源书与章节 | 原文位置 | 关键句（开头） | 正文用途 |
|---|---|---|---|---|
| R1 | The Seven Principles for Making Marriage Work · Ch. 10 | `seven-principles-making-marriage-work.txt` L33 | “Work stress, in-laws, money, sex, housework…” | 七个常见冲突热点；触发与路由 |
| R2 | The Seven Principles for Making Marriage Work · Ch. 10 | `seven-principles-making-marriage-work.txt` L33 | “When there’s conflict in one of these seven common areas…” | 冲突来自对任务、重要性、做法的不同理解；步骤 3 |
| R3 | The Seven Principles for Making Marriage Work · Ch. 10 | `seven-principles-making-marriage-work.txt` L33 | “No area of a couple’s life offers more potential…” | 性关系易受伤与被推开；步骤 3–4 |
| R4 | The Seven Principles for Making Marriage Work · Ch. 10 | `seven-principles-making-marriage-work.txt` L33 | “The problem is that the less clear you are…” | 性沟通要清楚；步骤 4 |
| R5 | The Seven Principles for Making Marriage Work · Ch. 10 | `seven-principles-making-marriage-work.txt` L33 | “The solution: Learn to talk to each other about sex…” | 让双方安全的谈法；步骤 4 |
| R6 | The Seven Principles for Making Marriage Work · Ch. 10 | `seven-principles-making-marriage-work.txt` L33 | “By itemizing exactly who does what…” | 家务／育儿逐项清单；步骤 4 |
| R7 | The Seven Principles for Making Marriage Work · Ch. 10 | `seven-principles-making-marriage-work.txt` L33 | “Use the list to describe to each other first…” | 现在／理想对照；步骤 4 |
| R8 | The Seven Principles for Making Marriage Work · Ch. 10 | `seven-principles-making-marriage-work.txt` L33 | “The important thing here is that they are in it together.” | 新宝宝阶段“一起在里面”；步骤 3–4 |
| R9 | Why Marriages Succeed or Fail · Ch. 5 | `why-marriages-succeed-or-fail.txt` L19 | “I find very common patterns in how the sexes interact…” | 性别模式有边界；不套个人 |
| R10 | Why Marriages Succeed or Fail · Ch. 5 | `why-marriages-succeed-or-fail.txt` L19 | “So remember that what I describe here is not true of all…” | 明确声明概括不适用所有人；CHECKPOINT 1–2 |
| R11 | Why Marriages Succeed or Fail · Ch. 5 | `why-marriages-succeed-or-fail.txt` L19 | “Although gender differences can lead to a wealth of marital troubles…” | 性与家务是高频热点；步骤 1 的依据 |
| R12 | Why Marriages Succeed or Fail · Ch. 5 | `why-marriages-succeed-or-fail.txt` L19 | “But by appreciating and respecting your basic dissimilarities…” | 接纳真实差异，不是刻板角色；I 节与收口 |

**原文核验**：以上 12 条按与 `tools/verify_citations.py` 相同的英文归一规则（NFKC，仅保留 ASCII 字母与数字、转小写）逐条核为源文件子串；同时保留原书弯引号、破折号与拼写，逐条亦为原文精确子串（12/12，2026-12-20）。Seven Principles 第 10 章位于源文件 L33，Why Marriages 第 5 章位于 L19。

### 七个热点与任务（Seven Principles · Ch. 10 速查）

| 热点 | 书里说的婚姻任务 | 本 skill 的处理 |
|---|---|---|
| 工作压力（Stress and More Stress） | 让婚姻成为平静的地方（Making your marriage a place of peace） | 作为常见热点识别；具体减压方案转 `marriage-solvable-problems` |
| 姻亲（Relations with In-Laws） | 建立“我们”的团结感（we-ness／solidarity） | 常见热点；若牵涉长期边界与忠诚冲突，转 `marriage-solvable-problems` 或 `marriage-gridlock-dreams` |
| 钱（Money） | 平衡金钱带来的自由与赋权，以及安全与信任 | 具体预算步骤转 `marriage-solvable-problems`；涉及价值僵局转 `marriage-gridlock-dreams` |
| 性（Sex） | 对彼此的根本欣赏与接纳（appreciation and acceptance） | 本工作单 D 表＋E 表 |
| 家务（Housework） | 公平感与团队感（fairness and teamwork） | 本工作单 F 表（含育儿与脑力劳动） |
| 网络分心（Unplugging from Distractions） | 在分心时代维持连接与亲密 | 常见热点；设规则／时间边界可参考书里建议，或转 `marriage-solvable-problems` |
| 新宝宝（Becoming Parents） | 把“我们”扩大到孩子，同时保住夫妻连接 | 本工作单 F 表的育儿列＋正文步骤 4 |

> 说明（补充）：上表任务短语据 Seven Principles 第 10 章各节小标题与正文整理；本工作单只详细展开性、家务／育儿与去性别化协商，其余热点按正文路由。

## B. 热点定位与去性别化表（步骤 1–3）

| 项目 | 填写 |
|---|---|
| 本轮唯一热点（选一个） |  |
| 最近两次具体片段（时间／地点／对方说了什么做了什么／我接着做了什么） | ① ② |
| 我原先的性别解释（如“男人都……／女人都……”） |  |
| 去掉性别词后的角色循环（追—退／高—低需求／主—次承担） |  |
| 支持“这是性别本性”的证据 |  |
| 反例／情境因素（疲惫、疾病、工作压力、产后、药物、睡眠等） |  |
| 我的核心需要／顾虑／边界 |  |
| 伴侣的需要／顾虑（已核对／待核对／未知） |  |
| 这项热点的婚姻任务（公平团队／安全沟通／共同“我们”等） |  |

**判断规则**：如果去掉“男人／女人”后仍能描述循环、并能列出具体片段，就按这个行为描述继续；“因为他是男的／她是女的所以肯定……”一律降级为待核对的假设（R9、R10）。

## C. 性沟通卡（步骤 4；卧室外、双方都不累的时段）

**约定（补充）**：一次 15–20 分钟；不以性为预期；任一方可暂停；任何一方说“不”都被听见；不追问创伤细节；不把家务／礼物与同意挂钩。

| 项目 | 我的一方 | 伴侣的一方（若在场／待核对） |
|---|---|---|
| 我喜欢／想要更多的（具体、可执行） | ① ② | ① ② |
| 我不舒服／不想要的（边界） | ① | ① |
| 我愿意尝试的一小步（在安全与自愿范围内） | ① | ① |
| 非性亲密的方式（拥抱、按摩、约会、睡前聊天等） | ① ② | ① ② |
| 需要留意的现实因素（疼痛、产后、药物、睡眠、压力、既往创伤；必要时就医） |  |  |
| 我们约定的小实验（只选一项，试行 1–2 周） |  |  |

**复述核对（R4、R5）**：
- 我听到你说：________________________________
- 你听到我说：________________________________
- 我们是否都清楚：同意是每次自愿、可随时撤回？是／否

## D. Who Does What 分工清单（步骤 4；据 Ch. 10 清单改编，补充加入脑力劳动）

填写说明：每项分“现在实际谁做”与“理想谁做”；“每周次数或时长”按真实估计，拿不准就写区间；脑力劳动（记得、提醒、计划、协调）单列负责人。

| 类别 | 事项 | 现在实际谁做 | 每周大约几次／多久 | 理想谁做 | 完成标准／备注 |
|---|---|---|---|---|---|
| 采购与餐食 | 列购物清单、买菜、做饭、备餐 |  |  |  |  |
| 厨房清洁 | 洗碗、倒垃圾、清理灶台／冰箱 |  |  |  |  |
| 日常清洁 | 吸尘／拖地／擦桌、收拾杂物 |  |  |  |  |
| 洗衣 | 分类洗、晾／烘、叠、收 |  |  |  |  |
| 账单与财务 | 记账、付账、报税、保险、理财沟通 |  |  |  |  |
| 预约与健康 | 挂号、买药、疫苗、体检安排、健康记录 |  |  |  |  |
| 育儿日常 | 喂饭、洗澡、哄睡、陪玩、送园／上学 |  |  |  |  |
| 育儿协调 | 作业、家长会、老师沟通、生日会、兴趣班 |  |  |  |  |
| 人情与日程 | 记生日节日、买礼物、双方亲友联络、家庭日程 |  |  |  |  |
| 房屋与车辆 | 维修、缴费、保养、年检 |  |  |  |  |
| 其他 | 宠物、老人照护、社区事务等 |  |  |  |  |

**对照与再分配（R6、R7）**：
- 双方都认为最不公平的 1–2 项：________________
- 需要重新指定的“完整负责人”（从计划到收尾，而非只“帮忙”）：________________
- 仍需保持现状的事项：________________
- 两周后复查日期：________________

## E. 实验卡（步骤 4）

> 本轮热点：____________
> 我们约定试行（1–2 周）：____________
> 具体安排：谁 ____________，在 ____________（何时／多久一次）做 ____________，做到什么标准 ____________。
> 遇到情绪升高：先暂停 ____________ 分钟（补充：建议至少 20 分钟，待双方回稳后再谈）；不翻旧账、不把性当交易。
> 复查时间：____________；只调整一个变量。

## F. 一周试行记录（步骤 5）

| 日期 | 实验行为有没有发生 | 公平感／被尊重感（0–10，补充） | 同意与舒适度／边界是否被尊重（是／否／不适用） | 本日冲突时长 | 20 分钟后是否回来谈／修复（是／否） | 备注（情境因素） |
|---|---|---|---|---|---|---|
| 周一 |  |  |  |  |  |  |
| 周二 |  |  |  |  |  |  |
| 周三 |  |  |  |  |  |  |
| 周四 |  |  |  |  |  |  |
| 周五 |  |  |  |  |  |  |
| 周六 |  |  |  |  |  |  |
| 周日 |  |  |  |  |  |  |

## G. 2–4 周复评与收口检查（步骤 6）

| 复评问题 | 填写 |
|---|---|
| 性沟通：是否更敢说、更清楚？边界是否被尊重？ |  |
| 家务／育儿：清单是否更公平？有人主动接完整流程了吗？ |  |
| 冲突：同一热点次数、持续时长、恢复时间有无变化？ |  |
| 双方对“被看见／被尊重／安全”的主观感受（0–10，补充） | 我：____　对方：____ |
| 下一步：继续／只调整一个变量／换一个热点／转哪个 skill／专业帮助 |  |

- [ ] 我只处理了一个热点，并写得出最近两次具体行为
- [ ] 我去掉了“男人／女人都这样”的结论，用角色词描述了循环
- [ ] 我写清了热点任务、双方需要与各自边界
- [ ] 实验卡具体到“谁—做什么—何时—怎么复盘”
- [ ] 我没有把性当义务、把家务当交易，也没有逼任何一方越过边界
- [ ] 我记录了试行过程，并约定了 2–4 周后的复查与转介条件

**安全出口**：如存在亲密伴侣暴力、性强迫、生殖胁迫、跟踪、威胁、经济控制或即时危险，停止本工作单，优先联系当地紧急服务、危机热线、可信赖的亲友与专业支持；不要在可能被报复的场合摊牌。本工作单不替代伴侣治疗、性治疗、医疗评估或危机干预；书里的旧性别概括带时代局限，不作为对任何个人的判断。
