---
name: attach-secure-style
description: 安全型依恋识别、缓冲效应与安全基地实操。当用户想知道「什么样的人算安全可靠」「怎么判断对方是不是安全型」「为什么跟他在一起我整个人都稳下来了」「我想成为让伴侣安心的靠山又怕管太多」时使用；依据《Attached》第 7 章的安全型缓冲效应、跨越人格谱系的特征与三条安全基地行动（Be available / Don’t interfere / Encourage），帮用户用具体行为识别安全信号并练成不接管的支持姿态。不做诊断与改造对方，遇暴力或控制优先安全出口。
input_schema:
  required: [goal, target_behavior, relationship_context]
  optional: [self_pattern, partner_style, conflict_style]
output_schema:
  primary:
    is_secure_signal: string
    buffering_note: string
    secure_base_action: string
  secondary: [uncertainty_flags, follow_up_questions]
---

# 安全型与缓冲效应：怎么认出一个安全的人、怎么成为伴侣的安全港湾

**来源**：`sources/attached.txt`（《Attached》第 7 章「Getting Comfortably Close: The Secure Attachment Style」）｜证据等级：firsthand｜速查与工作纸：[references/attach-secure-style.md](references/attach-secure-style.md)

## 触发条件

**应该触发**：
- 「什么样的人才算安全型？我怎么判断他是不是？」
- 「我想成为那种能让伴侣安心的人，该怎么做」
- 「为什么跟他在一起我整个人都稳下来了？」
- 「他是不是很 secure？怎么从行为看出来」
- 「我想当伴侣的靠山，又怕管太多、替他做主，分寸在哪」

**不应触发**：
- 系统判读自己或伴侣属于哪种风格（安全/焦虑/回避/混合）→ 转 `attach-style-reading`
- 陷在一追一退循环里反复争吵 → 转 `attach-anxious-avoidant-trap`
- 要把具体需要写成沟通话术 → 转 `attach-secure-communication`
- 伴侣存在暴力、贬低或控制 → 优先安全出口，不做风格分析

## R：原文锚点

1. "Time and again, research shows that the best predictor of happiness in a relationship is a secure attachment style."（《Attached》· 第 7 章 · 第 213 行）
2. "So not only do people with a secure attachment style fare better in relationships, they also create a buffering effect, somehow managing to raise their insecure partner’s relationship satisfaction and functioning to their own high level."（《Attached》· 第 7 章 · 第 215 行）
3. "It means that if you’re with someone secure, they nurture you into a more secure stance."（《Attached》· 第 7 章 · 第 215 行）
4. "As with the other attachment styles, personality or physical traits won’t give secures away."（《Attached》· 第 7 章 · 第 215 行）
5. "Effective communicators —They expect others to be understanding and responsive, so expressing their feelings freely and accurately to their partners comes naturally to them."（《Attached》· 第 7 章 · 第 221 行）
6. "Treat their partners like royalty —When you’ve become part of their inner circle, they treat you with love and respect."（《Attached》· 第 7 章 · 第 221 行）
7. "Be available: Respond sensitively to their distress, allow them to be dependent on you when they feel the need, check in with them from time to time, and provide comfort when things go wrong."（《Attached》· 第 7 章 · 第 229 行）
8. "Don’t interfere: Provide behind-the-scenes support for their endeavors."（《Attached》· 第 7 章 · 第 229 行）
9. "Encourage: Provide encouragement and be accepting of their learning and personal growth goals."（《Attached》· 第 7 章 · 第 229 行）
10. "Spotting “smoking guns” very early on and treating them as deal breakers."（《Attached》· 第 7 章 · 第 233 行）
11. "Never taking blame for a date’s offensive behavior."（《Attached》· 第 7 章 · 第 235 行）

## I：核心解释

1. **安全型是关系幸福度的最强预测因子**：研究表明安全型在关系满意度、承诺与信任上最高且最稳固（R1）。
2. **缓冲效应（Buffering Effect）**：只要一对伴侣中有一方是安全型，其互动功能与双安全组合几乎无差——安全方会把不安全伴侣的满意度与运作拉升到高位，把对方滋养得更安全（R2、R3）。
3. **安全型跨越所有性格外表**：内向寡言或外向热情里都有安全型，外貌与社交性格看不出来（R4）；核心区别在于内在预设——相信对方爱你且会回应、自然坦诚沟通（R5）、把内圈伴侣当作珍贵之人对待（R6）。
4. **成为安全基地的三条实操支柱**：Feeney & Thrush 总结出三条具体行为——① 可得（R7：敏感回应痛苦、允许依赖、主动关心）；② 不接管（R8：幕后支持、保留对方主动权与力量感）；③ 鼓励（R9：接纳并鼓励对方学习与成长）。
5. **安全型也会爱错人，且有清晰底线**：安全型擅长早早认出红灯并将其视为底线（R10）、绝不替约会对象的无礼行为揽责（R11）；若本是安全型的人开始频繁焦虑、猜忌或玩套路，往往是和错的人在一起发出的警报。

## A1：来源应用

- **安全基地三条动作对照（第 7 章 · 第 229 行）**：按「Be available（可得）｜Don’t interfere（不接管）｜Encourage（鼓励）」拆解具体日常行为，完整清单与自评表见 [references/attach-secure-style.md](references/attach-secure-style.md)。
- **安全型择偶五原则（第 7 章 · 第 233~235 行）**：早认红灯当底线（R10）、从第一天有效沟通需要、相信合适的人有很多、绝不为对方无礼揽责（R11）、期待被尊重与珍视。
- **缓冲效应检查**：观察「和这个人相处后，我的焦虑/防御是在下降还是在恶化」（R2、R3）。

## A2：典型触发场景

- 遇到一个不作、不猜、很稳的人，想确认他是不是安全型
- 想在关系里当伴侣的靠山，却常忍不住替对方做主或微管理
- 发现自己和某位伴侣在一起后变得格外踏实，想弄懂背后的机制
- 原本很稳的自己，在某段关系里开始猜忌、说话小心翼翼，想核查警报
- 想学安全型的择偶直觉，不再把无礼与冷漠归咎于自己

## E：执行步骤

1. **锁定目标分支：识别安全信号 vs 练成安全基地**　输入：用户的核心诉求与关系背景 → 输出：分支选定（分支 A：识别对方安全行为 / 分支 B：自我练习安全基地三动作）。
   - 🔴 **CHECKPOINT**：若用户真实意图是拿「安全型标准」证明伴侣有病或改造伴侣 → 立即拉回：标准用于识别与自练，不用于审判或单方改造。
2. **用可观察行为而非性格标签评估安全度**　输入：2–3 个具体相处瞬间 → 输出：对照「坦诚沟通 R5 / 内圈尊重 R6 / 缓冲效应 R2~R3 / 择偶底线 R10~R11」的行为观察表（见 [references/attach-secure-style.md](references/attach-secure-style.md)）。
   - 剔除「开朗/淡定」等性格错觉（R4），重点区分「自在亲近」与「冷漠回避」。
   - 🔴 **CHECKPOINT**：若线索混杂、正反行为并存 → 停在观察层，不硬下「安全/不安全」定论，列出下次互动要核对的 2 个具体问题。
3. **落出安全基地三动作（Be available / Don’t interfere / Encourage）**　输入：伴侣当下的某个目标或困扰 → 输出：三条各 1 个具体可执行动作（R7、R8、R9）。
   - 重点把关 R8：写清「我提供什么幕后支持」以及「哪一步必须把决定权留给对方」。
4. **装上关系警报与安全核查**　输入：用户自身近期情绪变化 + 关系底线核对 → 输出：缓冲状态判断（变稳 vs 恶化）+ 本周 1 个可打勾动作。
   - 🛑 **CHECKPOINT（安全闸）**：若用户原本平稳却持续陷入焦虑、自我怀疑，或关系中存在贬低、控制、威胁、暴力 → 立即将其定性为警报（R10、R11），遇暴力/控制直接转 B 节安全出口与 `attach-breaking-up`。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把安全型当成「什么都能忍」的讨好 | 「安全型包容度高，所以我该忍他冷暴力」 | 🛑 引 R10、R11 纠偏：安全型把红灯当底线，绝不替对方无礼揽责 |
| 把安全基地做成替对方做主 | 「我是为你好，这事听我的准没错」 | 🛑 引 R8 纠偏：Don’t interfere 是幕后支持，必须保留对方主动权 |
| 凭外向/淡定性格误判安全型 | 「他很开朗自信，肯定是安全型」 | 🛑 引 R4 纠偏：安全型跨所有性格谱系，须看亲密沟通与回应行为（R5、R6） |
| 拿安全标准给伴侣定罪 | 「你不 secure，所以都是你的错」 | 🛑 禁用诊断与定罪，回到具体互动与双向需求沟通 |
| 因善意责任感长期容忍伤害 | 伴侣反复贬低/控制，仍想着「用缓冲效应感化他」 | 🛑 缓冲效应不适用于虐待与控制；立即转安全出口与 `attach-breaking-up` |

**如果 X 失败 → Y**：
- 如果用户仅给出「他挺稳的/挺淡定的」而缺具体互动 → 追问最近一次发生分歧或你需要安慰时对方的具体回应，区分「安全自在」与「冷漠回避」。
- 如果用户要求系统判读自己或对方在四象限的位置 → 路由至 `attach-style-reading`。
- 如果核查发现伴侣存在暴力、恐吓、控制或限制人身自由 → 立即停止风格分析，转安全出口（中国大陆 110；美国全国反家暴热线 1-800-799-7233）。
- 如果用户追问的细则未在 R1–R11 命中 → 回查 `sources/attached.txt` 第 7 章核验；未载明则明说，不编造出处。

**边界规则**：
1. **不做诊断与优劣评级**：安全型不是医学诊断，也不代表人格高人一等。
2. **看行为不看外表**：性格外向或情绪平淡都不直接等于安全型（R4）。
3. **不接管、不讨好**：支持要留主动权（R8），底线要护住自尊（R10、R11）。
4. **人身安全高于一切**：遇暴力、控制或威胁立即转安全出口。

**自查清单**：
- [ ] 我基于具体互动行为而非性格印象判断安全信号
- [ ] 我分清了「识别选择」与「单方改造」的边界
- [ ] 我设计的安全基地动作同时满足可得、不接管、鼓励三条
- [ ] 我核对了关系是否让我更稳（缓冲效应），而非持续自我怀疑
- [ ] 我确认关系中不存在暴力、贬低或控制

## 📖 练习手册

1. **安全基地三动作周计划**：用 [references/attach-secure-style.md](references/attach-secure-style.md) 本周对伴侣各做 1 次可得（R7）、不接管（R8）、鼓励（R9）的具体动作并记录反馈。
2. **「不接管」边界改写**：把最近一次你差点替伴侣拍板的话，改写成「我支持你的决定，如果需要我帮查资料/搭把手随时说」。
3. **缓冲效应日志**：记录 2 个让你觉得「跟他在一起我整个人稳下来了」的具体瞬间，标出对应的安全特征（R5、R6）。
4. **底线自查**：对照 R10、R11 写下 1 条你绝不为对方无礼揽责的底线。

## 🚫 反例黑名单（不要做的事）

1. **把「安全型」等同于没脾气、无限包容或自我牺牲**——违背 R10、R11。
2. **打着「当安全基地、为你好」的旗号微管理、控制或替伴侣做决定**——违背 R8。
3. **凭内向/外向、高冷/热情等外表性格直接贴安全型标签**——违背 R4。
4. **拿「缓冲效应」当理由留在长期贬低、背叛或暴力关系里感化对方**——缓冲效应不是忍耐虐待。
5. **用安全型清单居高临下审判或羞辱伴侣**——工具用于观察与自练，不用于定罪。
6. **在暴力或控制风险下继续讨论安全基地练习**——必须立即转安全出口。

## 灰色地带

- **安全稳定 vs 回避冷漠**：两者表面都可能「不爱吵、很淡定」；核心区分在于——遇到亲密或脆弱时刻，他是自然接住靠近（R5、R7），还是找借口拉开距离。
- **安全型陷在损耗型关系里**：安全型因责任感与善意解释，有时会比别人忍得更久；一旦自己开始持续猜忌、谨小慎微，须把自身状态变化当作关系警报。
- **文化表达差异**：不同文化对情感外露和独立分寸的习惯不同，判断安全行为须结合双方共同语境看实质回应，不照搬单一表达模板。
- **已在伴侣咨询中**：若双方正在做专业伴侣治疗，优先配合咨询师节奏使用本框架。
