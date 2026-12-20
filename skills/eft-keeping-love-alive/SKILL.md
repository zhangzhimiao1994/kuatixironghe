---
name: eft-keeping-love-alive
description: 当关系已经好转、却担心"好不了多久又打回原形"时，用危险点绕行路、庆祝联结时刻、分离/重逢仪式、Safety First、韧性关系故事与未来爱情故事，把争来的改变留住并持续养护。当用户说"我们好不容易好起来，怕过几个月又变回去""他现在连再见都不说了像室友""一到钱和孩子的事就吵成你到底在不在乎我""我们好了伤疤忘了疼"时使用。不适用于尚未建立基本安全、或存在暴力、严重成瘾、长期婚外情的关系。
input_schema:
  required: [danger_points, positive_moments, rituals_preference]
  optional: [recurring_conflict_topic, turning_points, future_vision]
output_schema:
  primary:
    detour_plan: string
    safety_first_plan: string
    rituals_plan: string
  secondary: [resilient_story, future_love_story, attention_practice]
---

# 让爱活下去：把危险点变成绕行路，用仪式与故事把联结养下去

**来源**：`sources/hold-me-tight.txt`（《Hold Me Tight》PART TWO · Conversation 7: Keeping Your Love Alive）｜证据等级：firsthand｜速查与工作纸：[references/eft-keeping-love-alive.md](references/eft-keeping-love-alive.md)

## 触发条件

**应该触发**：
- 用户说"我们好不容易好起来，可我怕过几个月又打回原形"——担心复发
- 对方不再有日常小动作（出门拥抱、回家问候），用户觉得"像合租室友"
- 一讨论钱、孩子、家务等实际问题，就滑成"你到底在不在乎我"
- 用户想把关系带向未来，却说不清五年后两人想成为什么样子
- 用户说"我们好了伤疤忘了疼，能不能做点什么把好的状态留住"

**不应触发**：
- 伴侣关系基本安全还没建立、仍频繁陷在循环里 → 先走 `eft-demon-dialogues` / `eft-raw-spot-deescalation`
- 有一件具体的旧伤还没愈合 → 走 `eft-forgiving-injuries`
- 核心议题是性亲密的疏远 → 走 `eft-bonding-sex-touch`
- 当下仍在被施暴、被控制，或存在严重成瘾/长期出轨 → 走 B 节安全出口
- 把本 skill 当"浪漫惊喜点子库"——它处理的是依恋层面的日常养护

## R：原文锚点

1. "Probably, if you don’t actively care for your relationship, the gains you have fought for will fade. But love is like a language. If you speak it, it flows more and more easily. If you don’t, then you start to lose it."（《Hold Me Tight》· PART TWO · Conversation 7）
2. "love is a continual process of seeking and losing emotional connection, and reaching out to find it again. The bond of love is a living thing. If we don’t attend to it, it naturally begins to wither."（《Hold Me Tight》· PART TWO · Conversation 7）
3. "Recapping and reflecting on the danger points in your relationship where you slide into insecurity and get stuck in Demon Dialogues. This will allow you to figure out detours and shortcuts that lead you back into safe connection."（《Hold Me Tight》· PART TWO · Conversation 7 · Danger-Point Detours）
4. "Once emotional safety is established, one partner can bring up a problem in softer, less aggressive ways, and the other partner can stay emotionally engaged in the discussion, even if he or she does not agree with the view that is being presented."（《Hold Me Tight》· PART TWO · Conversation 7 · Safety First）
5. "Rituals are an important part of belonging. They are repeated, intentional ceremonies that recognize a special time or connection."（《Hold Me Tight》· PART TWO · Conversation 7 · Separation and Reunion Rituals）
6. "Your Resilient Relationship Story should recap how you both have been stuck in insecurity and then found ways to move out of those mires together."（《Hold Me Tight》· PART TWO · Conversation 7 · Resilient Relationship Story）
7. "Creating a Future Love Story. This story outlines what you want your bond to look like five or ten years down the road and how you would like your partner’s help in making the vision a reality."（《Hold Me Tight》· PART TWO · Conversation 7 · Future Love Story）
8. "This attention is the oxygen that keeps a relationship alive and well."（《Hold Me Tight》· PART TWO · Conversation 7 · Holding On to Positive Changes）

## I：核心解释

1. **爱是活物，更是需要常说的语言**：如果不主动照看，好不容易争来的改变就会褪色；爱像一门语言，常说越流利，不说就生疏，联结本身会自然枯萎（R1、R2）。
2. **危险点绕行路（Danger-Point Detours）**：提前在平静时复盘各自会从哪里滑回不安全与恶魔对话，预先定好能拉回安全的救场话，而不是等吵起来现编（R3）。
3. **仪式是归属感的锚，注意力是关系的氧**：反复且有意识的分离与重逢仪式（出门抱一下、回家问候、固定分享时段）把关系稳稳安放在嘈杂日常里，持续的注意力正是维持关系鲜活的氧气（R5、R8）。
4. **Safety First（先安全，再解题）**：先围绕卡住的现实问题（钱、育儿、家务）做一次 A.R.E. 对话，把底下依恋恐惧拆干净，再作为团队解题，即使意见不同也能保持情感在场（R4）。
5. **用两个故事固化新的内在模型**：把"如何卡住又一起走出"写成韧性关系故事（R6），把五到十年愿景与互助请求写成未来爱情故事（R7），让正向改变真正留下来。

## A1：来源应用

- **Conversation 7 六件养护动作**（全套脚手架见 [references/eft-keeping-love-alive.md](references/eft-keeping-love-alive.md)）：① 危险点绕行路（触发点→恐惧→救场请求句）；② 庆祝细小联结时刻与转折点；③ 分离/重逢与固定分享仪式（少而真）；④ Safety First 先谈依恋再解实务；⑤ 五要素韧性关系故事；⑥ 五到十年未来爱情故事与当下最小一步。

## A2：典型触发场景

- 伴侣深谈或咨询后明显好转，但害怕"这次能撑多久"
- 下班各忙各的，出门拥抱、回家问候、睡前聊天不知何时消失
- 每次谈钱、家务、孩子，谈着谈着就滑成"你根本不在乎我"
- 两人各有未来打算，却从未一起谈过"五年后我们想怎样"
- 一方想加点日常仪式，另一方嫌"刻意做作"

## E：执行步骤

1. **复盘危险点，铺好绕行路**　输入：双方各自易滑回不安全的触发时刻 → 输出：「触发点 → 底层恐惧 → 预先约定的救场句」绕行清单（R3，格式见 [references/eft-keeping-love-alive.md](references/eft-keeping-love-alive.md)）。
   - 每人写 2–3 个高频危险点并配一句平静时约好的绕行请求（如"你沉默转开时，说一句我还在"）。
   - 🔴 **CHECKPOINT**：若一复盘危险点就吵起来、滑进互相指责 → 立即停步，说明基本安全未稳，先退回 `eft-demon-dialogues` 或 `eft-raw-spot-deescalation`。
2. **点名联结时刻并定 1–2 条分离/重逢仪式**　输入：近期温暖瞬间与双方作息偏好 → 输出：至少 1 个共同确认的联结时刻/转折点 + 1–2 条具体到时间与动作的日常仪式（R5、R8）。
   - 仪式宁可少而真（如出门前拥抱、周五晚 30 分钟专属分享）；若一方说"想不起好时刻"，门槛降到近一周一件极小暖事，仍找不到则回前置对话。
   - 🔴 **CHECKPOINT**：若一方觉得仪式刻意做作或有被逼感 → 缩减到对方唯一愿意接受的 1 条最小动作，明确这是"我在乎你的标记"而非表演。
3. **对卡住的老问题执行 Safety First**　输入：一个反复无解的实际议题（钱/孩子/家务） → 输出：围绕该议题的 A.R.E. 恐惧/需要陈述 + 团队解题方案（R4）。
   - 严守顺序：先问"这个话题一上来你最怕什么、最需要我做什么"，等两人都被听见再谈分工与方案；若讨论重滑指责，立刻停方案回感受。
4. **共写韧性关系故事与未来爱情故事**　输入：前 3 步沉淀的材料 → 输出：一段韧性关系故事（R6）+ 五到十年未来愿景（R7）+ 各自本周就能做的一件小事。
   - 🛑 **CHECKPOINT（安全闸）**：若写故事时翻出未愈合的重大旧伤导致情绪失控 → 暂停写故事，转 `eft-forgiving-injuries` 先处理旧伤；若发现存在暴力、控制、严重成瘾或长期婚外情 → 立即中止经营练习，转 B 节安全出口。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把养护当成"一次性手术" | 做完一次就以为从此一劳永逸 | 🛑 用 R1、R2 校准：爱是要持续照看的活物，把仪式与绕行路排进日常 |
| 只堆浪漫仪式、不碰危险点 | 安排一堆约会却对触发点避而不谈 | 🛑 退回步骤 1 补齐危险点绕行路（R3），仪式不是遮盖雷区的装饰 |
| 复盘危险点滑回翻旧账 | "你上次就是这样搞砸的"互相指责 | 🛑 拉回三栏结构：只写"触发→我怕什么→救场句"，禁止人格审判 |
| 拿 Safety First 逃避解实务 | 借口"先谈感受"永远不落实家务或财务方案 | 🛑 明确 R4 是"先安全、后解题"，A.R.E. 完成后必须回到团队方案 |
| 用未来故事单向施压 | "你不答应这个五年规划就是不爱我" | 🛑 用 R7 纠偏：未来故事是互相请求支持，不是单方定条件 |
| 存在暴力／成瘾／长期出轨仍谈经营 | 当下受威胁控制或长期隐瞒却在做仪式表 | 🛑 立即走安全出口：《Hold Me Tight》Introduction 写明不适用，转专业治疗师 |

**如果 X 失败 → Y**：
- 如果基本安全还没稳、复盘立刻引爆争吵 → 暂停养护流程，先退回 `eft-demon-dialogues` / `eft-raw-spot-deescalation`。
- 如果写韧性故事时撞上未愈合旧伤 → 暂停写故事，先转 `eft-forgiving-injuries` 疗愈后再回来整合。
- 如果出现暴力、控制、严重成瘾、长期婚外情或自伤危机 → 立即中止经营练习，转安全出口与专业求助。
- 如果用户引用的原书说法不在 R1–R8 → 回查 `sources/hold-me-tight.txt` Conversation 7 核验；未见则明说，不编造出处。

**边界规则**：
1. **前提是内圈已稳**：本 skill 用于"留住并养大改变"，不用于替代前置安全建立。
2. **仪式重注意力不重形式**：核心是把注意力持续放回关系（R8），而非制造义务感。
3. **Safety First 严守先后**：先安抚依恋恐惧，再作为团队解实际问题（R4）。
4. **安全红线优先**：暴力、成瘾、长期出轨一律转专业治疗师。

**自查清单**：
- [ ] 我写出了至少 1–2 个危险点及事先约好的救场绕行话术
- [ ] 我们互相确认了至少 1 个温暖联结时刻或关系转折点
- [ ] 我们定下了 1–2 条具体到时间与动作的分离/重逢仪式
- [ ] 面对老问题，我们做到了先做 A.R.E. 再谈具体方案
- [ ] 我们写出了韧性关系故事雏形与未来爱情故事，并各选了一件本周小事

## 📖 练习手册

1. **危险点绕行表**：用 [references/eft-keeping-love-alive.md](references/eft-keeping-love-alive.md) 写下 2 个易失衡信号与救场请求句（R3）。
2. **点名小确幸**：挑一件这周让你心软的小事，直接告诉对方它对你意味着什么。
3. **定一条日常仪式**：选一个每天都能做的分离或重逢动作（如出门抱 5 秒、睡前聊 10 分钟，R5）。
4. **Safety First 实战**：挑一个总吵架的老问题，先各说 3 分钟依恋恐惧与需要，再一起定方案（R4）。
5. **两个故事一页纸**：用工作纸脚手架各写 5 句韧性故事与 5 句未来爱情故事（R6、R7）。

## 🚫 反例黑名单（不要做的事）

1. **把关系养护变成单向绩效任务**（"我都做了这么多仪式，你呢"）——单向包办会催生新怨气。
2. **用浪漫形式替代危险点复盘与 A.R.E. 对话**——没有安全的仪式只是空壳。
3. **在持续暴力、控制、成瘾或出轨中谈"经营保鲜"**——立即走安全出口。
4. **把未来爱情故事当成逼伴侣签字画押的条件**——违背 R7 互相请求支持的本意。
5. **把"注意力是氧（R8）"曲解成时刻查岗与监控**——关注是在场与珍惜，不是控制。

## 灰色地带

- **一方积极、另一方觉得"没时间/没必要"**：不强推整套清单，从对方能接受的最小一条仪式（如每天 5 分钟问候）做起，让正向体验带动意愿。
- **把韧性故事写成对伴侣的秋后算账**：一旦滑向"你以前多差劲"，立刻拉回"我们当时如何一起被圈套住、又如何一起走出来"（R6）。
- **养护中核心卡点其实是性疏远**：转 `eft-bonding-sex-touch` 专门处理性与触碰，再把收获纳入日常仪式。
- **正在接受伴侣治疗的用户**：优先遵循治疗师节奏，本 skill 仅作巩固练习补充。
