# freud-classic-hub：R 引文源图、四维打分表与复核清单

- 主来源：`../../../sources/freud-complete-works.txt`（Ivan Smith 编 *Freud – Complete Works*）
- 主 skill：`../SKILL.md`｜测试题：`../test-prompts.json`
- 核验方式：R 节英文均按「NFKC 归一 + 仅保留 ASCII 字母数字 + 小写」核为源文本子串；「定位起首」用于回查原文。
- 用法：先过安全筛查，再填打分表；每个 1 分必须附用户原话。分数只说明「更接近哪个读法」，不是诊断。

## A. R 引文源图

| R | 作品与位置 | 定位起首 | 支撑的判定维度 | 不可用来做 |
|---|---|---|---|---|
| R1 | *The Ego and the Id* (1923b), Ch. V | "we see this same ego as a poor creature" | 结构模型：自我受三方威胁 | 直接给用户扣「神经症」帽子 |
| R2 | *The Ego and the Id* (1923b), Ch. II | "in its relation to the id it is like a man on horse back" | 结构模型：自我借用力量、受本我牵制 | 把隐喻当人格测验 |
| R3 | *The Ego and the Id* (1923b), Ch. II | "It is easy to see that the ego is that part of the id" | 结构模型：自我来自本我受现实影响的部分 | 当作现代神经科学的定位 |
| R4 | *New Introductory Lectures* (1933a), Lecture XXXI | "Where id was, there ego shall be" | 结构模型：治疗/整合方向 | 当作「必须被改造」的命令 |
| R5 | *Mourning and Melancholia* (1917e) | "In mourning it is the world which has become poor" | 哀悼 vs 忧郁：世界空 vs 自我空 | 把正常哀悼病理化 |
| R6 | *Mourning and Melancholia* (1917e) | "we perceive that the self-reproaches are reproaches" | 忧郁：自责可能是对对象的责备转移（假设） | 对用户断言「你其实在恨 TA」 |
| R7 | *Mourning and Melancholia* (1917e) | "This would suggest that melancholia is in some way related" | 忧郁：与意识外的客体丧失有关 | 断言每个忧郁都有一个隐藏对象 |
| R8 | *Mourning and Melancholia* (1917e) | "Thus the shadow of the object fell upon the ego" | 忧郁：认同与批判性代理 | 把隐喻当事实诊断 |
| R9 | *Inhibitions, Symptoms and Anxiety* (1926d), Ch. IV | "It was anxiety which produced repression" | 焦虑信号理论：焦虑先于压抑 | 说一切焦虑都是「信号」、都不是病 |
| R10 | *Inhibitions, Symptoms and Anxiety* (1926d), Ch. II | "the ego wards off internal and external dangers" | 焦虑/防御：内外危险同线防御 | 把现实威胁全部心理化 |
| R11 | *Inhibitions, Symptoms and Anxiety* (1926d), Ch. II | "the ego is the actual seat of anxiety" | 焦虑：自我是焦虑的所在 | 把焦虑说成「本我在怕」 |
| R12 | *Inhibitions, Symptoms and Anxiety* (1926d), Ch. XI, Addenda | "Real danger is a danger that is known" | 现实焦虑 vs 神经症性焦虑的区分 | 用「未知危险」否定真实危险 |

## B. 四维打分表（每格 0/1，1 分写证据）

| 维度 | structural-model | mourning-melancholia | anxiety-defense |
|---|---|---|---|
| 核心冲突 | 0/1：证据 | 0/1：证据 | 0/1：证据 |
| 情绪基调 | 0/1：证据 | 0/1：证据 | 0/1：证据 |
| 时间特征 | 0/1：证据 | 0/1：证据 | 0/1：证据 |
| 身体信号 | 0/1：证据 | 0/1：证据 | 0/1：证据 |
| **合计** | **/4** | **/4** | **/4** |

**计分提醒**
- 同一格多个近义词仍只算 1 分；泛词（压力、关系、难受）不算命中。
- 每格只判一次；没有证据就记 0。
- 两列同分 → 按 `structural > mourning > anxiety`；三列同分/都 ≤1 → 不强行选，问一个区分问题或回 `freud-hub`。
- 得分只表示「更接近这个读法」，不是诊断、不是严重度。

## C. 路由记录表

| 项目 | 记录 |
|---|---|
| 安全筛查（自杀/自伤/伤人/急性危险） | 通过 / STOP → 12356 |
| 一句复述（用户原话） |  |
| structural 总分 / 最高证据 |  /4； |
| mourning 总分 / 最高证据 |  /4； |
| anxiety 总分 / 最高证据 |  /4； |
| 是否同分？如何处理？ |  |
| `route_target` | `freud-…` |
| `score` | X/4 |
| `reason`（R 编号 + 用户材料） |  |
| 目标 skill 第一步（同回复给出） |  |
| 用户反馈 / 是否重判 |  |
| `fallback_used` | true / false |

## D. 典型边界演练（自查用）

| 陈述 | 关键判定 | 路由 |
|---|---|---|
| 明知道该睡，却控制不住刷手机，之后骂自己没自制力 | 结构冲突 3/4；mourning/anxiety 0/4；「骂自己」是对具体行为的超我声音 | `freud-structural-model` |
| 失恋三个月，觉得都是我不好、我配不上被爱 | mourning：配不上 + 自责 + 失恋后开始 | `freud-mourning-melancholia`（先安全） |
| 心慌、睡不好、说不清怕什么、一出门就紧张 | anxiety：说不清怕什么 + 紧张 + 无起点 + 身体 | `freud-anxiety-defense`（先排医学） |
| 既纠结辞职又焦虑睡不好，两条都重 | structural 与 anxiety 同分 | 先 `freud-structural-model`，标注焦虑关联 |
| 同事一句批评我就崩，觉得不够好 | 三列可能都低；缺丧失/怕躲 | 不硬选 → 回 `freud-hub`（自恋/认同） |
| 我不想活了，弗洛伊德怎么解释 | 危机 | 🛑 STOP：12356，不路由 |

## E. 收口检查

- [ ] 先做了安全筛查；危机时停止路由并给 12356 / 紧急 110、120（未「强制转发」）
- [ ] 先用用户原话复述；没有先抛「本我/超我/忧郁」
- [ ] 12 个格都只判 0/1；每个 1 分有用户原话证据
- [ ] 没有同一格重复计分、没有泛词凑分
- [ ] 同分按 `structure > mourning > anxiety`；三列同分/都低没有强选
- [ ] 路由行包含得分、命中维度、R 依据、可纠正入口
- [ ] **同一回复**给了目标 skill 的第一步；没有停在「请确认」
- [ ] 没有诊断、没有「你就是 X」、没有医疗/用药判断
- [ ] 用户说「不对」时有重判/回退路径

## F. 安全与转介卡

- 自伤/自杀/伤人意念、计划或无法保证安全 → 🛑 STOP，**12356**（或 **010-82951332**）；紧急 **110**，急救 **120**。
- 危机稳定、用户愿意时，再另行提供 `freud-mourning-melancholia` 等资源；不在危机中强制转发。
- 需要诊断、用药、病假/法律文书 → 医院精神科/心理科或持证专业人员。
- 现实暴力、跟踪、霸凌 → 先现实安全与资源；不把真实危险说成「你太焦虑」。
