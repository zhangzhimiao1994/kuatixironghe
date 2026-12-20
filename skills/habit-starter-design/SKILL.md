---
name: habit-starter-design
description: 习惯启动设计。当用户只有一个模糊愿望——如「我要多运动」「我想多读书」「我要开始学英语/写日记」「反复想开始却从未真正起步」——且未定时间地点时使用；基于《Atomic Habits》第5、13、14章，将领域愿望压成具体动作，通过执行意图或习惯堆叠锚定明确提示，再按两分钟规则缩成零抗拒的网关习惯。不适用于重度抑郁、急性过劳或自伤危机期。
input_schema:
  required: [vague_wish, current_routines, past_start_failures]
  optional: [time_constraints, location_context, supporting_people]
output_schema:
  primary:
    start_sentence: string
    two_minute_version: string
    cue_chosen: string
  secondary: [habit_stack_chain, commitment_device, cautions]
---

# 启动设计：把「我要多运动」变成一句能执行的启动句

**来源**：`sources/atomic-habits.txt`（《Atomic Habits》第5、13、14章）｜证据等级：firsthand｜速查与工作纸：[references/habit-starter-design.md](references/habit-starter-design.md)

## 触发条件

**应该触发**：
- 用户说「我要开始多运动 / 多读书 / 学英语 / 写日记」但没有任何时间地点
- 用户反复「想开始」却从未真正起步，需要一个可执行的起点
- 用户问「我该把新习惯安排在什么时候、哪里」
- 用户已有具体习惯，想把它挂到一个雷打不动的已有日常动作上
- 用户想给自己设一个「最小启动版」以防半途而废

**不应触发**：
- 用户要的是「我想成为哪种人」的身份改写 → `habit-identity-votes`
- 用户已有习惯，卡在中断、看不到效果或平台期 → `habit-streak-plateau`
- 用户要诊断「哪一环断了」的机制原因 → `habit-four-laws-audit`
- 用户处在过劳、急性倦怠或抑郁期，连两分钟都安排不动 → 先转 B 节安全分支

## R：原文锚点

1. "People who make a specific plan for when and where they will perform a new habit are more likely to follow through."（《Atomic Habits》· 第5章，第 125 行）
2. "The simple way to apply this strategy to your habits is to fill out this sentence: I will [BEHAVIOR] at [TIME] in [LOCATION]."（《Atomic Habits》· 第5章，第 127 行）
3. "Many people think they lack motivation when what they really lack is clarity. It is not always obvious when and where to take action."（《Atomic Habits》· 第5章，第 127 行）
4. "The habit stacking formula is: After I [CURRENT HABIT], I will [NEW HABIT]."（《Atomic Habits》· 第5章，第 141 行）
5. "When you start a new habit, it should take less than two minutes to do."（《Atomic Habits》· 第13章，第 271 行）
6. "Standardize before you optimize. You can’t improve a habit that doesn’t exist."（《Atomic Habits》· 第13章 · Chapter Summary，第 279 行）
7. "A commitment device is a choice you make in the present that controls your actions in the future."（《Atomic Habits》· 第14章，第 281 行）
8. "implementation intention , which is a plan you make beforehand about when and where to act. That is, how you intend to implement a particular habit."（《Atomic Habits》· 第5章，第 125 行）

## I：核心解释

1. **卡住起步的往往不是缺动机，是缺清晰**：模糊愿望不给大脑任何行动信号，先定清何时何地动手（R1、R3、R8）。
2. **执行意图（Implementation Intention）**：用时间和地点这两个最强自然提示，直接填出「我将在[时间]在[地点]做[行为]」（R2、R8）。
3. **习惯堆叠（Habit Stacking）**：把新习惯挂在每天雷打不动的既有动作之后，借旧神经通路自动触发新动作（R4）。
4. **两分钟规则（网关习惯）**：起步阶段把任何习惯缩到两分钟以内（读一页、穿跑鞋、写一句），先练会「现身」（R5）。
5. **先标准化，再优化**：不存在的习惯无法优化；先让两分钟版本稳定存在，再逐步加量（R6），必要时辅以承诺装置（R7）。

## A1：来源应用

- **英国 248 人锻炼实验**（第5章）：仅做动机宣讲几乎无提升，而填全「具体某天某时某地锻炼 20 分钟」执行意图的一组，每周至少锻炼一次的比例达 91%（对照组 35–38%）。
- **习惯堆叠锚点两标准**（第5章）：① 具体且可立刻执行（把「午休时做俯卧撑」改为「合上笔记本电脑时在桌边做 10 个俯卧撑」）；② 频率与新习惯一致（每日习惯不挂在每周一次的事件后）；完整锚点库与五档梯度表见 [references/habit-starter-design.md](references/habit-starter-design.md)。
- **两分钟网关映射**（第13章）：「每晚睡前读书」→「读一页」；「跑三英里」→「系上跑鞋鞋带」；「做 30 分钟瑜伽」→「铺开瑜伽垫」。

## A2：典型触发场景

- 「我要开始健身」，但没定哪天几点在哪做
- 「我想每天读书」，书买回家一直没翻开
- 想练英语口语或写作，却一直停在「等有空 / 等有灵感」
- 想把冥想或拉伸挂到早晨倒咖啡、下班换鞋等固定动作后面
- 每次定大目标三天就放弃，想设计一个不会半途而废的最小起点

## E：执行步骤

1. **把领域愿望压成具体动词行为**　输入：模糊愿望（`vague_wish`）与过去启动失败史（`past_start_failures`）→ 输出：单一可执行的动词行为（如把「多运动」压成「快走 20 分钟」，R3）。
   - 🔴 **CHECKPOINT**：若用户说的是抽象身份或领域（「我要变自律」「我要活得健康」）且提炼不出具体动作 → 先追问到具体动作，或先转 `habit-identity-votes` 完成身份改写再回来设计起点。
2. **选定提示路径并写出完整启动句**　输入：步骤 1 的具体行为 + 日常作息（`current_routines`）→ 输出：`cue_chosen`、`start_sentence`（执行意图 R2 或习惯堆叠 R4）与可选 `habit_stack_chain`。
   - 作息规律选执行意图（R2：`我将在[时间]在[地点]做[行为]`）；已有稳定锚点选习惯堆叠（R4：`在[既有习惯]之后，我将[新习惯]`）；若尚未定启动日，优先选周一或月初第一天起步。
   - 🔴 **CHECKPOINT**：检查提示是否含糊（「午休时」「有空时」）或频率错配（每日习惯挂在每周例会后）→ 任一不合标即打回更换，直到具体到可立刻执行且频率一致。
3. **按两分钟规则压缩成网关习惯**　输入：步骤 2 的启动句 → 输出：`two_minute_version`（真正 ≤2 分钟可做完的第一步，参照 [references/habit-starter-design.md](references/habit-starter-design.md) 五档梯度表，R5、R6）。
   - 若用户嫌两分钟太小没意义，直接引用 R6 说明「先标准化再优化，不存在的习惯无法改进」，并允许先练「只做两分钟就停」以建立现身惯性。
4. **四项启动过审验证与可选预备**　输入：`start_sentence` + `two_minute_version` → 输出：过审终稿 + 可选 `commitment_device`（R7）与 `cautions`。
   - 逐项核对：① 时间/锚点具体且可立刻执行；② 锚点频率与新习惯一致；③ 两分钟版真的 ≤2 分钟；④ 第一动作所需物品已就位（未就位先做 1 步环境预备，细化可转 `habit-least-effort`）。
   - 🛑 **CHECKPOINT（过劳与安全闸）**：若用户处于临床抑郁、急性倦怠或过劳期，连两分钟动作都排不动且伴有绝望/自伤信号 → 立即停止排习惯，转 B 节安全出口先照顾状态。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 启动句仍含糊 | 「每天有空的时候运动一下」 | 🛑 不放行：回步骤 2 钉死精确时间地点或具体前序动作（R2、R4） |
| 锚点频率错配 | 想每天冥想，却挂在「每周一开例会」后 | 🛑 必须换为每日必发生的稳定锚点（刷牙、倒咖啡、关电脑） |
| 伪两分钟版本 | 写着「最小版：跑 20 分钟 / 写 1000 字」 | 🛑 强制砍到真 ≤2 分钟（系跑鞋、写第一句）（R5） |
| 嫌两分钟太小拒绝执行 | 「读一页有什么用，不如直接读半章」 | 🛑 用 R6 纠偏：先标准化现身，稳住后再按五档梯度升级 |
| 物品未就位导致第一步卡死 | 跑鞋压在柜底、书在客厅书架顶层 | 🛑 补 1 步环境预备把首动物品放必经之路，或转 `habit-least-effort` |
| 反复设计启动句却永不开工 | 天天改计划表、零次实际执行 | 🛑 识别 motion vs. action 陷阱：今天按启动句实做 1 次两分钟版 |
| 急性倦怠、抑郁或自伤 | 连两分钟都提不起劲、绝望无力 | 🛑 **安全出口**：停止排习惯，先照顾身心状态并指向专业心理援助 |

**如果 X 失败 → Y**：
- 如果用户日程极其不规律（夜班、带娃、频繁出差）导致无法定时间锚 → 改用「事件锚」（如「孩子入睡关门后」「进酒店房门放下行李后」）并把两分钟版压到极简（R4、R5）。
- 如果用户一次想同时启动三五个新习惯 → 明确拒绝，要求只选 1 个最重要习惯先跑通两周，其余入候补清单。
- 如果用户想启动的是戒酒、戒赌等成瘾戒断目标 → 说明这超出启动设计范围，转 `habit-four-laws-audit` 移除提示并优先对接专业医疗支持。
- 如果用户出现重度抑郁、急性过劳或自伤念头 → 立即停止习惯设计，转专业心理与医疗援助（中国大陆 12356；紧急 120 / 110）。
- 如果引用的原书条目在 R1–R8 中未命中 → 回查 `sources/atomic-habits.txt` 第 5、13、14 章核验；未载明则明说，不编造出处。

**边界规则**：
1. **一次只启动一个习惯**：同时启动多个会互相挤占注意力与提示。
2. **门槛必须真 ≤2 分钟**：任何变相超过两分钟的「伪极简版」一律重拆（R5）。
3. **两分钟是入口不是终点**：稳住现身习惯后逐步按梯度升级（R6）。
4. **安全兜底**：出现临床抑郁、急性倦怠、自伤或自杀意念时停止习惯设计，只做提醒与陪伴并指向专业资源（中国大陆 12356；紧急 120 / 110）。

**自查清单**：
- [ ] 我的目标已压成一个具体动词行为，而非抽象领域词（R3）
- [ ] 我有一句完整的执行意图或习惯堆叠启动句（R2、R4）
- [ ] 我的提示具体、可立刻执行，且与新习惯频率一致
- [ ] 我的两分钟网关版真的能在两分钟内完成（R5）
- [ ] 启动第一动作所需的物品已经就位

## 📖 练习手册

1. **两栏锚点清单**：用 [references/habit-starter-design.md](references/habit-starter-design.md) 写出每天雷打不动做的事（刷牙、倒咖啡、关电脑）与每天必发生的事，从中挑 1 个作为堆叠锚点（R4）。
2. **五档强度梯度表**：把目标习惯写出「极易 → 极难」五档（如穿跑鞋 / 走 10 分钟 / 走 1 万步 / 跑 5K / 跑半马），前两周只要求完成第 1 档（R5、R6）。
3. **7 天两分钟现身测试**：按定好的启动句连续 7 天执行两分钟版，允许「做满两分钟就停」，只验收现身次数。

## 🚫 反例黑名单（不要做的事）

1. **在急性抑郁、严重过劳或自伤危机期硬排习惯计划** —— 必须先照顾状态并转专业支持。
2. **一次同时启动四五个新习惯** —— 提示互相打架，必定全线崩盘。
3. **把两分钟规则当最终目标永远不升级** —— 它是建立现身的入口，稳住后须按梯度推进（R6）。
4. **把「20 分钟轻运动」伪装成两分钟版本** —— 门槛太高直接导致拒绝启动（R5）。
5. **一直打磨计划表和打卡模板却从未实际动手** —— 陷入用准备代替行动的拖延陷阱。

## 灰色地带

- **作息极不固定（倒班、育儿、高频出差）**：放弃固定钟点（时间锚），全部改用稳定事件锚（如「换完家居服后」「洗完脸后」），并保留 1 分钟保底版。
- **用户想把「戒坏习惯」当新习惯启动**：戒断更需要移除提示与替代解，优先转 `habit-four-laws-audit` 与 `habit-environment-design`；若涉物质成瘾必须先就医。
- **两分钟版落地后很快想加量**：前 14 天忍住冲动先稳住频率（R6），连续现身 10 天以上再升到梯度表第 2 档。
- **用户正在接受专业心理或康复治疗**：以治疗师与医生方案为主，本启动设计仅作低负荷日常辅助。
