# marriage-diagnosis-selfcheck 工作单与来源地图

- 主来源：[why-marriages-succeed-or-fail.txt](../../../sources/why-marriages-succeed-or-fail.txt)（Chapter 6 “Your Marriage: The Diagnosis”）；[seven-principles-making-marriage-work.txt](../../../sources/seven-principles-making-marriage-work.txt)（Introduction 与 Chapter 2 “What Does Make Marriage Work?”）。
- 对应正文：[../SKILL.md](../SKILL.md)；触发用例：[../test-prompts.json](../test-prompts.json)。
- 用法：按正文 E 节顺序填 B–G。标“（补充）”的八域合并、三档状态、优先级、行动卡与复检周期是本 skill 的执行设计，不冒充原书原文。本工作单是自助自检，不作临床诊断、不合成婚姻总分、不替用户决定去留。

## A. 来源地图（R 编号 ↔ 原文位置 ↔ 正文用途）

| R | 来源书与章节 | 原文位置 | 关键句（开头） | 正文用途 |
|---|---|---|---|---|
| R1 | Why Marriages Succeed or Fail · Ch. 6 | `why-marriages-succeed-or-fail.txt` L21 | “Seeing clearly where the fault lines and shaky points…” | 自检是看清断层的第一步 |
| R2 | Why Marriages Succeed or Fail · Ch. 6 | `why-marriages-succeed-or-fail.txt` L21 | “Summarize the diagnosis of your marriage…” | 用清单逐领域汇总问题；步骤 2 |
| R3 | Why Marriages Succeed or Fail · Ch. 6 | `why-marriages-succeed-or-fail.txt` L21 | “If either you or your partner came out high on criticism…” | 批评是共同问题；非单方病理 |
| R4 | Why Marriages Succeed or Fail · Ch. 6 | `why-marriages-succeed-or-fail.txt` L21 | “Contempt is directly corrosive of love in marriages.” | 鄙视的强腐蚀性；优先级 3 |
| R5 | Why Marriages Succeed or Fail · Ch. 6 | `why-marriages-succeed-or-fail.txt` L21 | “Defensiveness is almost always a two-way street.” | 辩护是双向的；不贴单方标签 |
| R6 | Why Marriages Succeed or Fail · Ch. 6 | `why-marriages-succeed-or-fail.txt` L21 | “The stonewaller is overwhelmed by all this negative emotion…” | 筑墙是淹没后的撤退；I 节 |
| R7 | Why Marriages Succeed or Fail · Ch. 6 | `why-marriages-succeed-or-fail.txt` L21 | “When distressing thoughts about your partner…” | 固化内思的破坏性；优先级 4 |
| R8 | Why Marriages Succeed or Fail · Ch. 6 | `why-marriages-succeed-or-fail.txt` L21 | “This is a sign of trouble if either of you are disappointed…” | 负向婚姻史的信号；步骤 2 |
| R9 | Why Marriages Succeed or Fail · Ch. 6 | `why-marriages-succeed-or-fail.txt` L21 | “The pivotal pressure that is the keystone to this cascade…” | 淹没是距离隔离链的拱心石；优先级 2 |
| R10 | Why Marriages Succeed or Fail · Ch. 6 | `why-marriages-succeed-or-fail.txt` L21 | “If you can learn to calm these feelings…” | 先稳定淹没，才谈修复；步骤 4 |
| R11 | The Seven Principles for Making Marriage Work · Ch. 2 | `seven-principles-making-marriage-work.txt` L15 | “Unhappy marriages always came up short in at least one…” | 七领域研究背景；不作个人命运预测 |
| R12 | The Seven Principles for Making Marriage Work · Introduction | `seven-principles-making-marriage-work.txt` L11 | “We’ve also expanded and updated the interactive nature…” | 各原则配问卷；步骤 2–3 |

**原文核验**：以上 12 条按与 `tools/verify_citations.py` 相同的英文归一规则（NFKC，仅保留 ASCII 字母与数字、转小写）逐条核为源文件子串；同时保留原书弯引号、破折号与拼写，逐条亦为原文精确子串（12/12，2026-12-20）。Why Marriages 第 6 章位于 L21，Seven Principles 第 2 章位于 L15、导论位于 L11。

### 原书自检工具索引（按原书使用，不另造总分）

| 来源 | 工具／领域 | 原书用法 |
|---|---|---|
| Why Marriages · Ch. 6 | Your Marriage: A Diagnostic Checklist | 勾选婚姻风格、爱与尊重、四骑士、消极内思、距离与隔离链、婚姻史各领域是否有问题 |
| Why Marriages · Ch. 4 | Self-Test: Flooding | 24 个“是／否”；书里说“是”超过 8 个提示易在冲突中被淹没（用于本工作单第 4 域） |
| Why Marriages · Ch. 4 | Self-Test: Distress-Maintaining Thoughts | 22 个“是／否”；两组各 12 题，每组“是”≥4 提示该倾向（用于第 5 域） |
| Why Marriages · Ch. 4 | Self-Test: Telling Your Story | Part A、B 各 16 题；“是”数 A − B，≥6 偏正向、<6 提示欣赏与联结感值得警惕（用于第 5 域） |
| Seven Principles · Ch. 4 | Love Maps Questionnaire | 20 个 T/F；每题“是”1 分，10 分及以上视为该领域优势（用于第 6 域） |
| Seven Principles · Ch. 5 | Fondness and Admiration Questionnaire | 20 个 T/F；每题“是”1 分，10 分及以上视为该领域优势（用于第 7 域） |
| Seven Principles · Ch. 9–10 | 修复、冲突、性等主题问卷 | 各按所在章节使用；本工作单不把不同问卷相加 |

## B. 八域自检表（步骤 2–3）

每域写 1–2 条具体证据，别写“他就是坏／我们完了”这类无场景结论。证据不足写“未知”。“状态”只填：较稳／有信号／未知（补充）。

| 领域 | 具体证据（何时、谁、说了什么／做了什么） | 频率与影响 | 来源（我／双方／已有问卷） | 状态 |
|---|---|---|---|---|
| 1 安全与尊重 |  |  |  |  |
| 2 冲突风格与修复 |  |  |  |  |
| 3 四骑士（批评／鄙视／辩护／筑墙） |  |  |  |  |
| 4 淹没与距离 |  |  |  |  |
| 5 内思与婚姻史 |  |  |  |  |
| 6 爱情地图 |  |  |  |  |
| 7 欣赏与转向 |  |  |  |  |
| 8 可解决问题／僵局与共同意义 |  |  |  |  |

**安全核对（必须单独回答）**：
- [ ] 最近没有推搡、殴打、掐脖、性强迫、威胁、跟踪、限制花钱／出门／联系亲友
- [ ] 我不害怕和伴侣谈这些问题（若害怕，请在下方写“需先做安全计划”）
- [ ] 当前没有自伤／伤人念头或即时危险（若有，停止本表并联系当地危机／紧急支持）

**至少两项带证据的优势（步骤 3 必填）**：
1. ________________（证据：________________）
2. ________________（证据：________________）

## C. 现有问卷分数记录（可选，步骤 2–3）

| 问卷／主题 | 谁填的 | 何时填的 | 分数／结果 | 对应领域 | 备注（是否与证据一致） |
|---|---|---|---|---|---|
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |

**读分规则**：按原问卷的阈值与用途解读；不合成总分、不把一方分数当另一方证据、不把任何一次分数当婚姻终局判决。若分数与具体证据矛盾，以具体行为与安全证据为先，并考虑专业访谈。

## D. 优先级与转介路由（步骤 4–5）

**本轮优先入口（只选 1–2 个）**：

| 顺序 | 入口／领域 | 为什么优先（证据） | 风险／排除项 | 对应 skill |
|---|---|---|---|---|
| 主入口 |  |  |  |  |
| 次入口（可选） |  |  |  |  |

**本轮先不处理（至少写 1 项）**：________________（原因：________________）

**路由参考**：

| 入口 | 去的 skill |
|---|---|
| 批评／鄙视／辩护／筑墙的具体识别与替代 | `marriage-four-horsemen` |
| 情绪淹没、冷战、距离隔离链 | `marriage-flooding-distance` |
| 消极内思、婚姻史被重写 | `marriage-distress-thoughts-history` |
| 爱情地图过时 | `marriage-love-maps` |
| 欣赏与喜爱变薄 | `marriage-fondness-admiration` |
| 日常小连接、修复尝试接不住 | `marriage-turn-toward-repair` |
| 难以接受伴侣影响、重大决定独断 | `marriage-accept-influence` |
| 具体可解决的问题（家务、钱、时间等） | `marriage-solvable-problems` |
| 反复僵局、价值观与梦想冲突 | `marriage-gridlock-dreams` |
| 共同目标、角色、仪式与意义稀薄 | `marriage-shared-meaning` |
| 冲突风格长期不合拍 | `marriage-styles` |
| 理解整体婚姻研究与七原则框架 | `marriage-what-works` |

**必须转介／暂缓自助的情况（勾选，若有请先处理）**：
- [ ] 暴力、性强迫、威胁、跟踪、经济控制或即时危险 → 当地紧急服务／专业支持
- [ ] 严重且持续的淹没、抑郁、焦虑、失眠或日常功能受损 → 专业评估
- [ ] 自伤／伤人念头 → 危机支持
- [ ] 成瘾、未处理的重大创伤 → 相应专业支持
- [ ] 反复自助尝试后关系仍持续恶化 → 伴侣治疗／个体咨询

## E. 本周行动卡（步骤 5）

> 本轮只练：________________________________（来自哪个 skill：____________）
> 我／我们会在 ____________（时间）做 ____________（具体行为）。
> 做完的标志：________________________________
> 情绪升高时的暂停办法：________________________________
> 这是我可以控制或邀请对方参与的部分；我不替对方承诺：________________
> 复检日期：____________

## F. 2–4 周复检（步骤 6）

| 复测项 | 基线 | 复检 | 结论（继续／调整／转介） |
|---|---|---|---|
| 主入口对应的具体证据 |  |  |  |
| 次入口（若有） |  |  |  |
| 优势是否仍能被看见 |  |  |  |
| 行动卡完成情况 |  |  |  |
| 安全状态 |  |  |  |

**复检决定（勾一项）**：
- [ ] 继续同一入口 2–4 周，下一轮仍只看这一块
- [ ] 调整行动（改小、改具体、改时间）
- [ ] 换到第二入口或对应 skill
- [ ] 转介伴侣治疗／个体心理／精神科评估／危机支持（即时危险请直接联系当地紧急服务）

## G. 收口检查

- [ ] 我明确这是自助自检，不把它当临床诊断，也没有给伴侣贴人格／精神疾病标签
- [ ] 我先做了安全筛查，没有用“沟通不好”盖过暴力、强迫或恐惧
- [ ] 八域表的“有信号”项都有具体证据，未知项没有脑补
- [ ] 我写了至少 2 项带证据的优势，没有只列问题
- [ ] 我没有造婚姻总分或离婚预测，也没有拿问卷分数互相定罪
- [ ] 优先入口只有 1–2 个，行动卡具体到时间、行为与完成标志
- [ ] 我约定了 2–4 周复检，并知道何时停止自助、找专业帮助

**安全出口**：如存在亲密伴侣暴力、虐待、性强迫、跟踪、威胁或任何即时危险，停止本工作单，优先联系当地紧急服务、危机热线、可信赖的亲友与专业支持；不要在可能激怒对方的场合摊牌。本工作单不替代伴侣治疗、心理治疗、精神科评估或危机干预，不按性别刻板印象推断个人，也不把书中的群体研究当作对个人的命运预测。
