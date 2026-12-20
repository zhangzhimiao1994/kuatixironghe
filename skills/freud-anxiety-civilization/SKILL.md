---
name: freud-anxiety-civilization
description: 用弗洛伊德 1926 年焦虑信号理论与 1930 年文明批判做历史文本解读。当用户说「心慌、睡不好、说不清怕什么」「控制不住担心、回避」，或因系统性压力说「越努力越痛苦／环境是不是有问题」时使用。先排医疗与危机，分清现实危险、信号焦虑与文明代价，再给可打勾的小行动；不作诊断、不制造无望。
input_schema:
  required: [anxiety_signal, trigger_event]
  optional: [somatic_symptoms, avoidant_behavior, systemic_pressure_context]
output_schema:
  primary: {signal_type: string, danger_mapping: string, defense_identified: string}
  secondary: [civilization_cost_note, minimal_action, follow_up_prompts]
---

# 焦虑信号与文明批判：先看危险，再谈代价

**来源**：`sources/freud-complete-works.txt`（Ivan Smith 编 *Freud – Complete Works*）｜**配套速查**：[`references/freud-anxiety-civilization.md`](references/freud-anxiety-civilization.md)（R 索引、危险—丧失表、外部压力审计与行动复盘）
**理论边界**：1926 年焦虑理论与 1930 年文明批判是弗洛伊德的历史理论，不是现代诊断或实证社会学。文明「代价」只能作理解痛苦的框架，不能用来断言某个制度必然如何，也不能把现实压迫说成个人神经症。本 skill 不作诊断，不替代医疗、法律、劳动或心理专业帮助。

**回答纪律**
1. **先安全，再分析**：第一次回复先看有无急性身体危险、恐慌／解离、自伤／伤人；有就 STOP 与转介。
2. **现实优先**：先承认可核实的外部压力（霸凌、超时、制度不公），再说内在危险／丧失；「都是你想太多」是反例。
3. **不制造无望**：文明批判不得以「系统不会变」收尾；必须落到一个现在可做、可打勾、可撤回的小步。
4. **一轮完成**：给初步分型、危险表和最小行动；不因为「确认」停住。只有危机、身体急症、严重解离才停。
5. **不作诊断**：不说「你有焦虑症／你们公司有病」；只描述信号、现实条件和可行动空间。

## 触发条件

**应该触发**
- 心慌、睡不好、持续担心、回避，且「说不清到底怕什么」；影响日常。
- 一想到某场合就紧张、躲开；伴有身体紧绷或失眠（先排医疗）。
- 系统性压力：职场霸凌、长期超时、制度不公，用户说「越努力越痛苦」「是不是环境本身有问题」。
- 过度罪疚：「怎么做什么都不对」「是不是只有我这么痛苦」。
- 用户明确要弗洛伊德的焦虑／《文明及其不满》视角。

**不应触发**
- 明确、即刻的外部危险（正在被威胁、暴力、跟踪）→ 先安全计划与报警／求助，不做「焦虑分析」。
- 短期考试／面试紧张、失恋头几天难过 → 常规应对与支持；不深度病理化（若持续或功能受损再评估）。
- 焦虑 + 反复检查／洗手／仪式 + 回避 → [`freud-anxiety-defense`](../freud-anxiety-defense/SKILL.md)。
- 创伤闪回、反复创伤梦、解离 → [`freud-death-drive-repetition`](../freud-death-drive-repetition/SKILL.md) / [`freud-trauma-hysteria`](../freud-trauma-hysteria/SKILL.md)。
- 胸痛、呼吸困难、心悸、晕厥等未排查的躯体症状 → 先医疗评估，不先归为焦虑。
- 持续无望、自伤意念、无法保证安全 → STOP，走危机处置。
- 纯理论「文明是什么」无个人压力 → [`freud-development-overview`](../freud-development-overview/SKILL.md)。

## R：原文锚点

1. "It was anxiety which produced repression and not, as I formerly believed, repression which produced anxiety."
   —— *Inhibitions, Symptoms and Anxiety* (1926d), Chapter IV.
   中译：是焦虑产生了压抑，而不是我以前相信的那样，压抑产生了焦虑。
2. "the ego is the actual seat of anxiety"
   —— *Inhibitions, Symptoms and Anxiety* (1926d), Chapter I.
   中译：自我才是焦虑的真正所在。
3. "Anxiety is not newly created in repression; it is reproduced as an affective state in accordance with an already existing mnemic image."
   —— *Inhibitions, Symptoms and Anxiety* (1926d), Chapter I.
   中译：焦虑不是在压抑中新生，而是按已有记忆痕迹图像被再现的情感状态。
4. "Anxiety is the reaction to danger."
   —— *Inhibitions, Symptoms and Anxiety* (1926d), Chapter X.
   中译：焦虑是对危险的反应。
5. "A danger-situation is a recognized, remembered, expected situation of helplessness."
   —— *Inhibitions, Symptoms and Anxiety* (1926d), Chapter XI, Addendum B.
   中译：危险情境是被认出、记住、预期到的无助处境。
6. "One feels inclined to say that the intention that man should be 'happy' is not included in the plan of 'Creation'."
   —— *Civilization and Its Discontents* (1930a), Chapter II.
   中译：人们不禁要说，人应当幸福的意图并不包含在「造物」的计划中。
7. "Man has, as it were, become a kind of prosthetic God. When he puts on all his auxiliary organs he is truly magnificent; but those organs have not grown on to him and they still give him much trouble at times."
   —— *Civilization and Its Discontents* (1930a), Chapter III.
   中译：人仿佛成了某种装着假肢的神；戴上辅助器官时确实壮观，但它们没长在身上，有时仍带来许多麻烦。
8. "The liberty of the individual is no gift of civilization."
   —— *Civilization and Its Discontents* (1930a), Chapter III.
   中译：个体的自由不是文明的礼物。
9. "The existence of this inclination to aggression, which we can detect in ourselves and justly assume to be present in others, is the factor which disturbs our relations with our neighbour and which forces civilization into such a high expenditure."
   —— *Civilization and Its Discontents* (1930a), Chapter V.
   中译：这种在我们身上可察、也可合理推及他人的攻击倾向，扰乱了邻里关系，迫使文明付出高昂代价。
10. "their neighbour is for them not only a potential helper or sexual object, but also someone who tempts them to satisfy their aggressiveness on him, to exploit his capacity for work without compensation, to use him sexually without his consent, to seize his possessions, to humiliate him, to cause him pain, to torture and to kill him. Homo homini lupus."
    —— *Civilization and Its Discontents* (1930a), Chapter V.
    中译：邻人不仅是潜在的帮手或性对象，也是诱惑人对他施加攻击、无偿榨取劳动、未经同意地性利用、夺财、羞辱、折磨并杀害的对象。人对人是狼。
11. "Civilization, therefore, obtains mastery over the individual's dangerous desire for aggression by weakening and disarming it and by setting up an agency within him to watch over it, like a garrison in a conquered city."
    —— *Civilization and Its Discontents* (1930a), Chapter VII.
    中译：文明因此削弱并解除个体的攻击欲望，又在内部设立监视机构，像驻守被征服城市的卫戍部队。
12. "the price we pay for our advance in civilization is a loss of happiness through the heightening of the sense of guilt."
    —— *Civilization and Its Discontents* (1930a), Chapter VIII.
    中译：我们为文明进步付出的代价，是罪疚感升高带来的幸福损失。

## I：核心解释

**1. 焦虑是信号，不是敌人（R1–R5）**
弗洛伊德在 1926 年修正旧论：不是「压抑把力比多变成焦虑」，而是自我感知危险 → 发出焦虑信号 → 启动防御（包括压抑）。「焦虑是对危险的反应」（R4）；关键是问：**我的自我在预期什么无助处境／丧失？**（R5）这不同于淹没性的创伤焦虑，也不是「想太多」。

| 类型 | 体验 | 本 skill 的处理 |
|---|---|---|
| 信号焦虑 | 可运作，但紧绷、担心、回避 | 识别危险／丧失 → 找可行动处 |
| 创伤性焦虑（自动） | 淹没性恐慌、解离、无法调节 | 不分析；先稳定与安全 |
| 现实恐惧 | 眼前确有危险（暴力、威胁、事故） | 安全计划、求助；不病理化 |

**2. 文明批判（R6–R12）**
弗洛伊德把文明看成一笔交易：安全、秩序、技术换来自我限制与攻击性的内转；未被消化的攻击性转为超我／罪疚，因此「文明进步」伴随幸福损失（R11–R12）。技术让人像「装假肢的神」（R7），但自由不是文明的礼物（R8），人彼此的攻击倾向也不会自动消失（R9–R10）。这些是弗洛伊德的**历史—哲学假说**，不是对当代某公司或某项制度的实证判断。

**3. 两条线可以同时成立**
- 外部：霸凌、超时、歧视、经济压力是真实条件，先承认、先安全。
- 内部：同样的条件可能唤起早期丧失／超我罪疚；这解释「为什么这么痛」，但并不把责任全推给个人。
- **禁止二选一**：「全是环境」会抹掉可行动空间；「全是我的焦虑」会病理化客观压迫。

## A1：来源应用 —— 书上的动作，改成可操作的步骤

- **先分型（R2–R5）**：问「你还能运作吗？是紧绷预警，还是已经淹没？」能运作 → 信号焦虑；淹没／解离 → 先稳定，不分析。
- **换问句（R4–R5）**：把「我怎么这么焦虑」改成「我在预期什么无力应对的处境？我在怕失去什么？」列出 2–3 个具体危险／丧失（工作、关系、安全、面子、超我的接纳）。
- **把危险分成可行动与不可控（补充）**：每项写证据、概率、可做的事；现实危险优先安全计划；不可控部分练接纳，不假装能全控。
- **文明代价的操作化（R8–R12）**：把「降低文明索取」改成一个具体行为——关闭非紧急通知时段、保存一条工作记录、拒绝一次无薪额外任务（先评估风险）、预约一次专业咨询、联系一个支持者；不讲空话「用爱缓冲」。
- **罪疚审计（R11–R12）**：问「这件事里，哪些是我造成的，哪些是结构造成的，哪些是超我在加码？」把「全是我的错」改成有边界的责任。
- **最小行动模板**：

```text
未来 24 小时（安全、可撤回）：
- 稳定身体：____（睡眠／呼吸／散步／关掉一条通知）
- 现实一步：____（记录一条事实／问清一条规则／联系 [可信任的人]）
- 一周资源：____（预约咨询／了解劳动或医疗资源／保存证据）
- 如果更绝望：暂停分析，先联系 [人] 或 12356；紧急危险拨 110/120。
```

## A2：典型触发场景

1. **「最近老心慌、睡不好，说不清怕什么」**：先问身体检查与强度；排查胸痛／心悸等；能运作 → 信号焦虑，映射「怕失去什么」；不能运作 → 先稳定。不直接说「你是焦虑症」。
2. **公司长期画大饼、无底线加班，越努力越痛苦**：先承认制度性压力与不公；做外部／内部审计；不要求用户「调整心态」就完事；给记录、边界、支持与资源。若有人身危险，先安全。
3. **面试前一夜紧张睡不着**：短期、情境性，不深析；给睡眠和应考准备；若长期泛化、影响生活再转专业评估。
4. **一焦虑就反复洗手／检查、回避出门**：转 `freud-anxiety-defense`，不把这当单纯「文明压抑」。
5. **反复闪回被骂／被打的场面**：创伤线索 → 先稳定，转创伤／重复专项，不做文明批判。
6. **「人类社会就是有问题，我是不是没救了？」**：承认批判可解释痛苦；同时指出这是弗洛伊德 1930 年代的思辨，不是判决；拉回一个可做的小步，防无望。
7. **「我总是觉得做什么都不对」**：查罪疚来源：谁的规则？哪部分是现实责任？拒绝把一切道德化；若达抑郁／危机程度，转专业评估。

## E：执行步骤

**输入→输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 急症与安全分诊 | 当前症状、现实危险、危机线索 | 急性风险判断；是否 STOP；医疗／安全优先 |
| 2 分型与双轨 | 能否运作、压力事实 | 信号焦虑／创伤／现实危险；外部与内部分轨（R1–R5） |
| 3 危险—丧失映射 | 具体触发、担心的事 | 2–3 项危险／丧失 + 证据 + 可行动部分（R4–R5） |
| 4 外部压力与罪疚审计 | 制度事实、自责叙述 | 外部事实／我的解释／责任边界三栏（R8–R12） |
| 5 最小行动 | 处境限制、可用资源 | 24 小时动作 + 一周资源 + 支持对象 |
| 6 复核与收口 | 执行结果、希望感 0–10 | 保留或缩小；停止／转介；防无望收尾 |

1. **急症与安全分诊**　输入：用户主诉、身体症状、现实危险与危机线索 → 输出：急性风险判断 + 是否 STOP。
   - 核对三项：①能否稳定呼吸、有无解离/恐慌；②有无胸痛、呼吸困难、晕厥等未排查躯体症状；③身边有无现实威胁。
   - 🛑 **STOP**：淹没性恐慌、严重解离、自伤／伤人风险 → 停止分析，先接地陪伴，危机拨 **12356**，紧急拨 **110/120**；未排查胸痛心悸先医疗评估（必要时 **120**）；明确眼前危险先安全计划与报警。
2. **焦虑分型与外部/内部双轨**　输入：当前运作状态与外部处境 → 输出：分型结论（信号焦虑/创伤/现实恐惧）+ 外部事实与内部反应双轨初稿。
   - 依据 R1–R5 分清能运作的信号焦虑与淹没状态；并列可核实的外部事实（工时、霸凌、规则）与内部反应，拒绝二选一。
   - 🔴 **CHECKPOINT**：是否至少写出一条可核实的外部事实，且既未把现实压迫病理化、也未抹除个人保护空间？否 → 重写。
3. **危险—丧失映射**　输入：最近一次焦虑触发与担心后果 → 输出：2–3 行危险表（触发 → 怕失去什么 → 证据 → 可做一步）。
   - 依据 R4–R5 映射预期中的无助处境；说不出怕什么则从最近一次心慌场景写起；触发为真实危险则停在安全与求助。
   - 🛑 **STOP**：映射中恐慌升级、解离或呼吸困难 → 立即停下，转接地稳定。
4. **外部压力与罪疚审计**　输入：恶劣处境与自责叙述 → 输出：三栏审计表（客观外部事实 / 我的解释 / 责任边界）。
   - 依据 R8–R12 与 [`references/freud-anxiety-civilization.md`](references/freud-anxiety-civilization.md) 外部压力审计表拆开「结构造成 vs 个人责任 vs 超我加码」，松动过度罪疚（R12）。
5. **最小行动落地（防无望）**　输入：审计结果与可用资源 → 输出：24 小时可撤回一步 + 一周资源一步 + 联系人。
   - 把「降低文明索取」落为具体动作（关非紧急通知、留存工作记录、预约咨询、联系支持者），严禁以「系统不会变」收尾。
   - 🔴 **CHECKPOINT**：行动是否安全、可打勾、不依赖整个系统改变？若过于冒险（立刻对质、冲动辞职）→ 改为收集信息与找支持。
6. **复核与收口**　输入：执行结果与希望感/焦虑变化 → 输出：结论 + 下一步 + 转介条件。
   - 若用户越分析越绝望或出现自伤念头 → 🛑 STOP，立刻暂停文明批判，转接地陪伴与 **12356**；两周无改善或功能下降 → 转专业评估；对照 [`references/freud-anxiety-civilization.md`](references/freud-anxiety-civilization.md) 复盘表收口。

> **输出纪律**：先给 2–3 句结论速览（复述焦虑/系统压力事实 + 双轨分型结论），再给「依据/条件对照（危险—丧失表与外部/内部三栏审计）→ 原书依据（R 编号）→ 边界 → 可打勾行动（24 小时安全小步与防无望收口）」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 未排急症或恐慌淹没中继续分析 | 胸痛/心悸未查或处于淹没恐慌/解离仍推进焦虑与文明分析 | 🛑 STOP，先呼吸接地与陪伴；胸痛气短先医疗评估/拨 **120**，危机拨 **12356** |
| 把现实压迫说成个人神经症 | 职场霸凌、超时压榨下却让用户「降低超我/调整心态」 | 先承认客观外部事实与不公，做三栏责任审计（R8–R12），给边界、证据与外部资源 |
| 用文明批判制造无望感 | 借 R6/R10/R12 得出「系统不会变、我完了」的绝望收尾 | 🛑 立刻暂停文明批判，拉回今天可做的 1 个保护小步与支持者，绝望加重拨 **12356** |
| 混淆仪式强迫或创伤闪回主线 | 反复洗手检查或被骂被打闪回被硬归为「文明压抑」 | 反复仪式转 `freud-anxiety-defense`，创伤闪回转 `freud-death-drive-repetition` / `freud-trauma-hysteria` |
| 把短期紧张病理化或否定信仰 | 面试前夜紧张却深挖童年，或借文本把个人宗教信仰骂成「麻醉」 | 短期紧张只做正常化与常规准备；信仰只作文本讨论，不裁判个人信仰 |
| 两周无改善却继续靠批判硬撑 | 持续泛化、功能明显下降仍不升级专业支持 | 缩减目标并转介医疗/心理专业评估，明确本 skill 不作临床诊断 |

**如果 X 失败 → Y**：
- 如果 **缺少怕什么的具体线索或无行动资源** → 从最近一次心慌场景记录起；缺乏行动资源时只保留稳定与可及求助渠道（12356、工会/法律援助/医疗），不逼行动。
- 如果 **越界请求**（要焦虑症诊断、开药、替做辞职/劳动维权决定）→ 明确 1926/1930 为历史理论不作诊断，诊断交专业人员，劳动法律决策交专业机构与用户本人。
- 如果 **偏题或只剩系统批判** → 反复仪式转 `freud-anxiety-defense`，创伤闪回转创伤/重复专项；只剩系统批判则立刻拉回 1 个 24 小时可打勾保护小步。
- 如果 **引文未命中或涉及历史思辨局限** → 仅引本篇 R1–R12 及 [`references/freud-anxiety-civilization.md`](references/freud-anxiety-civilization.md) 已核条目，明示 1930 文明批判为历史哲学假说。
- 如果 **触发安全红线**（急性躯体症状、淹没恐慌、现实暴力威胁、绝望自伤）→ 🛑 STOP，停止分析，拨 **12356**、紧急 **110/120** 与现实安全处置。

**边界规则**
- 1926 与 1930 是历史理论，不是现代诊断或社会学定律。
- 区分现实焦虑、信号焦虑、创伤性焦虑；现实焦虑是健康反应，不病理化。
- 文明批判不是「反对一切规则」；它指出代价，不否定文明的全部好处。
- 不把宗教、文化或家庭信仰当个人病理；只作文本层面的讨论。
- 不代做劳动、法律或医疗决定；给求助方向与最小行动。

**自查清单**
- [ ] 先排了医疗、现实危险、危机／解离，没直接分析焦虑
- [ ] 能运作 / 淹没的状态已区分
- [ ] 至少承认一条可核实的外部压力，没有说「都是你想太多」
- [ ] 没有把文明批判写成无望结论，给了可打勾的小行动
- [ ] 已说明 1926/1930 历史理论边界和不作诊断
- [ ] 明确两周无改善／更绝望时的转介条件

## 📖 练习手册

1. **信号 vs 淹没**：记录一次焦虑：当时还能运作吗？强度 0–10？何时该先接地而不是分析？
2. **换问句**：把「我怎么这么焦虑」改写成「我在预期什么无助／丧失？我怕失去什么？」写 3 行。
3. **危险证据表**：选一个担心，列「我担心的事｜支持证据｜反对证据｜今天能做的一步」。
4. **外部／内部审计**：把一件痛苦分三栏：客观事实／我的解释／责任边界；至少找一条可核实事实。
5. **文明代价落地**：把一个抽象要求（少内耗／做自己）改成一个具体可撤回的动作和一个时间。
6. **防无望收口**：写下「如果系统短期内不变，我今天仍能保护自己的 1–2 个小动作」。

## 🚫 反例黑名单（不要做的事）

1. **淹没性恐慌时继续分析**：防御已崩溃，先接地与安全；分析会加码。
2. **对现实压迫说「你这是神经症／焦虑症」**：霸凌下的恐惧是正常反应；不病理化。
3. **用文明批判制造无望感**：不得以「系统不可能改变，你完了」收尾；必须落到一个具体小步。
4. **把「幸福不可能」当躺平借口**：弗洛伊德说的是幸福不在造物计划中，不是「什么都别做」；工作、爱、艺术、休息仍可缓冲。
5. **只让用户「降低超我」而不看环境**：外部压迫没消失；要同时给安全、边界、支持与资源。
6. **把短期紧张深度病理化或把宗教简单骂成「麻醉」**：面试紧张常规应对；不对个人信仰作裁判。
7. **用呼吸练习替代急症处理**：胸痛、晕厥、呼吸困难先医疗。

## 灰色地带

1. **客观压迫与内部罪疚并存**：先外部安全，再谈内化超我；不做二选一。
2. **「文明批判」会不会变成逃避责任**：承认外部不等于免除全部选择；反过来，个人行动也不该拿来掩盖制度问题。
3. **现实危险可靠 vs 焦虑过度放大**：两者可同时存在；先看证据与安全，再谈比例。
4. **降低文明索取 ≠ 辞职／躺平**：可能是设边界、减少非紧急响应、申请病假、求助或保存证据；按处境评估风险。
5. **短期压力 vs 临床困扰**：时间短、功能好 → 常规支持；持续、泛化、功能下降 → 转专业评估；本 skill 不诊断。
6. **宗教与信仰、爱与支持**：不拿历史文本否定个人信仰；不说空话「用爱缓冲」，落到具体联系人与可接受支持。

**配套参考**：[`references/freud-anxiety-civilization.md`](references/freud-anxiety-civilization.md)（含 R 引文源图、危险—丧失表、外部／内部审计和行动复盘）。
