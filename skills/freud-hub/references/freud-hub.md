# freud-hub：R 引文源图、路由记录表与复核清单

- 主来源：`../../../sources/freud-complete-works.txt`（Ivan Smith 编 *Freud – Complete Works*）
- 主 skill：`../SKILL.md`｜测试题：`../test-prompts.json`
- 核验方式：R 节英文均按「NFKC 归一 + 仅保留 ASCII 字母数字 + 小写」核为源文本子串；下表「定位起首」用于回查原文。
- 用法：先做安全筛查与一级判别，再填 A 表；B 表用于记录路由依据与用户反馈；C 表用于收口。

## A. R 引文源图

| R | 作品与位置 | 定位起首 | 路由用途（可支持） | 不可用来做 |
|---|---|---|---|---|
| R1 | *The Interpretation of Dreams* (1900a), Ch. VII | "The interpretation of dreams is the royal road" | 梦／反复梦 → 梦与失误专项 | 用通用梦典代替个人联想 |
| R2 | *Studies on Hysteria* (1895d), ‘Preliminary Communication’ | "Hysterics suffer mainly from reminiscences" | 查无实据的躯体症状 → 创伤癔症专项 | 在未排医学原因前断言「这是心理问题」 |
| R3 | *Repression* (1915d) | "It proliferates in the dark" | 越压越反弹 → 压抑／潜意识专项 | 把「压抑」当诊断或逼供潜意识 |
| R4 | *The Unconscious* (1915e), Section V | "The processes of the system Ucs. are timeless" | 说不清从何而来 → 潜意识专项 | 当作现代认知科学的无意识结论 |
| R5 | *The Ego and the Id* (1923b), Ch. V | "we see this same ego as a poor creature" | 内心拉扯 → 经典三模型 | 直接给用户贴「神经症」标签 |
| R6 | *Mourning and Melancholia* (1917e) | "In mourning it is the world which has become poor" | 丧失后自责 → 哀悼忧郁线 | 把正常哀悼病理化 |
| R7 | *Group Psychology and the Analysis of the Ego* (1921c), Ch. II | "groups have never thirsted after truth" | 群体／自我价值 → 自恋与认同专项 | 把群体现象简单归因为个人缺陷 |
| R8 | *Beyond the Pleasure Principle* (1920g), Ch. III | "He is obliged to repeat the repressed material" | 重蹈覆辙／反复创伤梦 → 强迫重复专项 | 把死本能解释成「你想死」 |
| R9 | *Inhibitions, Symptoms and Anxiety* (1926d), Ch. IV | "It was anxiety which produced repression" | 焦虑／回避／仪式 → 焦虑防御线 | 把一切焦虑都病理化 |
| R10 | *Civilization and Its Discontents* (1930a), Ch. VI | "It must present the struggle between Eros and Death" | 系统性压力／文明批判 → 焦虑与文明专项 | 制造无望感或否定现实改革 |
| R11 | *Three Essays on the Theory of Sexuality* (1905d), Essay I | "A formula begins to take shape" | 性格来源／关系模式 → 性心理发展专项 | 用童年决定论归因或病理化性取向 |
| R12 | *New Introductory Lectures on Psycho-Analysis* (1933a), Lecture XXXI | "Where id was, there ego shall be" | 结构模型／整体导览 | 当作用户必须接受的「治疗目标」 |

**核验**：以上 12 条英文引文均为 `sources/freud-complete-works.txt` 的连续子串（仅归一化大小写与标点后比对）。R 条目中的中译与「路由义」是工作译文/操作说明，不是原文。

## B. 路由记录表

| 项目 | 用户原话 / 具体材料 | 判定 |
|---|---|---|
| 安全筛查（自杀/自伤/伤人/急性危险/精神病性症状） |  | 通过 / STOP → 12356 |
| 一句复述（用用户自己的词） |  |  |
| 一级判别：结构冲突（应该…但不想 / 控制不住） |  | 是 / 否 |
| 一级判别：丧失自责（我不配 / 活该 / 丧失后走不出来） |  | 是 / 否 |
| 一级判别：焦虑回避（我怕 / 我躲 / 不知道怕什么） |  | 是 / 否 |
| `needs_classic_hub` |  | true / false |
| 二级候选（最多 3 个） |  | 候选 1 / 2 / 3 |
| `matched_keywords`（用户原话，≤3 个） |  |  |
| `cross_domain_count`（不同主题数） |  | 1 / 2 / 3+ |
| `route_target` |  | `freud-…` |
| `route_reason`（R 编号 + 具体对应） |  |  |
| 目标 skill 的第一步（同回复给出） |  |  |
| 用户反馈（同意 / 不对 / 沉默） |  | 继续 / 重路由 / fallback |
| `fallback_used` |  | true / false |

## C. 跨域判定与备选

| 问题 | 记录 |
|---|---|
| 除了主方向，还明确命中了哪些领域？ |  |
| 为什么先选主方向（首句主诉 / 篇幅 / 情绪强度 / 风险优先）？ |  |
| 是否告知用户可改走 `freud-complete` 做映射式全量？ | 是 / 否 |
| 关联领域是否只作为「后续可看」，没有抢走主方向？ | 是 / 否 |
| 用户若说「不对」，下一个候选是？ |  |

## D. 收口检查

- [ ] 先做了安全筛查；有危机时停止路由并给 12356 / 紧急 110、120
- [ ] 先用用户原话复述；没有先抛理论词
- [ ] 只激活了一个目标；目标是本包真实存在的 skill
- [ ] 一级判别命中时交给了 `freud-classic-hub`，没有在本 Hub 内打分
- [ ] 命中的是具体信号，不是「压力」「关系」「焦虑」这类泛词
- [ ] `route_reason` 引用了 R 编号并对应到用户材料
- [ ] `cross_domain_count` 按不同主题计数；3+ 个时说明主方向与 `freud-complete` 选项
- [ ] 路由行可纠正（命中词 + 依据 + 怎么改），并在同一回复给了目标 skill 的第一步
- [ ] 没有在 Hub 里诊断、贴标签、承诺疗效或替用户做医疗决定
- [ ] 用户说「不对」时有重路由/候选清单/fallback 路径

## E. 安全与转介卡

- 自杀/自伤/伤人意念、计划或无法保证安全 → 🛑 STOP，**12356**（或 **010-82951332**）；紧急 **110**，急救 **120**；鼓励联系身边可信任的人。
- 需要诊断、用药、病假/法律文书 → 医院精神科/心理科或持证专业人员；本 Hub 不替代。
- 现实暴力、跟踪、歧视、霸凌 → 先现实安全与资源；不把真实危险说成「你太焦虑」。
- 未成年人或处于危险环境 → 优先可信任的成年人/机构与现实安全，不做深度理论分析。
