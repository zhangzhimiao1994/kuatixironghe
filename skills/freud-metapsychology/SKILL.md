---
name: freud-metapsychology
description: 用弗洛伊德 1915 年的压抑与潜意识理论做文本解读。当用户说「我越压越反弹」「压下去却没消失」「莫名很累」「有个东西堵着说不出来」时使用。先排除创伤、强迫、精神病性与危机，再用「物表象→词表象」和压抑成本做小实验；属历史理论，不作诊断，不逼供式挖潜意识。
input_schema:
  required: [described_symptom]
  optional: [body_sensation, trigger_moment, unable_to_name, fatigue_level]
output_schema:
  primary: {repression_signal: string, mechanism: string, naming_action: string}
  secondary: [checkpoint_1_flags, checkpoint_2_flags, follow_up_questions]
---

# 元心理学：压抑、潜意识与词表象

**来源**：`sources/freud-complete-works.txt`（Ivan Smith 编 *Freud – Complete Works*）｜**配套速查**：[`references/freud-metapsychology.md`](references/freud-metapsychology.md)（R 索引、压抑成本表、身体—词—动作表）
**理论边界**：压抑、潜意识系统、物表象／词表象是弗洛伊德 1915 年的**历史理论模型**，不是现代神经科学或精神科诊断标准。本 skill 不用「潜意识」宣布你不知道的真相，也不评估精神分裂症或其他精神病性障碍；有精神病性症状、药物问题或身体急症时交给医疗与专业评估。

**回答纪律**
1. **先复述具体处境**：用户到底压着什么、什么时候反弹、身体哪里不舒服；不套「你在压抑童年」。
2. **假设而非宣布**：不说「你潜意识其实想……」；说「按这个读法，可能是……你可以否认」。
3. **尊重「不知道」**：「我不知道」既可能是未准备好，也可能是保护；不逼问、不把空白填成创伤。
4. **一轮完成**：给观察、一个词／身体桥梁和一个可选小实验；不靠追问才动。只有危机、强烈解离或危险环境才 STOP。
5. **现实安全优先**：若用户身处暴力、霸凌或不安全环境，压下愤怒可能是功能性保护；先做安全与资源，不拆防御。

## 触发条件

**应该触发**
- 「我越想把某件事压下去，它越反弹」「压下去了但根本没消失」。
- 「没什么大事却莫名很累」「脑子空、说不出哪里不对」。
- 有无法命名的憋闷／冲动／情绪爆发，且用户想理解「我为什么这样」。
- 用户说「我想不通」「说不出口」「我不知道自己为什么会这样」，愿意探索。
- 用户点名问弗洛伊德的「压抑」「潜意识」「物表象／词表象」。

**不应触发**
- 现实决策（两个 offer 怎么选）或用户已清楚原因、只是在执行时纠结 → 决策工具／结构模型。
- 「说不出来」伴明确身体症状（头痛、麻痹、胃痛等）且未医学解释 → [`freud-trauma-hysteria`](../freud-trauma-hysteria/SKILL.md)（先排查医疗，再谈转换模型）。
- 控制不住的反复检查／洗手／仪式，伴焦虑回避 → [`freud-anxiety-defense`](../freud-anxiety-defense/SKILL.md)。
- 反复自我破坏、创伤噩梦、强迫重复 → [`freud-death-drive-repetition`](../freud-death-drive-repetition/SKILL.md)。
- 精神病性症状、严重解离、自伤／伤人风险、无法保证安全 → STOP，转专业紧急处置。
- 只问「潜意识是不是能控制人」等纯理论 → [`freud-development-overview`](../freud-development-overview/SKILL.md)。

## R：原文锚点

1. "the essence of repression lies simply in turning something away, and keeping it at a distance, from the conscious."
   —— *Repression* (1915d).
   中译：压抑的要义只是把某物转开，并让它与意识保持距离。
2. "there is a primal repression, a first phase of repression, which consists in the psychical (ideational) representative of the instinct being denied entrance into the conscious."
   —— *Repression* (1915d).
   中译：存在一种原始压抑：本能的心理（观念）代表被拒绝进入意识。
3. "It proliferates in the dark, as it were, and takes on extreme forms of expression, which when they are translated and presented to the neurotic are not only bound to seem alien to him, but frighten him by giving him the picture of an extraordinary and dangerous strength of instinct."
   —— *Repression* (1915d).
   中译：它仿佛在黑暗中增殖，采取极端的表达形式；翻译出来呈现给人时，既显得陌生，又以其可怕的本能力量吓人。
4. "repression demands a persistent expenditure of force, and if this were to cease the success of the repression would be jeopardized, so that a fresh act of repression would be necessary."
   —— *Repression* (1915d).
   中译：压抑需要持续耗费力量；一旦停止，压抑的成功就会动摇，必须再来一次新的压抑。
5. "the motive and purpose of repression has nothing else than the avoidance of unpleasure."
   —— *Repression* (1915d).
   中译：压抑的动机和目的，只是避开不快。
6. "We know, too, that to suppress the development of affect is the true aim of repression and that its work is incomplete if this aim is not achieved."
   —— *The Unconscious* (1915e), Section III "Unconscious Emotions".
   中译：压抑的真正目标是阻止情感的发展；没做到这一点，压抑的工作就不算完成。
7. "there are no unconscious affects as there are unconscious ideas."
   —— *The Unconscious* (1915e), Section III.
   中译：不存在像无意识观念那样的无意识情感。
8. "The system Ucs. contains the thing-cathexes of the objects, the first and true object-cathexes; the system Pcs. comes about by this thing-presentation being hypercathected through being linked with the word-presentations corresponding to it."
   —— *The Unconscious* (1915e), Section VII "Assessment of the Unconscious".
   中译：无意识系统包含对象的物投注；前意识系统则由此物表象与相应词表象联结、获得过度投注而形成。
9. "The unconscious is the true psychical reality; in its innermost nature it is as much unknown to us as the reality of the external world, and it is as incompletely presented by the data of consciousness as is the external world by the communications of our sense organs."
   —— *The Interpretation of Dreams* (1900a), Chapter VII "The Psychology of the Dream-Processes".
   中译：无意识是真正的心理现实；其最内在本质像外部世界一样不为我们所知，意识材料对它的呈现也像感官对外部世界的呈现一样不完整。
10. "exemption from mutual contradiction, primary process (mobility of cathexes), timelessness, and replacement of external by psychical reality - these are the characteristics which we may expect to find in processes belonging to the system Ucs."
    —— *The Unconscious* (1915e), Section V "The Special Characteristics of the System Ucs.".
    中译：不受矛盾约束、初级过程（投注可变）、无时间性、以心理现实取代外部现实——这些是无意识系统过程的特征。

## I：核心解释

**压抑不是删除（R1–R4）**：弗洛伊德把压抑描述为「把某物转开、与意识保持距离」；被压抑物并没有消失，而可能以变形、症状或强烈冲动回来。维持压抑要持续耗力（R4），所以长期压抑可能伴随耗竭感——这里是理论解释，不是疲劳的医学诊断。

**压抑的目标是情感（R5–R7）**：人想避开的是不快；弗洛伊德认为真正的压抑要阻止「情感」的发展。观念可以被推开、替换或伪装，情感也可能被压住、转化成别的表现。按他的术语，情感不像观念那样作为完整「无意识物」存放（R7）；这是 1915 年模型内的区分，不是现代情绪科学结论。

**地形学与物／词表象（R8–R10）**：弗洛伊德设想 Ucs.（无意识）—Pcs.（前意识）—Cs.（意识）的系统；无意识材料靠近知觉痕迹和「物表象」，前意识则把物表象与「词表象」联结。临床启发是：**把说不出的东西慢慢接上词**。但这不是「说出词就治愈」，更不是精神分裂症的诊断公式；本 skill 不评估精神病性障碍。

**三个必须保留的限定**
1. **压抑有功能**：在暴力、羞辱或不安全环境中，压下反应可能是生存策略；先看环境安全，不预设「拆掉压抑一定更好」。
2. **「不知道」是边界，不是把柄**：不能用「你在阻抗」逼问，也不能把空白解释成被压抑的创伤。
3. **历史理论，不是诊断**：身体症状先走医疗；精神病性症状、严重解离、自伤风险走专业危机处理。

## A1：来源应用 —— 书上动作，改成可做的问句

- **先测「维持压抑的成本」（R4、R5）**：问「保持不哭／不发火／不说真话，要花多少力气？0–10 分。」不是「你压了什么」，而是「它持续消耗你多少」。
- **分开观念与情感（R6–R7）**：用户说得出事情却说不清感受时，问「念头是什么？身体里那股感觉叫什么？如果只能选：紧、沉、热、麻、空、酸，哪一个？」再给情绪候选（怒、怕、羞、伤心），由用户挑。
- **物表象→词表象桥（R8）**：先用感官语言描述（哪里紧、什么温度、像什么动作），再问「如果这个感觉能说一句话，它想说什么？」不评价对错。
- **避开不快而不是审问动机（R5）**：问「这个感觉最想避开的是什么？」若用户说不清，停在「不知道」。
- **小实验而非宣泄令（补充）**：给「5 分钟私密书写」「只对自己说的一句命名」这类安全出口；不要求去质问伤害者，不在危险环境安排公开表达。
- **路线判断**：若主线是身体症状 → trauma-hysteria；仪式行为 → anxiety-defense；重复破坏 → death-drive-repetition；有现实危险 → 安全计划优先。

## A2：典型触发场景

1. **「越压越反弹，还越来越累」**：先分诊（无自伤／无精神病性症状／无急性身体问题）；做成本 0–10；再问反弹前触发、当时被压住的是怒、怕还是伤心；给一个私密命名／书写小实验。
2. **「没什么大事却莫名累，胸口堵着说不出来」**：不立刻断言「你在压抑创伤」；先记录身体词与近期负荷，列 2–3 个候选（压住的情绪／睡眠不足／身体问题）；持续或加重时转医疗评估。
3. **「我想不通，这事说不出口」**：尊重时间表；可以只做一句「我现在还不能说，但我知道它让我___」；不逼问内容。
4. **一提到某人就爆炸，事后说不清**：把「爆炸前 10 分钟」写下来；区分观念（发生了什么）与情感（被羞辱／害怕）；若涉及暴力或霸凌，先安全与证据，不先拆防御。
5. **「我是不是把童年创伤压住了？」**：说明 1915 理论不是记忆检测器；不引导「找回记忆」；有创伤困扰转专业 trauma 专项与治疗。
6. **反复洗手／检查才安心**：不归为「压抑」，转 `freud-anxiety-defense`。
7. **纯决策纠结**：不用潜意识解释；转结构模型或决策表。

## E：执行步骤

**输入→输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 适用与安全 | 症状描述、身体／精神病性／危机线索 | 适用／转介；风险标记；是否 STOP |
| 2 压抑循环与成本 | 触发、反弹、被压住的内容 | 一行循环描述；耗力 0–10；想避开的不快（R1–R5） |
| 3 身体→词桥梁 | 身体感觉、可用的词 | 1–3 个感觉词 + 情绪候选 + 一句可撤回的话（R6–R8） |
| 4 机制判断与分流 | 反弹形式、回避、身体或仪式线索 | 压抑工作假设或转专项（转换／焦虑防御／重复） |
| 5 安全出口小实验 | 用户愿意的方式与边界 | 5 分钟私密书写／一句自我命名／暂不表达 |
| 6 复核与收口 | 实验后 0–10 与一周反馈 | 继续、停止或转介；结论 + 一步动作 |

1. **适用与安全筛查**　输入：用户描述与身体／精神病性／危机线索 → 输出：适用/转介 + 风险标记 + 是否 STOP。
   - 复述「你压着什么／什么时候反弹／代价多大」，核查自伤、解离、幻觉妄想、急性身体症状。
   - 🛑 **STOP**：自伤／伤人、严重解离、幻觉妄想或无法保证安全 → 停止本流程，紧急拨 **120/110**，心理援助拨 **12356**，联系可信任的人。未排查躯体症状转医疗与 `freud-trauma-hysteria`，反复仪式转 `freud-anxiety-defense`，反复自毁转 `freud-death-drive-repetition`。
2. **压抑循环与维持成本**　输入：最近一次反弹的具体场景 → 输出：四格循环（压住内容/触发/反弹形式/避开的不快）+ 耗力 0–10 分。
   - 依据 R1–R5 与 [`references/freud-metapsychology.md`](references/freud-metapsychology.md) 压抑成本表记录；说不出压着什么就只追踪「何时最累、何时反弹」，并列至少两个非压抑解释（睡眠、身体、环境负荷）。
   - 🔴 **CHECKPOINT**：四格内容是否完全取自用户描述，零自行推断的「童年创伤」？否 → 删除推断。
3. **身体→词表象桥梁**　输入：身体感觉或模糊情绪 → 输出：1–3 个感官词 + 1 个情绪候选 + 一句可撤回命名。
   - 依据 R6–R8（物表象联结词表象），先选感官词（紧/沉/热/麻/空）再给情绪候选（怒/怕/羞/伤心），完全说不出则停在身体词，不逼问。
   - 🛑 **STOP**：练习中不适 ≥8/10 或出现解离/恐慌 → 立刻停止，转 5-4-3-2-1 接地与呼吸稳定。
4. **机制判断与分流**　输入：循环、身体词与行为线索 → 输出：一句工作假设 + 明确去向。
   - 区分一般压抑与躯体转换（转 `freud-trauma-hysteria`）、反复仪式（转 `freud-anxiety-defense`）、强迫重复（转 `freud-death-drive-repetition`）；若用户身处暴力/霸凌中，压抑属保护功能，先安全与证据，不拆防御。
5. **安全出口小实验**　输入：用户愿意的安全边界 → 输出：1 个私密可打勾动作（5 分钟私密书写 / 一句自我命名 / 仅记录触发成本）。
   - 🔴 **CHECKPOINT**：出口是否确保不让用户暴露于报复或羞辱？若有风险 → 改为私密记录或先做安全资源。
6. **复核与收口**　输入：实验后耗力/不适 0–10 与一周反馈 → 输出：结论（保留假设/未明）+ 下一步 + 转介条件。
   - 两周无改善且影响生活 → 转专业评估；对照 [`references/freud-metapsychology.md`](references/freud-metapsychology.md) 复核清单收口。

> **输出纪律**：先给 2–3 句结论速览（复述压抑反弹场景与耗力成本 + 本轮定位），再给「依据/条件对照（压抑循环、身体→词桥与非压抑备选）→ 原书依据（R 编号）→ 边界 → 可打勾行动（私密安全出口与停止条件）」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把「不知道」当阻抗逼问 | 用户说不出压着什么，回答硬追问童年或暗示「你潜意识其实想」 | 依据 R9–R10 承认无意识呈现本就不完整，停在身体词与耗力记录，绝不脑补创伤 |
| 在不安全环境中硬拆压抑 | 用户身处家暴/霸凌/控制环境，却要求其公开表达或对质伤害者 | 确认压抑在危险中具保护功能，先做安全计划、留存证据与外部支持，不拆防御 |
| 命名后焦虑飙升或解离仍深挖 | 身体→词练习中不适 ≥8/10 或出现恐慌仍继续追问 | 🛑 STOP，立即停止命名，转 5-4-3-2-1 接地稳定；危机拨 **12356** / **110/120** |
| 未排查躯体病因或精神病性症状 | 胸口堵/长期疲惫未查医学，或出现幻觉妄想仍套用 R8 词表象理论 | 身体症状先医疗评估并转 `freud-trauma-hysteria`；精神病性症状立即 STOP 转精神科 |
| 混淆仪式防御或强迫重复主线 | 反复洗手检查或创伤噩梦被硬归为一般压抑（误用 R1–R4） | 仪式回避转 `freud-anxiety-defense`，反复破坏/创伤梦转 `freud-death-drive-repetition` |
| 分析后耗力反而升高却继续加码 | 探索让用户更疲惫混乱仍追加理论解释 | 立刻停止深挖、缩回单条观察记录；两周无改善且影响生活则转专业评估 |

**如果 X 失败 → Y**：
- 如果 **缺少压抑内容线索（「说不出来/不知道」）** → 停在身体感官词与耗力记录，并列睡眠/身体/负荷等非压抑解释，绝不脑补。
- 如果 **越界请求**（要临床诊断、精神分裂评估、记忆挖掘、测谎）→ 明确 1915 元心理学不作诊断与测谎，交精神科/心理科专业评估。
- 如果 **偏题或属于相邻专项** → 躯体症状转 `freud-trauma-hysteria`，反复仪式转 `freud-anxiety-defense`，强迫重复转 `freud-death-drive-repetition`。
- 如果 **引文未命中或理论时代局限** → 仅引本篇 R1–R10 及 [`references/freud-metapsychology.md`](references/freud-metapsychology.md) 已核条目，明示物表象/词表象为历史模型。
- 如果 **触发安全红线**（自伤/伤人/解离/幻觉妄想/暴力环境）→ 🛑 STOP，立即停止分析，拨 **12356**、紧急 **110/120** 与接地稳定。

**边界规则**
- 只作 1915 元心理学文本的启发式阅读，**不作诊断、不判断人格、不评估精神病性障碍**。
- 不把「无意识」当测谎仪，不宣布「你潜意识想要」。
- 正常社会化也需要适度压抑；问题在「过度 + 无出口 + 代价高」，而不是所有压抑都坏。
- 物表象／词表象是历史模型，不直接等同现代语言或记忆科学；不据此做创伤记忆「挖掘」。
- 先问环境安全，再问是否拆防御。

**自查清单**
- [ ] 开头复述了具体反弹场景与代价，没有自造童年
- [ ] 先做了危机／身体／精神病性症状筛查与分流
- [ ] 没有用「你在阻抗」逼问；保留了「不知道」
- [ ] 给的是私密、可停、可撤回的小实验
- [ ] 明确区分历史理论与现代诊断
- [ ] 写清 STOP 与转介条件

## 📖 练习手册

1. **耗力记账**：每天选一件「忍住」的事（不哭／不发火／不说真话），记录当时耗力 0–10，一周回看。
2. **身体词先行**：说不出感受时，只写 3 个身体词（紧、沉、热……），不急着解释。
3. **一句命名**：把模糊不适命名为「我现在 6 分紧，可能是在怕___」；允许写「还不知道」。
4. **5 分钟私密书写**：连续 7 天，每天 5 分钟，不修改、不给人看；写完只记「耗力升／降」。
5. **「莫名」标记**：每次说「我也不知道为什么就……」，只记时间、地点、前一分钟发生什么；周末看有无关。
6. **安全出口清单**：写下 2 个不会暴露自己的出口（散步、写字、听音乐）和 1 个可信任的人。

## 🚫 反例黑名单（不要做的事）

1. **「你潜意识里其实想……」**：这是把猜测伪装成洞见；永远让用户自己命名、可否决。
2. **把「说不出来」当阻抗逼问**：不追问童年、不推动「想起创伤」。
3. **把压抑说成全是坏的**：在危险或高压环境中，它可能是保护；先看安全。
4. **把「抑郁／焦虑／精神分裂」当口头诊断**：本 skill 不评估这些；有精神病性症状转专业。
5. **用 1915 年词表象理论解释所有说不出**：可能是没找到词、疲劳、语言差异、身体问题；不强行贴标签。
6. **让用户去和伤害者对质**：可能带来报复或更大危险；安全优先，书写与自我命名即可。
7. **用「身心症」否定疼痛**：身体症状先医疗；不告诉用户「都是想出来的」。

## 灰色地带

1. **健康压抑 vs 过度压抑**：没有固定阈值；看是否还有安全出口、耗力是否接近上限、功能是否受损，由用户自评结合现实。
2. **「不知道」的多义**：未准备好、保护、疲劳、缺乏词汇都可能在；不预设它一定是创伤。
3. **身体优先还是情感优先**：「说不出来」＋明确身体症状，优先医疗与 trauma-hysteria；两者可并存，但主路先走一条。
4. **环境不安全时的压抑**：高压职场、控制型家庭或暴力关系中，表达可能危险；先安全与资源，不把「不拆压抑」说成失败。
5. **命名后暂时更慌**：可能是一次波动，也可能是动到了未准备好的材料；看是否伴解离、持续恶化或功能下降，再决定继续或停。
6. **词的边界**：有时找不到完整词本身就是答案；不把「说不出来」当必须攻克的缺陷。

**配套参考**：[`references/freud-metapsychology.md`](references/freud-metapsychology.md)（含 R 引文源图、压抑成本表、身体—词—动作表和复核清单）。
