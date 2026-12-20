---
name: eft-attachment-love-theory
description: 用依恋视角回答"浪漫之爱到底是什么"——爱不是交易，也不只是激情余温，它是与母婴同源的依恋纽带：我们需要一个可以依赖的人，害怕时能转向他（safe haven），去闯世界时知道他在（secure base）。纽带受威胁时会触发 primal panic（原初恐慌），表现为追逼或退避。当用户说"激情为什么总会淡""成年人的爱就是搭伙过日子""一吵架就慌怕被丢下""我是不是太依赖太黏了"时使用。不贴人格标签，也不适用于暴力、严重成瘾或长期婚外情关系。
input_schema:
  required: [current_belief_about_love, presenting_reaction, relationship_context]
  optional: [early_attachment_history, recent_loss_or_threat, partner_reaction]
output_schema:
  primary:
    attachment_reframe: string
    panic_and_protest_read: string
    next_step: string
  secondary: [safe_haven_need, secure_base_image, primal_panic_cue]
---

# 浪漫之爱就是依恋：把"要不要靠太近"换成"我在不在、你在不在"

**来源**：`sources/hold-me-tight.txt`（《Hold Me Tight》Introduction；PART ONE · Love — A Revolutionary New View & Where Did Our Love Go?）｜证据等级：firsthand｜速查与工作纸：[references/eft-attachment-love-theory.md](references/eft-attachment-love-theory.md)

## 触发条件

**应该触发**：
- 用户用"交易／搭伙／合伙"来理解感情："婚姻不就是过日子""他对我好，我对他好，就这样"
- 用户困惑"为什么热恋会淡""没有激情了是不是就不爱了"
- 用户描述一有冲突就慌，想立刻抓住对方，或想立刻走开、关掉感受
- 用户自责"我是不是太依赖他了、太黏、太没出息"
- 用户想搞懂"为什么为一件小事能吵到像要分手"

**不应触发**：
- 用户要处理已经反复发生的具体争吵循环 → `eft-demon-dialogues`
- 用户要准备一次把心里话讲透的对话 → `eft-hold-me-tight-talk`
- 用户想给这段关系逐条做"安不安全"的体检 → `eft-are-emotional-responsiveness`
- 用户在问性、触碰在关系里的位置 → `eft-bonding-sex-touch`
- 用户问的是依恋风格（焦虑／回避）怎么识别、怎么约会 → `attach-*` 家族

## R：原文锚点

1. "Romantic love was all about attachment and emotional bonding. It was all about our wired-in need to have someone to depend on, a loved one who can offer reliable emotional connection and comfort."（《Hold Me Tight》· Introduction）
2. "We now know that love is, in actuality, the pinnacle of evolution, the most compelling survival mechanism of the human species."（《Hold Me Tight》· PART ONE · Love — A Revolutionary New View）
3. "This drive to emotionally attach — to find someone to whom we can turn and say “Hold me tight” — is wired into our genes and our bodies."（《Hold Me Tight》· PART ONE · Love — A Revolutionary New View）
4. "We need emotional attachments with a few irreplaceable others to be physically and mentally healthy — to survive."（《Hold Me Tight》· PART ONE · Love — A Revolutionary New View）
5. "In contrast, Bowlby talked about “effective dependency” and how being able, from “the cradle to the grave,” to turn to others for emotional support is a sign and source of strength."（《Hold Me Tight》· PART ONE · Love — A Revolutionary New View）
6. "Simply holding the hand of a loving partner can affect us profoundly, literally calming jittery neurons in the brain."（《Hold Me Tight》· PART ONE · Love — A Revolutionary New View）
7. "Her brain imaging studies show that rejection and exclusion trigger the same circuits in the same part of the brain, the anterior cingulate, as physical pain."（《Hold Me Tight》· PART ONE · Love — A Revolutionary New View）
8. "What couples and therapists too often do not see is that most fights are really protests over emotional disconnection."（《Hold Me Tight》· PART ONE · Where Did Our Love Go? Losing Connection）
9. "We are swamped by what neuroscientist Jaak Panksepp of Washington State University calls “primal panic.” Then we generally do one of two things: we either become demanding and clinging in an effort to draw comfort and reassurance from our partner, or we withdraw and detach in an attempt to soothe and protect ourselves."（《Hold Me Tight》· PART ONE · Where Did Our Love Go? Losing Connection）

## I：核心解释

1. **爱是依恋纽带，不是交易或激情余温**：浪漫之爱本质是写入基因的情感连结需求——需要一个能提供可靠情感连接与安慰的人（R1、R3）。
2. **依恋是生存机制，依赖是力量来源**：爱是人类进化的生存机制，与食物、水同级（R2、R4）。Bowlby 称能从摇篮到坟墓向爱人求助为"有效依赖"（effective dependency），这是力量的标志而非软弱（R5）。
3. **safe haven 与 secure base 是一体两面**：受惊不安时转向对方求安慰（safe haven，避风港）；确信对方在背后托底才敢探索世界（secure base，安全基地）。神经科学研究也证实，握住爱人的手能直接安抚大脑应激反应（R6），而被拒绝排斥会激活与躯体疼痛相同的脑区（R7）。
4. **断联触发原初恐慌（primal panic）**：爱人是挡风的屋檐，一旦感到对方不可得或不回应，大脑恐惧中枢立刻拉响警报，人被原初恐慌淹没，本能分岔为两路：**追**（要求、抓紧）或**退**（抽离、冷掉）（R9）。
5. **大多数争吵是抗议断联**：表面在吵家务、金钱或小事，底下是在抗议情感断联，反复追问"我能不能指望你、你在不在我身边"（R8）。

## A1：来源应用

- **依恋语言重述**：把"谁对谁错"改写成"我在问你在不在"，把攻击与沉默都读作依恋警报（详见 [references/eft-attachment-love-theory.md](references/eft-attachment-love-theory.md) 翻译对照表）。
- **区分 safe haven 与 secure base**：明确此刻想要的是安慰（抱抱、被听见）还是底气（知道你站在我这边），避免混着要、对方也混着给。
- **定位警报触发瞬间**：按 Bowlby 规律检查警报来自外部不确定还是关系连结的负向变化；触发的关键是"当事人的感知"。
- **抓住重连窗口**：威胁退去后存在短暂的重连窗口，在负面防御接管前先认出自己的追或退。

## A2：典型触发场景

- 一方为"他总看手机不看我"大发雷霆，事后觉得自己小题大做
- 热恋期过去后，用户怀疑"没激情了是不是就不爱了"
- 用户自责"我知道该独立、不该那么需要他，可我做不到"
- 两人从"谁倒垃圾"瞬间滑到"你根本不在乎这个家"
- 一方越追、一方越冷，双方都觉得自己才是被抛下的人
- 用户困惑：为什么被冷落时的痛像身体受伤一样真切

## E：执行步骤

1. **切换依恋镜头，重述当前困惑**　输入：用户对爱的既有信念与困扰 → 输出：一句依恋视角的重述（对应 R1、R5、R8）。
   - 把"他不爱我了／我太黏人了"改写为"我在确认：需要你的时候，你在不在"，并借 R2、R5、R7 正常化依恋需求与被冷落时的痛感。
   - 🔴 **CHECKPOINT**：若用户强烈抗拒"依赖"二字（"我才不要靠任何人"）→ 不硬灌，改用 secure base 视角切入（"有人兜底才更敢自己闯"，R5）；仍抗拒则跳过术语，直接进入第 2 步。
2. **定位"警报拉响"的具体瞬间（Key Moment）**　输入：最近一次不舒服或起冲突的经过 → 输出：触发时刻、外部/关系线索与身体反应记录（对照 [references/eft-attachment-love-theory.md](references/eft-attachment-love-theory.md) 警报记录表）。
   - 区分警报源于外部世界不确定还是感到与伴侣连结出现负向变化，确认"感知即触发点"。
   - 🔴 **CHECKPOINT**：若用户只能说出愤怒、说不出害怕 → 允许停在愤怒层，说明愤怒常用来保护底层恐慌（R9），只记录当时身体反应，不逼其承认"我害怕"。
3. **翻译默认动作：追还是退，想要 safe haven 还是 secure base**　输入：步骤 2 的关键瞬间 → 输出：追/退动作判定 + 一句底层依恋台词 + 所需功能（safe haven / secure base）。
   - 按 R9 把追逼翻译为"看见我、陪着我、我需要你"，把抽离翻译为"别再伤到我、我先关掉感受保安全"。
   - 🔴 **CHECKPOINT**：若用户拿着这套翻译去给对方贴标签定罪（"你看他就是回避型"）→ 立即收回，将焦点拉回"那一刻你在保护什么、你想确认什么"。
4. **安全核查并定向分流下一步**　输入：步骤 3 的依恋翻译 → 输出：安全核查结论 + 明确可执行的下一步路由。
   - 🛑 **CHECKPOINT（安全闸）**：若关系存在暴力、威胁、害怕对方、严重成瘾、长期婚外情或自伤念头 → 立即停止依恋功课，转 B 节安全出口。
   - 安全前提成立时定向分流：想知道关系此刻安不安全 → `eft-are-emotional-responsiveness`；总在追退里打转 → `eft-demon-dialogues`；一碰小事就炸 → `eft-raw-spot-deescalation`；准备直接说出需要 → `eft-hold-me-tight-talk`。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把依恋听成"有病／太黏人" | "所以我就是过度依赖，必须戒掉" | 🛑 用 R4、R5 纠偏：依恋是生存需求，有效依赖是力量；要调的是表达方式，不是需求本身 |
| 拿理论给伴侣发鉴定书 | "你就是典型回避型／焦虑型" | 🛑 收回标签，改写为"那一刻我们之间发生了什么" |
| 只点头懂道理、不落瞬间 | "讲得真对"却说不出具体哪一刻触发 | 🛑 退回步骤 2，必须落到最近一次具体事件与身体感觉 |
| 用进化论合理化不行动 | "基因决定的，我也改不了" | 🛑 明确机制用于看懂而非躺平，立刻落到步骤 4 的下一步练习 |
| 伴侣长期持续不回应仍单方掏心 | 反复伸手长期落空导致持续消耗 | 🛑 保护用户免于反复受伤，提醒单方持续付出并非健康终点 |
| 暴力／成瘾／长期出轨仍做功课 | 存在推搡、恐吓、控制或长期隐瞒 | 🛑 走安全出口：《Hold Me Tight》Introduction 写明不适用，转专业治疗师或安全支援 |

**如果 X 失败 → Y**：
- 如果用户只给抽象抱怨而缺具体冲突经过 → 停在步骤 2，追问最近一次让你突然心慌或冷掉的具体时间、一句话或动作。
- 如果用户想直接学习"让他别走的操控话术" → 拒给操控脚本，说明依恋视角重在看清机制与真实表达，转 `eft-hold-me-tight-talk` 并守住不操控边界。
- 如果出现暴力、害怕对方、严重成瘾、长期婚外情或自伤危机 → 立即中止练习，转安全出口与专业求助，不做心理诊断。
- 如果需要引用书内未列在 R1–R9 的观点 → 回查 `sources/hold-me-tight.txt` 核对；查无依据则明说，不编造出处。

**边界规则**：
1. **先换镜头再动手**：本 skill 负责用依恋视角看懂机制，具体拆循环与对话交给后续对应 skill。
2. **依恋不是宿命**：安全连结可以通过互动重建，不用依恋概念给关系判死刑。
3. **感知即真实**：不争论威胁"客观上大不大"，直接处理当事人感受到的断联警报。
4. **不越界诊断**：不贴临床标签；涉及就医、用药、危机时只做提醒与陪伴。

**自查清单**：
- [ ] 我能把这次不舒服改写成"我在问你在不在"，而非"他哪里做错了"
- [ ] 我指出了警报是在哪一个具体瞬间被拉响的
- [ ] 我分清了此刻需要的是 safe haven（安慰）还是 secure base（底气）
- [ ] 我认出了自己在恐慌时的默认动作是追还是退
- [ ] 我已核对关系中不存在暴力、成瘾、长期出轨等安全红线

## 📖 练习手册

1. **一句话重写**：挑最近一次争执，用"我其实是在问：______在不在"重写事件。
2. **两副功能对照**：写出你最近一次需要 safe haven（安慰）和一次需要 secure base（底气）的具体场景。
3. **三天警报日志**：连续 3 天记录"哪一刻我忽然不安"，标出是外部压力还是关系连结信号。
4. **追退自查**：用 [references/eft-attachment-love-theory.md](references/eft-attachment-love-theory.md) 勾选近两周你在慌乱时的默认动作。
5. **反自责卡片**：抄下 R4、R5、R7 三条依据，在自责"我是不是太黏人"时拿出来核对。

## 🚫 反例黑名单（不要做的事）

1. **拿"你只是依恋焦虑"当挡箭牌**去否定伴侣合理的需求，用理论关掉对话。
2. **把沉默、忙碌或只谈事务当成"不需要依恋"的证明**——这些常是恐慌下的退避伪装（R9）。
3. **逼迫对方承认"你其实怕被抛弃"**——审问与逼供本身会再次拉响对方的断联警报。
4. **用"进化和基因决定的"替伤害行为开脱**——机制解释反应，不为伤人行为免责。
5. **把本 skill 当成测依恋类型（焦虑/回避/安全）的分类工具**——此类需求应转 `attach-*` 家族。
6. **在暴力、恐吓、严重成瘾或长期出轨关系里继续做依恋练习**——立即走安全出口。

## 灰色地带

- **一方想学依恋视角、另一方觉得小题大做**：允许单人先做步骤 1–3 看清自己的警报与动作，但明确长期单方努力不等于关系修复。
- **用户确实极度黏附、不允许伴侣有任何个人边界**：区分"需要可靠回应"（健康依恋）与"取消对方全部空间"（失衡控制），两者都要摊开谈清。
- **用户同时处于外部重大压力（失业、亲人重病）**：外部不确定本身就会拉响依恋警报，先安顿安全感，不急于把所有压力都归咎于感情变质。
- **正在接受伴侣治疗的用户**：优先遵循治疗师安排，本 skill 仅作理解补充，不替代治疗方案。
