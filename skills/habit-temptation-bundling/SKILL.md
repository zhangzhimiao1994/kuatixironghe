---
name: habit-temptation-bundling
description: 诱惑捆绑与期待设计。当用户出现「知道该做却提不起劲、总先刷剧刷手机把正事拖没、想把爱做的事当牵引力拉动无聊但要紧的事」时使用；基于《Atomic Habits》第8章（第二定律：make it attractive），利用多巴胺期待机制与 Premack 原理，将「已有动作 → 该做的（need）→ 想做的（want）」串成带客观解锁门槛的捆绑链。严禁拿有害成瘾行为作奖励，不替代成瘾或心理危机治疗。
input_schema:
  required: [habit_to_start, thing_you_want, current_resistance]
  optional: [existing_rewards, time_slots, past_bind_attempts]
output_schema:
  primary:
    bundle_chain: string
    anticipation_design: string
    unlock_condition: string
  secondary: [supernormal_check, premack_note, cautions]
---

# 诱惑捆绑：把「该做的」和「想做的」绑成一条链

**来源**：`sources/atomic-habits.txt`（《Atomic Habits》第8章 How to Make a Habit Irresistible）｜证据等级：firsthand｜速查与工作纸：[references/habit-temptation-bundling.md](references/habit-temptation-bundling.md)

## 触发条件

**应该触发**：
- 用户说「我知道该运动 / 该打那通电话 / 该写报告，可就是提不起劲」
- 用户总是「先刷剧 / 先看新闻 / 先刷手机」，把正经事拖到没时间
- 用户问「有没有办法让我愿意做那些无聊但要紧的事」
- 用户一想到要做某件事就抗拒、能拖就拖
- 用户想把自己真爱做的事当牵引力，拉动该做的事

**不应触发**：
- 用户连明确行为都还没有，只是「想变自律」 → 先走 `habit-starter-design`
- 用户要的是「四环里哪一环断了」的机制诊断 → `habit-four-laws-audit`
- 用户要处理坏习惯的深层渴望来源（为什么越焦虑越想刷） → `habit-bad-habit-reframe`
- 用户要的是「加入一群同样在做的人」带来的社交吸引力 → `habit-social-circle`
- 用户其实是想给自己找一个「不先刷剧就没法干活」的放纵借口 → 转 B 节灰色地带

## R：原文锚点

1. "Habits are a dopamine-driven feedback loop."（《Atomic Habits》· 第8章 · THE DOPAMINE-DRIVEN FEEDBACK LOOP，第 181 行）
2. "dopamine is released not only when you experience pleasure, but also when you anticipate it."（《Atomic Habits》· 第8章 · THE DOPAMINE-DRIVEN FEEDBACK LOOP，第 181 行）
3. "It is the anticipation of a reward—not the fulfillment of it—that gets us to take action."（《Atomic Habits》· 第8章 · THE DOPAMINE-DRIVEN FEEDBACK LOOP，第 181 行）
4. "Scientists refer to these exaggerated cues as supernormal stimuli."（《Atomic Habits》· 第8章，第 175 行）
5. "A supernormal stimulus is a heightened version of reality—like a beak with three red dots or an egg the size of a volleyball—and it elicits a stronger response than usual."（《Atomic Habits》· 第8章，第 175 行）
6. "We have the brains of our ancestors but temptations they never had to face."（《Atomic Habits》· 第8章，第 179 行）
7. "The more attractive an opportunity is, the more likely it is to become habit-forming."（《Atomic Habits》· 第8章，第 177 行）
8. "Temptation bundling works by linking an action you want to do with an action you need to do."（《Atomic Habits》· 第8章 · HOW TO USE TEMPTATION BUNDLING TO MAKE YOUR HABITS MORE ATTRACTIVE，第 187 行）
9. "more probable behaviors will reinforce less probable behaviors"（《Atomic Habits》· 第8章 · HOW TO USE TEMPTATION BUNDLING TO MAKE YOUR HABITS MORE ATTRACTIVE，第 189 行）
10. "The habit stacking + temptation bundling formula is:"（《Atomic Habits》· 第8章 · HOW TO USE TEMPTATION BUNDLING TO MAKE YOUR HABITS MORE ATTRACTIVE，第 189 行）
11. "Doing the thing you need to do means you get to do the thing you want to do."（《Atomic Habits》· 第8章 · HOW TO USE TEMPTATION BUNDLING TO MAKE YOUR HABITS MORE ATTRACTIVE，第 191 行）
12. "Engineering a truly irresistible habit is a hard task, but this simple strategy can be employed to make nearly any habit more attractive than it would be otherwise."（《Atomic Habits》· 第8章 · HOW TO USE TEMPTATION BUNDLING TO MAKE YOUR HABITS MORE ATTRACTIVE，第 191 行）

## I：核心解释

1. **多巴胺驱动的是「期待」，而非得到后的满足**：习惯是多巴胺驱动的反馈回路；真正推着人行动的是对奖励的预期，不是享用奖励本身（R1、R2、R3）。
2. **警惕超常刺激（Supernormal Stimuli）**：现代零食、游戏、无限信息流都是被工程化的放大版现实，我们带着祖先的大脑面对前所未有的强刺激（R4、R5、R6）。
3. **诱惑捆绑与 Premack 原理**：越有吸引力的机会越容易成习惯；把高频想做的事（want）和低频该做的事（need）绑成先后链，用更可能发生的行为强化不太可能发生的行为（R7、R8、R9）。
4. **习惯堆叠 + 诱惑捆绑公式**：`在[已有习惯]之后，我做[该做的 need]；在[该做的 need]之后，我做[想做的 want]`，让「该做」成为打开「想做」的钥匙，而非管教式剥夺（R10、R11、R12）。

## A1：来源应用

- **Ronan Byrne 健身车联动 Netflix**（第8章）：写程序让 Netflix 只有当健身车骑到规定配速时才播放，一慢就暂停，用客观门槛锁住期待。
- **ABC 的 TGIT（Thank God It's Thursday）**（第8章）：把周四晚看剧和放松、红酒、爆米花绑定，让「周四晚八点」本身带出愉悦期待。
- **原书公式三例**（第8章）：早晨倒咖啡后说一件感恩的事（need）→ 再看新闻（want）；午休回来打三通客户电话（need）→ 再查体育新闻（want）；拿手机前做十个波比跳（need）→ 再刷社交软件（want）；完整链条模板与奖励体检表见 [references/habit-temptation-bundling.md](references/habit-temptation-bundling.md)。

## A2：典型触发场景

- 想去健身但一见跑步机就烦，总把运动推到明天
- 需要写报告、回邮件或整理账单，却总先刷半小时短视频
- 想练琴或学外语，一坐下就想点开追剧
- 家务、报销、整理桌面这类「要紧但无聊」的事长期堆积
- 「想做的事」已经变成拖延入口，正经事永远排在最后

## E：执行步骤

1. **配对具体的「该做（need）」与真回血的「想做（want）」**　输入：想启动的行为（`habit_to_start`）、真心喜欢的事（`thing_you_want`）与当前抗拒点（`current_resistance`）→ 输出：具体到画面的 need / want 一对 + `supernormal_check`（R5、R8）。
   - 用体检问句筛查 want：「做完这件事后，你是觉得回血有精神，还是更空更累？」
   - 🛑 **CHECKPOINT（超常刺激与成瘾安全闸）**：若用户选的 want 是酒精、赌博、抽烟、无限刷短视频或报复性熬夜这类「用完更糟」的坏习惯/超常刺激 → 立即否决并更换为正常强度的回血享受（听专辑、喝好咖啡、看一集限定剧、和朋友通话）；若涉成瘾或心理危机，转 B 节安全出口。
2. **用原书公式写出前后有序的捆绑链**　输入：步骤 1 的 need / want + 可用时段（`time_slots`）→ 输出：`bundle_chain`（`在[已有习惯]之后，我做[need]；做完[need]，我才做[want]`）与 `premack_note`（参照 [references/habit-temptation-bundling.md](references/habit-temptation-bundling.md)，R9、R10）。
   - 严格保持先后顺序（need 在前，want 在后），避免多任务同时干把专注力扯碎。
3. **设定客观可验证的解锁门槛**　输入：步骤 2 的捆绑链 → 输出：`unlock_condition` 与 `anticipation_design`（如「写完 1 个段落 / 打完 3 通电话 / 骑满 15 分钟」即解锁 want，R2、R3）。
   - 🔴 **CHECKPOINT**：检查两头——① 若 want 平时随时可得、无需过门，链条立刻失效，须限定该 want 仅由该 need 解锁；② 若 need 太大导致一周都解锁不了，先把 need 缩到 2 分钟级（细节转 `habit-starter-design`）确保链条先跑通兑现。
4. **7 天期待验收与钥匙框架校准**　输入：跑了一周的 1–2 条捆绑链 → 输出：保留 / 更换 want / 调门槛的判定 + `cautions`（R3、R11、R12）。
   - 🔴 **CHECKPOINT**：若链条让用户觉得像被管教剥夺（「不干活就不准爽」）→ 立即撤掉惩罚口吻，用 R11 改回「钥匙框架」（做完 need 意味着我有资格尽情享受 want）；若跑满一周期待仍为零，更换更具吸引力的 want 或调低门槛，不靠意志力硬撑。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| want 随时可得、没有解锁门槛 | 没做 need 也照样刷剧喝咖啡 | 🛑 链条失去牵引力：给 want 加客观解锁条件，或将其限定在 need 完成后专属（R3） |
| 拿坏习惯或超常刺激当奖励 | 用抽烟、喝酒、赌博、无限刷短视频当 want | 🛑 立即更换：这等于给坏习惯发薪水并拉高刺激阈值（R4、R5），换回血享受或转 `habit-bad-habit-reframe` |
| 一条链塞进四五件事 | 绑得太长太复杂，根本记不住 | 🛑 砍到最短：一条链只绑 1 个 need + 1 个 want（R8） |
| 把需专注的 need 和 want 同时干 | 边写报告边追剧，两边都崩 | 🛑 改为先后顺序（need → want）；仅限纯机械体力活可边听播客 |
| need 门槛太苛刻永远解锁不了 | 规定「写完三千字才准喝咖啡」 | 🛑 先缩 need 到 2 分钟级让期待兑现，细化转 `habit-starter-design` |
| 把捆绑做成惩罚管教 | 「不干完活不许享受」引发强烈逆反 | 🛑 回到 R11：改为「打开奖励的钥匙」视角，而非剥夺 |
| 伴随成瘾或心理危机 | 酒精/药物戒断、赌博成瘾或自伤念头 | 🛑 **安全出口**：停止捆绑设计，温和陪伴并指向专业医疗与心理援助 |

**如果 X 失败 → Y**：
- 如果用户举不出任何健康「想做的事」或对所有事都提不起兴趣 → 不硬凑捆绑链，排查是否处于低能量/倦怠状态；若是单纯坏习惯渴望问题，转 `habit-bad-habit-reframe` 或 `habit-four-laws-audit`。
- 如果用户实际上在借捆绑讨要放纵（「我不先看剧就没法干活」）→ 直接加上客观解锁门槛（先做 5 分钟 need 再解锁 want），立刻验证是真牵引还是拖延借口。
- 如果跑完一周发现期待感完全没升起来 → 更换更贴合个人喜好的 want，或核对卡点是不是不在渴望环（转 `habit-four-laws-audit`）。
- 如果涉及药物/酒精戒断、赌博成瘾、心理危机或自伤 → 立即停止策略设计，指向专业医疗与心理援助（中国大陆 12356；紧急 120 / 110）。
- 如果引用的原书条目在 R1–R12 中未命中 → 回查 `sources/atomic-habits.txt` 第 8 章核验；未载明则明说，不编造出处。

**边界规则**：
1. **只修吸引力环**：本 skill 处理第二定律（R7、R8）；提示摆放转 `habit-environment-design`，四环诊断转 `habit-four-laws-audit`。
2. **want 必须真喜欢且无害**：绝不把成瘾或消耗身心的行为放进奖励位（R4、R5）。
3. **先 need 后 want，门槛客观**：确保多巴胺在行动前因期待而升起（R2、R3）。
4. **安全兜底**：涉药物/酒精戒断、赌博成瘾、心理危机或自伤时只做提醒与陪伴，不做诊断，指向专业医疗与当地援助资源（中国大陆 12356；紧急 120 / 110）。

**自查清单**：
- [ ] 我已配对 1 个具体的 need 和 1 个真正回血的 want（R8）
- [ ] 我已确认 want 不是超常刺激成瘾物或逃避麻醉（R4、R5）
- [ ] 我已写出前后有序的堆叠+捆绑句（已有动作 → need → want）（R10）
- [ ] 我已设定客观可验证的解锁条件，且 need 难度足以在一周内多次兑现（R3）
- [ ] 跑了一周后，我感受到的是「期待钥匙」而非「被管教剥夺」（R11）

## 📖 练习手册

1. **双栏「门」字链条表**：用 [references/habit-temptation-bundling.md](references/habit-temptation-bundling.md) 左写 need、右写 want、中间写解锁门槛，每兑现 1 次就打勾，连续 7 天观察期待感变化。
2. **替换麻木奖励**：若某项 want 已让你麻木（刷完反而更空虚），本周换成 1 件真正让你回血的感官或社交小享受，对比效果。
3. **2 分钟门槛试跑**：把抗拒最大的 1 件 need 缩成 2 分钟版接入捆绑链，先连赢 5 天建立条件反射，再逐步抬回正常强度。

## 🚫 反例黑名单（不要做的事）

1. **拿抽烟、喝酒、赌博或无限刷短视频当奖励** —— 反向给坏习惯发薪水，加固成瘾（R4、R5）。
2. **把需要动脑的 need 和高分心的 want 同时做** —— 多任务必然摧毁专注质量。
3. **不设解锁门槛、want 平时随时随便享** —— 没门槛就没期待，链条形同虚设（R3）。
4. **用「不干活就不准爽」的管教口吻自我施压** —— 违背 R11，只会诱发逆反与拖延。
5. **把一条链塞满四五个步骤** —— 过度复杂导致大脑拒绝启动（R8）。
6. **跑了一周毫无期待还靠意志力硬扛** —— 说明 want 选错或门槛过高，必须改链而非硬顶。

## 灰色地带

- **用户借框架合理化先娱乐再工作（「我不看剧就没法干活」）**：用客观解锁条件检验——把顺序倒过来，先做 5 分钟最小 need 再解锁 15 分钟 want，能接受才是真捆绑。
- **纯机械重复劳动与音频享受同步**：如叠衣服、洗碗、慢走时同步听播客或有声书；因为不抢占同一份认知注意力，允许同步进行，但仍须以完成该劳动为前提。
- **奖励强度因人而异**：有人一杯手冲咖啡就足够，有人需要更具体的休闲时段；按「是否真能拉动期待、做完是否回血」校准，不照抄他人清单。
- **用户想拿有健康风险的嗜好当轻量奖励**：明确不纳入捆绑链，更换为无害的替代享受；若对该嗜好难以割舍，转 `habit-bad-habit-reframe` 拆解深层渴望。
