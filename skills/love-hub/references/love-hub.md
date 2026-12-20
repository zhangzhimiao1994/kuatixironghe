# love-hub 工作单与来源地图

- 主来源：[art-of-loving.txt](../../../sources/art-of-loving.txt)（Erich Fromm, *The Art of Loving*, 1956）。
- 对应正文：[../SKILL.md](../SKILL.md) ｜ 触发用例：[../test-prompts.json](../test-prompts.json)。
- 用法：本页只做定位、路由、交接与安全核对，不展开任何 atom 的完整分析。操作化的表格、问句与优先级标「（补充）」，不冒充原书原文。
- 路由总原则：安全 → 用户此刻要什么 → 最贴合的一条事实 → 1 个主入口（至多 +1 辅助）→ 交接。一次不要把六个入口都塞给用户。

## A. 来源地图（R 编号 ↔ 原书位置 ↔ 正文用途）

| R | 书 / 章 / 节 | 原文位置 | 关键句（开头） | 路由用途 |
|---|---|---|---|---|
| R1 | *The Art of Loving* · Foreword | `art-of-loving.txt`（Foreword） | “love is not a sentiment which can be easily indulged in by anyone…” | 总前提：爱需要成熟，不是天生会的甜点 |
| R2 | Ch. I · Is Love an Art? | `art-of-loving.txt`（Ch. I 开头） | “IS LOVE an art? Then it requires knowledge and effort.” | → `love-is-an-art`：艺术模型 |
| R3 | Ch. I · Is Love an Art? | `art-of-loving.txt`（Ch. I 中段） | “Most people see the problem of love primarily as that of being loved…” | → `love-is-an-art`：被爱 vs 去爱 |
| R4 | Ch. II · The Theory of Love — Love, the Answer to the Problem of Human Existence | `art-of-loving.txt`（Ch. II 开头） | “The deepest need of man… overcome his separateness…” | → `love-theory-separation`：分离与合一 |
| R5 | Ch. II · 同节 | `art-of-loving.txt`（同节“mature love”段） | “mature love is union under the condition of preserving one's integrity…” | → `love-theory-separation`：成熟之爱与共生之分 |
| R6 | Ch. II · The Objects of Love | `art-of-loving.txt`（“The Objects of Love”引言） | “If I truly love one person I love all persons…” | → `love-types`：爱的对象不限于一人 |
| R7 | Ch. II · The Objects of Love — Erotic Love | `art-of-loving.txt`（Erotic Love 节） | “To love somebody is not just a strong feeling—it is a decision…” | → `love-types`：情爱/决定与承诺 |
| R8 | Ch. III · Love and Its Disintegration in Contemporary Western Society | `art-of-loving.txt`（Ch. III 开头） | “No objective observer of our Western life can doubt that love… is a relatively rare phenomenon…” | → `love-disintegration`：现代社会伪爱 |
| R9 | Ch. III · 同章 | `art-of-loving.txt`（Ch. III 中段） | “Love is not the result of adequate sexual satisfaction…” | → `love-disintegration`：性与爱的因果倒置 |
| R10 | Ch. IV · The Practice of Love | `art-of-loving.txt`（Ch. IV 开头） | “Can anything be learned about the practice of an art, except by practicing it?” | → `love-practice`：练习不可替代 |
| R11 | Ch. IV · The Practice of Love | `art-of-loving.txt`（Ch. IV 后段） | “the practice of love must begin with recognizing the difference between fairness and love.” | → `love-practice`：公平 vs 爱 |
| R12 | Ch. IV · The Practice of Love | `art-of-loving.txt`（Ch. IV 末段） | “Love is an act of faith…” | → `love-practice`：信念与勇气 |

**原文核验**：12 条按英文归一规则（NFKC；仅保留 ASCII 字母与数字、转小写）逐条核为 `sources/art-of-loving.txt` 子串，**12/12 命中**（2026-12-20）。源文本为 OCR 文本，存在换行断词、OCR 杂字符与长行；因此以归一化后的字符串为准，R 节保留可读拼写，不改变原句。

## B. 六个 love skill 路由表

| skill | 它回答的核心问题 | 典型触发（用户可能怎么说） | 交接后它先做什么 | 不先走它的情况 |
|---|---|---|---|---|
| `love-is-an-art` | 爱是不是一门需要学的艺术？我卡在“被爱/找对象/心动”哪个前提？ | “我总遇不到对的人”“是不是我不够好”“为什么心动会淡”“恋爱技巧学了一堆没用” | 复述 → 三前提定位 → 改写成能力问题 → 一个“立于爱中”的微练习 | 已经在问具体训练计划（→ practice）；核心是独处恐慌或失去自己（→ separation） |
| `love-theory-separation` | 人为什么怕分离？为什么越爱越窒息？成熟的爱和共生融合差在哪？ | “一独处就慌”“恋爱后没有自己”“总想黏着/管住对方”“什么是成熟的爱” | 命名一次分离时刻 → 策略与代价 → 完整性检查 → 四要素练习 | 只是择偶/学习前提（→ art）；明确依恋创伤/虐待（先安全与专业支持） |
| `love-types` | 母爱、父爱、手足之爱、情爱（erotic love）、自爱、对神的爱各是什么？彼此关系如何？ | “母爱和父爱差别”“自爱是不是自私”“博爱和专一冲突吗”“情爱只是欲望吗” | 先定位用户问的是哪一种爱/哪段关系 → 对照原文解释其条件与边界 → 联系到用户的具体关系 | 主诉是分离焦虑、社会伪爱或练习方法；这些走 separation / disintegration / practice |
| `love-disintegration` | 为什么现代关系像交易、搭伙、消费，越甜越空？ | “条件匹配好累”“我们像室友/搭伙”“为什么总被戏剧化关系吸引”“现代人不会爱了” | 识别一种具体伪爱/社会模式 → 对照原文机制 → 不把社会批判变成个人羞耻 → 一个小实验 | 主要是个人分离焦虑/某类爱定义；不要把所有感情失败归因于“社会” |
| `love-practice` | 知道道理却做不到，怎么练？ | “怎么练专注、耐心、倾听”“有没有每日练习”“怎么克服自恋/培养信念” | 定位练习前提 → 选一个具体功夫（纪律/专注/耐心/客观性/信/勇气）→ 排可验证日程 | 用户还在“爱是不是艺术”的定向阶段（→ art）；危机时先安全 |
| `love-hub` | 我该从哪入手？能不能先给我总框架？ | “不知道从哪说起”“把这些串起来”“《爱的艺术》到底讲哪几块” | 复述与安全 → 六入口定位 → 1 主（至多 +1 辅）→ 一句判断与交接 | 用户已明确要某个 atom 的深入回答时直接调用该 atom |

> 六个入口合计 6 个 skill（本 hub + 5 个原子），不要擅自增删或改名。路由表与正文一致。

## C. 定位工作单（补充，按 E 节顺序填）

| 字段 | 填写 |
|---|---|
| 1. 用户原话（尽量照录 1–2 句） |  |
| 2. 具体事实（何时、何事、涉及谁、用户做了什么） |  |
| 3. 安全筛查：暴力/威胁/跟踪/性强迫/经济控制/限制自由/自伤/伤人/医疗急症 | 无 / 有：________ → 🛑 STOP，走安全路径 |
| 4. 用户此刻想要什么（倾听 / 概念解释 / 定位 / 一个动作 / 深入方法 / 未明） |  |
| 5. 主诉属于哪类答案（定向 / 分离与融合 / 爱的类型 / 社会伪爱 / 练习方法） |  |
| 6. 候选主入口 + 支持事实 |  |
| 7. 最像的误入口 + 为什么不是它 |  |
| 8. 主入口（只填一个） |  |
| 9. 辅助入口（可空，至多一个）+ 理由 |  |
| 10. 一句贴事实的判断（perspective/insight） |  |
| 11. 立即动作（用户单方面、今天/本周可打勾） |  |
| 12. 交接句 | “接下来走 `________`，它会先________；开始前请补一句________。” |
| 13. 最多 2 个补信息问题 | 1. 2. |
| 14. 7 天后回看 | 继续 / 换入口 / 暂停 / 转专业支持 |

**定位示例（补充）**：用户说“他一不回消息我就心慌，一直想发消息确认，发完又觉得自己很没出息；我是不是不适合谈恋爱？”
- 安全：无危险信号。
- 具体事实：对方不回消息 → 心慌 → 反复发消息确认 → 事后羞耻。
- 主诉：分离感被激活后用反复求证来缓解，随后羞耻；不是先问“适合不适合恋爱”。
- 主入口：`love-theory-separation`（命名分离时刻、策略与代价）。
- 排除：`love-is-an-art`（不是择偶/学习前提问题）；`love-practice`（先理解分离机制，练习可作辅助）。
- 判断/动作：先把“心慌—求证—羞耻”作为一次分离时刻记录，不急着给对方或自己定性；本周记 3 次触发与后续感受。
- 交接：`love-theory-separation` 会先还原那一次具体时刻，再一起看这种缓解方式的代价。

## D. 安全与边界核对单

- [ ] 我先复述了用户的具体事实，而不是先亮出六入口表？
- [ ] 我问过/确认过暴力、威胁、跟踪、性强迫、经济控制、限制自由、自伤/伤人、医疗急症吗？
- [ ] 有 → 我是否 STOP 并给出当地紧急服务（中国大陆 110/120；其他地区当地急救号码）、危机热线/可信赖的人/专业支持？
- [ ] 我只选了一个主入口（至多 +1 辅助），并写了理由与排除项？
- [ ] 我没有把六个 atom 全讲一遍，也没有用“你可以看 A/B/C/D/E”代替定位？
- [ ] 我没有诊断依恋类型/人格障碍/精神疾病，没有预测关系结局，没有替用户做重大决定？
- [ ] 我避免了性别、性取向、婚姻状态、关系形式的刻板印象与道德评判？
- [ ] 若用户只想倾听/只想理解概念，我是否尊重并停止了派单？
- [ ] 我提醒了本维度不替代专业治疗/诊断/危机支持（在适当时）？

## E. 原文局限与路由陷阱

1. **这是 1956 年的文本**：书中关于男性/女性“天然路径”、同性恋、资本主义社会性格等部分论述带有时代局限；只能提取可检验的机制，不能当现代临床结论或行为规范。
2. **“成熟的爱”不是道德等级**：不能拿它贬低单身、离婚、性经历、性取向、非传统关系或需要陪伴的人；也不能用它劝人留在伤害中。
3. **不要把“分离”当所有焦虑的临床原因**：它是 Fromm 的哲学—心理学解释视角；持续焦虑/抑郁/创伤应转介专业支持。
4. **不要把社会批判变成个人羞耻**：`love-disintegration` 分析的是社会模式（市场交换、团队婚姻、性技巧迷思等），不是给用户贴“你被消费主义腐蚀了”的标签。
5. **不要混用维度**：若问题核心是婚姻冲突/沟通修复（`marriage-*`）、依恋模式（`attach-*`）、EFT（`eft-*`）、精神健康危机，明确边界并转对应入口或专业支持。
6. **原子目录可能随批次建设**：本 hub 只依赖六个约定 slug（`love-hub`、`love-is-an-art`、`love-theory-separation`、`love-types`、`love-disintegration`、`love-practice`）；若某原子尚未落盘，在正文中仍按约定交接并说明该入口尚在建设中，不临时改名。
