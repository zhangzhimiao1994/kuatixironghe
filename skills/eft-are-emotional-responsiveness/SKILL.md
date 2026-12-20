---
name: eft-are-emotional-responsiveness
description: 用 A.R.E. 三问给一段关系做"安全体检"——Accessibility（我能靠近你吗？）、Responsiveness（你能在情感上回应我吗？）、Engagement（你珍视我、留在我身边吗？）；并指出作者的核心发现：预测一段关系走向的，是"缺少情感回应性"，而不是"冲突有多激烈"。当用户问"我们这样算正常吗／还安全吗""是不是吵架多就完了""他对我还行，但我说不上来哪里不对""这段感情值不值得继续投入"时使用。不做临床诊断，也不适用于存在暴力、严重成瘾或长期婚外情的关系。
input_schema:
  required: [relationship_description, user_main_concern, conflict_level]
  optional: [partner_view_if_known, recent_turning_point, duration_of_pattern]
output_schema:
  primary:
    are_flags: string
    main_gap: string
    next_step: string
  secondary: [discussion_plan, safety_check]
---

# A.R.E. 三问：用"可及—回应—投入"给关系做安全体检

**来源**：`sources/hold-me-tight.txt`（《Hold Me Tight》PART ONE · Emotional Responsiveness — The Key to a Lifetime of Love）｜证据等级：firsthand｜速查与工作纸：[references/eft-are-emotional-responsiveness.md](references/eft-are-emotional-responsiveness.md)

## 触发条件

**应该触发**：
- 用户想判断"我们这段关系到底安不安全、正不正常"
- 用户问"是不是吵架多就一定会散""我们不怎么吵，就是很疏，算好吗"
- 用户说"他对我还行，可我心里空、觉得说不上来哪里不对"
- 用户想决定"还要不要继续投入、继续努力"
- 用户想给关系找一个可以反复自查的标准

**不应触发**：
- 用户要处理已经反复发生的具体争吵循环 → `eft-demon-dialogues`
- 用户要准备一次把心里话讲透的对话 → `eft-hold-me-tight-talk`
- 用户想理解"爱为什么本质上是依恋" → `eft-attachment-love-theory`
- 用户在为性、触碰困扰 → `eft-bonding-sex-touch`
- 用户在问整体依恋风格（焦虑／回避／安全）怎么分 → `attach-*` 家族

## R：原文锚点

1. "The basis of EFT is seven conversations that are aimed at encouraging a special kind of emotional responsiveness that is the key to lasting love for couples."（《Hold Me Tight》· PART ONE · Emotional Responsiveness）
2. "Accessibility: Can I reach you?"（《Hold Me Tight》· PART ONE · Emotional Responsiveness）
3. "Responsiveness: Can I rely on you to respond to me emotionally?"（《Hold Me Tight》· PART ONE · Emotional Responsiveness）
4. "Sensitive responsiveness always touches us emotionally and calms us on a physical level."（《Hold Me Tight》· PART ONE · Emotional Responsiveness）
5. "Engagement: Do I know you will value me and stay close?"（《Hold Me Tight》· PART ONE · Emotional Responsiveness）
6. "Emotional engagement here means the very special kind of attention that we give only to a loved one. We gaze at them longer, touch them more. Partners often talk of this as being emotionally present."（《Hold Me Tight》· PART ONE · Emotional Responsiveness）
7. "One easy way to remember these is to think of the acronym A.R.E. and the phrase “Are you there, are you with me?”"（《Hold Me Tight》· PART ONE · Emotional Responsiveness）
8. "Indeed, the lack of emotional responsiveness rather than the level of conflict is the best predictor of how solid a marriage will be five years into it."（《Hold Me Tight》· PART ONE · Where Did Our Love Go? Losing Connection）
9. "Try to remember that your partner is talking about how safe and connected he or she feels right now in your relationship, not about whether you are a perfect or imperfect partner."（《Hold Me Tight》· PART ONE · Emotional Responsiveness）
10. "In these moments of safe attunement and connection, both partners can hear each other’s attachment cry and respond with soothing care, forging a bond that can withstand differences, wounds, and the test of time."（《Hold Me Tight》· PART ONE · Emotional Responsiveness）

## I：核心解释

1. **要修的是"回应性"，不是"吵不吵"**：书里引 Ted Huston 的研究指出，婚姻垮掉不是冲突变多，而是爱意与情感回应性在减少；最能预测五年后关系是否稳固的，是缺少情感回应性，而不是冲突程度（R8）。
2. **三条各指什么**：
   - **Accessibility（可及）**：我伸手能不能碰到你——即使有疑虑、不安，也仍对伴侣保持开放，愿意理清自己的情绪去接住对方（R2）。
   - **Responsiveness（回应）**：你能不能在情感上接住我，优先回应依恋需要与恐惧；敏感回应总能触动情感并在身体层面安抚人（R3、R4）。
   - **Engagement（投入）**：只给所爱之人的特殊注意，伴侣常称为"情感上在场"（R5、R6）。
3. **一句话口令**：A.R.E. = "Are you there, are you with me?"（你在吗？你和我在一起吗？）（R7）。
4. **读的是"此刻"，不是终审判决**：伴侣谈的是此刻有多安全、多连接，不是在评判你是不是完美伴侣（R9）。
5. **A.R.E. 是后面七次对话的路标**：EFT 七次对话服务的正是这种情感回应性，让双方能听见彼此的依恋呼喊并安抚回应（R1、R10）。

## A1：来源应用

- **A.R.E. 问卷（15 题）**：可及、回应、投入三组各 5 题，逐条答 true/false，true 计 1 分，满分 15 分，详见 [references/eft-are-emotional-responsiveness.md](references/eft-are-emotional-responsiveness.md) 问卷全表。
- **计分界线**：**7 分及以上** → 接近安全纽带，可继续加厚；**低于 7 分** → 提示该用后续对话加强纽带，而非宣判关系结束。
- **讨论规则**：先谈对你最正面、最重要的那一题；再在安全感允许的前提下谈最触动情绪的那一题；目标是让对方调频到你的感受，**不批评、不指责**，每次各 5 分钟。

## A2：典型触发场景

- 关系表面没有大矛盾，用户却觉得"心里空、不亲"
- 两人几乎不吵架，但也不分享、不触碰、各过各的
- 用户困惑"他这样对我是爱我，还是只是习惯"
- 用户反复纠结"要不要继续投入"却说不清缺了什么
- 一方觉得关系很好、另一方觉得很不安全，两种体验并存
- 用户想建立一套可每周自查的关系安全指标

## E：执行步骤

1. **拆述现状并映射到 A/R/E 三条**　输入：用户对关系的描述、主要担心与冲突水平 → 输出：事件到可及（R2）／回应（R3）／投入（R5）的映射粗表。
   - 把用户说的具体互动分别归类（如"不吵但不聊、各自刷手机"指向投入缺失 R6；"一有事人就找不到"指向可及缺失 R2）。若用户以"不吵架"误判关系没问题，直接用 R8 点明回应性缺失比冲突更具预测力。
   - 🔴 **CHECKPOINT**：若用户不想要体检、只逼问"他到底爱不爱我"的终审判决 → 停住不给判决，引用 R9 说明三问测的是"此刻安全感"而非判决书，确认用户接受路标视角后再进入第 2 步。
2. **完成 A/R/E 读数与通堵定位**　输入：步骤 1 的映射粗表 → 输出：可及／回应／投入三处各标「通／部分／堵」，及 15 题问卷或精选自评读数（见 [references/eft-are-emotional-responsiveness.md](references/eft-are-emotional-responsiveness.md)）。
   - 允许单人自评，也允许双方各自打分并排对照；标出总分处于 ≥7 还是 <7 区间。
   - 🔴 **CHECKPOINT**：若用户把低分读成"我们没救了" → 立即校准：低分是此刻状态读数（R9），低于 7 分只代表该开始加厚纽带，而非散场判决。
3. **锁定最大缺口并写清双向清单**　输入：步骤 2 的通堵读数 → 输出：最堵的一条缺口 + 「我希望对方给我什么｜这一条上我能给什么」两栏清单。
   - 优先从最堵的一条切入（通常先看可及 R2 再看回应 R3、R4）；强制补齐"我能给什么"一栏，防止单向归责。
   - 🔴 **CHECKPOINT**：若用户打算拿问卷分数去"考"伴侣或逼对方认错 → 立即收回，按 R9 与 5 分钟讨论规则改写为"我想让你知道我在这条上此刻的感觉"，禁止用分数定罪。
4. **安全核查与定向分流下一步**　输入：步骤 3 的缺口与双向清单 → 输出：安全核查结论 + 唯一明确的下一步行动与路由。
   - 🛑 **CHECKPOINT（安全闸）**：若对话中出现推搡、暴力、威胁、害怕对方、严重成瘾、长期婚外情或自伤念头 → 立即停止体检与双人练习，转入 B 节安全出口与专业资源。
   - 安全前提成立时，按缺口路由：回应/投入堵但能平静谈 → `eft-hold-me-tight-talk`；一碰就炸 → `eft-raw-spot-deescalation`；反复卡在追退循环 → `eft-demon-dialogues`；核心卡在性/触碰 → `eft-bonding-sex-touch`。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把低分当判决书 | "才 5 分，说明我们没救了" | 🛑 用 R9 校准：分数读的是"此刻的感觉"，低于 7 分只提示该加强纽带，不是终审判决 |
| 只盯对方、不看自己 | "全是他的问题，他不回应我" | 🛑 强制补齐"这一条上我能给什么"一栏；A.R.E. 是双向回应系统（R10） |
| 拿分数当武器定罪 | 两人争"我做了这么多凭什么给低分" | 🛑 禁用分数指责，改回 5 分钟单向分享："我想让你知道我在这条上此刻的感觉" |
| 误把"不吵架"当安全 | "我们从不吵架，应该挺好的" | 🛑 用 R8 纠偏：关系滑坡始于情感回应性消失，冷漠与不回应比争吵更危险 |
| 反复自评替代行动 | 连续几周只打分、越评越焦虑 | 🛑 明确问卷只负责"看见"，按步骤 4 转入具体对话练习或专业陪伴 |
| 暴力／成瘾／长期出轨仍做体检 | 存在恐吓、控制或长期背叛却还在算分数 | 🛑 立即走安全出口：《Hold Me Tight》Introduction 写明不适用此类关系，转专业治疗师或安全支援 |

**如果 X 失败 → Y**：
- 如果用户只给"说不上来哪里不对"而缺具体互动事实 → 追问最近一周内一件让你觉得孤单或落空的具体小事，再映射到 A/R/E（R2、R3、R5）。
- 如果用户要求替其裁决"该不该分手／离婚" → 停在体检层，只给 A/R/E 缺口对照与边界，不替用户做人生决定。
- 如果在讨论中出现暴力、害怕对方、严重成瘾、长期婚外情或自伤危机 → 立即中止 A.R.E. 练习，转安全出口与专业求助，不做临床诊断。
- 如果用户引用的原书说法在 R1–R10 中未命中 → 回查 `sources/hold-me-tight.txt` 核验；未载明则明说，不编造出处。

**边界规则**：
1. **问卷是镜子，不是打分卡**：只用于看见此刻安全感（R9），不用于定罪或排高低。
2. **双向并行**：任何一条缺口都必须同时列出"我要什么"与"我能给什么"。
3. **单次讨论限 5 分钟**：先谈最正面一题，再谈最触动一题，超时即停，防止滑回辩论。
4. **不越界诊断**：不做临床评估、不贴人格标签；涉及就医、用药、危机只做提醒与陪伴。

**自查清单**：
- [ ] 我已把困扰明确归到可及／回应／投入中的具体一条
- [ ] 我完成了自己的读数，而不是替对方猜测
- [ ] 我同时写出了"我希望对方给什么"与"这一条上我能给什么"
- [ ] 我清楚低分只是此刻读数，不是关系完结的判决
- [ ] 我已核对不存在暴力、成瘾、长期出轨等安全红线

## 📖 练习手册

1. **做一遍 15 题 A.R.E. 问卷**：用 [references/eft-are-emotional-responsiveness.md](references/eft-are-emotional-responsiveness.md) 逐题作答，记下总分并圈出最堵的一条。
2. **七天三问日记**：连续 7 天每晚用 1–10 分记录：今天我能靠近他吗（A）？他回应我了吗（R）？我感到他在场珍视我吗（E）？
3. **双向对照纸**：把"我要什么"与"我能给什么"并排写在同一张纸上，核对两栏是否失衡。
4. **5 分钟调频对话**：先各用 5 分钟谈最正面的那一题，只听不评，再决定是否谈最触动的一题。

## 🚫 反例黑名单（不要做的事）

1. **用低分给对方定罪**（"你看才 3 分，都是你的错"）——把体检镜变成审讯武器。
2. **只测一次就下终身结论**——A.R.E. 是可反复复测的路标，不是一次性判决书。
3. **拿 A.R.E. 术语逼对方当场保证改变**——强逼承诺只会触发防御，改的是回应质地而非口头表态。
4. **把"不吵架"直接等同于关系安全**——忽视 R8 揭示的"回应性消失"早期警报。
5. **在暴力、恐吓、严重成瘾或长期出轨关系里继续做体检**——立即走安全出口，不留恋量表。
6. **超过 5 分钟把自评聊成旧账复盘**——一旦滑入辩论立即暂停。

## 灰色地带

- **一方高分、一方低分**：不必争谁更客观；两个读数都真实反映各自此刻的体验，把两张表并排看正是最好的对话起点。
- **用户只要"该不该分"的明确答案**：说明本工具只给此刻安全感路标，决定权在用户本人；可帮其看清缺口与可修复性，不代为裁决。
- **长期只有一方在主动回应**：单方努力可短期缓和，但非健康终点；把焦点转为"这一条双方能不能一起补"，评估是否需要专业伴侣咨询。
- **正在接受伴侣治疗的用户**：优先遵循治疗师节奏，本 skill 仅作课后理解与自查补充，不替代治疗方案。
