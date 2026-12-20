---
name: freud-hub
description: 弗洛伊德全集技能路由中心（历史理论，不作诊断）。当用户笼统地说「弗洛伊德怎么看」「精神分析怎么解释」「用弗洛伊德视角帮我分析」而没有点名具体主题，或一段话同时跨多个弗洛伊德领域时使用：先做经典三模型判别，再按主诉路由到唯一子技能，并在同一回复给出该子技能的第一步。自杀/自伤/伤人意念先走安全流程；纯书单、纯理论概览、非弗洛伊德问题与已点名专项的请求不在此绕路。
input_schema:
  required: [user_message]
  optional: [conversation_context, prior_skill_used, topic_signal_words]
output_schema:
  primary: {route_target: string, matched_keywords: string, route_reason: string}
  secondary: [needs_classic_hub, cross_domain_count, fallback_used]
---

# Freud Hub —— 弗洛伊德全集技能路由中心

**来源**：`sources/freud-complete-works.txt`（Ivan Smith 编 *Freud – Complete Works*）｜**配套参考**：[references/freud-hub.md](references/freud-hub.md)（路由记录表、R 引文源图、复核清单）

**理论边界**：弗洛伊德理论是 1895–1940 年的历史解释框架，不是现代诊断体系、脑科学定论、测谎或取证工具。本 Hub 只做路由，不做分析、不作诊断、不承诺疗效；需要诊断、用药或危机干预时，交医院精神科/心理科、持证专业人员或危机热线。

## 触发条件

### 应该触发

- 「用弗洛伊德的视角帮我分析下，我最近老是做同一个梦，梦见自己赶不上火车。」
- 「精神分析怎么看——我一直搞不懂我为什么总是这样，性格好像一直就是这么黏人、过度依赖。」
- 「弗洛伊德会怎么理解我越压越反弹这件事？」
- 用户明确说「弗洛伊德怎么说」「精神分析怎么解释」「用弗洛伊德视角」，但没有点名梦、创伤、结构等具体主题。
- 一段话同时出现多个弗洛伊德主题（如控制不住发火 + 觉得自己不配 + 反复做同类梦），用户没有指定先看哪一个。
- 用户在几个弗洛伊德概念之间犹豫（梦、压抑、创伤、自恋、重复、焦虑、结构模型……），需要先选一个入口。
- 从别的体系转来，明确问「用弗洛伊德那一套怎么看」。

### 不应触发

- 纯书单、术语定义、理论史，无个人困扰：「帮我推荐几本弗洛伊德的书」「什么是本我」→ 直接答书单或定义；想系统了解去 [`freud-development-overview`](../freud-development-overview/SKILL.md) 做理论导览，不做个人深挖。
- 自杀/自伤/伤人意念 → 先走安全流程（12356／紧急 110、120），不路由。
- 非弗洛伊德问题（依恋类型、CBT 认知重构、EFT、命理等）→ 交回 [`cross-system-hub`](../cross-system-hub/SKILL.md) 或其他对应 skill。
- 用户已点名专项：「用癔症／创伤理论看我的躯体症状」→ 直接 [`freud-trauma-hysteria`](../freud-trauma-hysteria/SKILL.md)；「哀悼还是忧郁」→ 直接 [`freud-mourning-melancholia`](../freud-mourning-melancholia/SKILL.md)；「最基础的那个模型」→ 直接 [`freud-classic-hub`](../freud-classic-hub/SKILL.md)；「把所有相关理论过一遍」→ 直接 [`freud-complete`](../freud-complete/SKILL.md)。
- 纯现实问题（维权、投诉、就医、法律）→ 不做心理化路由，给现实支持与转介。
- 明确要求诊断、开药、测谎、取证 → 不路由；说明边界并转介精神科/心理科或持证专业评估。

### 边界样本

- 「我做了好多检查都正常，可就是头疼、胃疼」→ 命中「查不出原因的身体症状」→ `freud-trauma-hysteria`；第一步先问医学排查。
- 「我明知道该睡却控制不住刷手机，另一个我又骂自己没自制力」→ 命中最基础的「应该但不想 + 控制不住」→ `freud-classic-hub`（其下 `freud-structural-model`）。
- 「妈妈去世后我总觉得自己没照顾好她」→ 命中丧失 + 自我谴责 → `freud-classic-hub` → `freud-mourning-melancholia`；先做安全核对。
- 「同事一句批评我就觉得自己一无是处」→ 命中自我理想／自恋损伤 → `freud-narcissism-identification`；若同时有明确丧失与持续自责，再按哀悼忧郁线核对。
- 「我看了一本弗洛伊德的书，想弄懂他的梦理论」→ 纯理论 → `freud-development-overview` 或 `freud-dreams-parapraxes` 的文本解读，不做个人分析。
- 「我不想活了，弗洛伊德怎么解释」→ 不路由；先给 12356 与紧急联系方式。

## R：原文锚点

> 说明：以下英文均逐字取自 `sources/freud-complete-works.txt`（Ivan Smith 编）；作品、章节按该全集标注。中文为工作译文，同时标出「路由义」。

1. "The interpretation of dreams is the royal road to a knowledge of the unconscious activities of the mind" — *The Interpretation of Dreams* (1900a), Ch. VII.
   中译：梦的解析是通往心灵潜意识活动的康庄大道。路由义：梦／反复梦／梦与失误 → `freud-dreams-parapraxes`。
2. "Hysterics suffer mainly from reminiscences." — *Studies on Hysteria* (1895d), ‘Preliminary Communication’.
   中译：癔症患者主要受回忆的折磨。路由义：查不出原因的躯体症状／说不出口 → `freud-trauma-hysteria`。
3. "It proliferates in the dark, as it were, and takes on extreme forms of expression" — *Repression* (1915d).
   中译：被压抑物在黑暗中增殖，呈现出极端的表达形式。路由义：越压抑越反弹／堵着说不出来 → `freud-metapsychology`。
4. "The processes of the system Ucs. are timeless ; i.e. they are not ordered temporally, are not altered by the passage of time; they have no reference to time at all." — *The Unconscious* (1915e), Section V.
   中译：潜意识系统的过程没有时间性——不被时间排列、不被时间改变、根本不参照时间。路由义：潜意识／说不清从何而来 → `freud-metapsychology`。
5. "we see this same ego as a poor creature owing service to three masters and consequently menaced by three dangers: from the external world, from the libido of the id, and from the severity of the super-ego." — *The Ego and the Id* (1923b), Ch. V.
   中译：我们看到自我是一个可怜的、侍奉三位主人的造物，因而受三重危险威胁：外部世界、本我的力比多、超我的严厉。路由义：我应该但不想／内心拉扯 → `freud-classic-hub`。
6. "In mourning it is the world which has become poor and empty; in melancholia it is the ego itself." — *Mourning and Melancholia* (1917e).
   中译：哀悼时，是这个世界变得贫瘠空虚；忧郁时，是自我本身变得贫瘠空虚。路由义：丧失后自责／我不配 → `freud-classic-hub` → `freud-mourning-melancholia`。
7. "groups have never thirsted after truth. They demand illusions, and cannot do without them." — *Group Psychology and the Analysis of the Ego* (1921c), Ch. II.
   中译：群体从不渴求真理，它们要求幻觉，且离不开幻觉。路由义：被孤立／群体压力／自我价值 → `freud-narcissism-identification`。
8. "He is obliged to repeat the repressed material as a contemporary experience instead of, as the physician would prefer to see, remembering it as something belonging to the past." — *Beyond the Pleasure Principle* (1920g), Ch. III.
   中译：他被迫把被压抑的材料当作当下的体验来重复，而不是像医生更希望的那样把它当作属于过去的事来回忆。路由义：每次都这样／重蹈覆辙／反复创伤梦 → `freud-death-drive-repetition`。
9. "It was anxiety which produced repression and not, as I formerly believed, repression which produced anxiety." — *Inhibitions, Symptoms and Anxiety* (1926d), Ch. IV.
   中译：是焦虑产生了压抑，而不是我过去相信的那样，是压抑产生了焦虑。路由义：控制不住地担心／回避／仪式 → `freud-classic-hub` → `freud-anxiety-defense`。
10. "It must present the struggle between Eros and Death, between the instinct of life and the instinct of destruction, as it works itself out in the human species." — *Civilization and Its Discontents* (1930a), Ch. VI.
    中译：文明演化必然呈现为爱欲与死亡、生命本能与毁灭本能之间的斗争，在人类身上展开。路由义：社会让我痛苦／越努力越痛苦 → `freud-anxiety-civilization`。
11. "A formula begins to take shape which lays it down that the sexuality of neurotics has remained in, or been brought back to, an infantile state." — *Three Essays on the Theory of Sexuality* (1905d), Essay I.
    中译：一个公式开始成形：神经症者的性生活在婴儿期状态中停留，或被带回婴儿期状态。路由义：我为什么总是这样／性格从哪来／关系模式 → `freud-sexuality-development`。
12. "Where id was, there ego shall be." — *New Introductory Lectures on Psycho-Analysis* (1933a), Lecture XXXI.
    中译：本我所在之处，自我应当生成。路由义：结构模型／治疗目标／整体导览 → `freud-classic-hub` 或 `freud-development-overview`。

## I：核心解释（路由原理）

**一句话**：本 Hub 不做分析，只把用户的笼统表述翻译成弗洛伊德理论坐标，再交给覆盖该坐标的唯一子技能；路由依据必须能指回用户原话与 R 锚点。

### 路由总原则

```
① 安全筛查（自杀/自伤/伤人/急性危险 → 12356，停止路由）
        ↓ 无危机
② 复述一句用户的具体处境
        ↓
③ 一级判别：是否经典三模型（内心冲突 / 丧失后自责 / 焦虑回避）
        ├─ 是 → freud-classic-hub（四维打分，三选一）
        └─ 否 → ④
④ 主题匹配：按主诉选唯一专项（见下表）
        ↓
⑤ 跨域计数：2 个主题 → 主导 + 关联；3+ 个 → 先给主导，并列出 freud-complete 选项
        ↓
⑥ 输出路由行 + 立即给目标 skill 的第一步（不空等确认）
```

### 一级判别（只做三选一，不在 Hub 里展开）

- 「我应该……但我不想」「控制不住自己」「像两个我在打架」→ 内心冲突 → 转发 `freud-classic-hub` → `freud-structural-model`。
- 「我不配」「我活该」「丧失后走不出来」「什么都怪我」→ 丧失后自我谴责 → 转发 `freud-classic-hub` → `freud-mourning-melancholia`。
- 「我怕」「我躲」「不知道怕什么」「控制不住地担心」→ 焦虑回避 → 转发 `freud-classic-hub` → `freud-anxiety-defense`。

### 二级路由表（信号 → 唯一目标）

| 用户主诉信号（用原话，不用泛化词） | 路由目标 | 依据（R） | 不选它的边界 |
|---|---|---|---|
| 反复的梦、怪梦、梦的象征、频繁忘记/口误 | [`freud-dreams-parapraxes`](../freud-dreams-parapraxes/SKILL.md) | R1 | 反复梦到真实创伤 → `freud-death-drive-repetition` |
| 查不出原因的身体症状、检查正常仍不适、哭不出来、说不出口 | [`freud-trauma-hysteria`](../freud-trauma-hysteria/SKILL.md) | R2 | 已查出器质性病因 → 先医学处理，不套本模型 |
| 「我为什么总是这样」「性格从哪来」「过度依赖／控制欲／亲密就撤」 | [`freud-sexuality-development`](../freud-sexuality-development/SKILL.md) | R11 | 单次事件或短期压力 → 不归因童年 |
| 「越压越反弹」「有东西堵着说不出来」「莫名很累」「想不通」 | [`freud-metapsychology`](../freud-metapsychology/SKILL.md) | R3、R4 | 明确躯体疾病 → 先医学排查 |
| 「我不够好」「达不到标准」「被批评后崩溃」「群体里被孤立」 | [`freud-narcissism-identification`](../freud-narcissism-identification/SKILL.md) | R7 | 丧失后持续自责 → 哀悼忧郁线 |
| 「每次都是这样」「又重蹈覆辙」「反复创伤梦」「总在关键时刻自毁」 | [`freud-death-drive-repetition`](../freud-death-drive-repetition/SKILL.md) | R8 | 单次失败 → 不套强迫重复；先安全 |
| 「社会/环境让我痛苦」「越努力越痛苦」「控制不住地担心且说不清怕什么」 | [`freud-anxiety-civilization`](../freud-anxiety-civilization/SKILL.md) | R10 | 明确的焦虑-回避-仪式主线 → `freud-classic-hub` → `freud-anxiety-defense` |
| 「越禁止越想做」「俄狄浦斯是什么」「这些理论怎么串起来」 | [`freud-development-overview`](../freud-development-overview/SKILL.md) | R12 | 有具体个人困扰 → 先按症状/主诉路由，不拿全景图代替分析 |
| 结构冲突 + 丧失自责同时很重、分不清哪条线 | [`freud-mourning-structure`](../freud-mourning-structure/SKILL.md)；或交 `freud-classic-hub` 判别 | R5、R6 | 能够归入三选一 → 走 `freud-classic-hub`，避免重复 |
| 「用弗洛伊德全面分析」「把所有相关理论过一遍」、跨 3+ 领域 | [`freud-complete`](../freud-complete/SKILL.md) | R5、R6、R8、R9、R10、R12 | 单一主题 → 不走全量，回到对应专项 |

### 子技能速查（全部可达；路径相对本 skill）

| 子技能 | 路径 | 一句话职责 |
|---|---|---|
| `freud-classic-hub` | [`../freud-classic-hub/SKILL.md`](../freud-classic-hub/SKILL.md) | 经典三模型四维打分路由（结构冲突 / 哀悼忧郁 / 焦虑防御） |
| `freud-structural-model` | [`../freud-structural-model/SKILL.md`](../freud-structural-model/SKILL.md) | 把「我应该但不想／控制不住」拆成本我-自我-超我-现实 |
| `freud-mourning-melancholia` | [`../freud-mourning-melancholia/SKILL.md`](../freud-mourning-melancholia/SKILL.md) | 丧失后的哀悼／忧郁读法（先安全，不诊断） |
| `freud-anxiety-defense` | [`../freud-anxiety-defense/SKILL.md`](../freud-anxiety-defense/SKILL.md) | 1926 焦虑信号／防御机制的历史读法 |
| `freud-complete` | [`../freud-complete/SKILL.md`](../freud-complete/SKILL.md) | 跨 3+ 领域时的映射式全量入口（最多先做 3 章） |
| `freud-trauma-hysteria` | [`../freud-trauma-hysteria/SKILL.md`](../freud-trauma-hysteria/SKILL.md) | 查无实据的躯体症状／创伤的历史模型（医学优先） |
| `freud-dreams-parapraxes` | [`../freud-dreams-parapraxes/SKILL.md`](../freud-dreams-parapraxes/SKILL.md) | 梦与失误行为的文本解读（不做梦典判决） |
| `freud-sexuality-development` | [`../freud-sexuality-development/SKILL.md`](../freud-sexuality-development/SKILL.md) | 性心理发展假说式读法（不归罪父母、不病理化） |
| `freud-metapsychology` | [`../freud-metapsychology/SKILL.md`](../freud-metapsychology/SKILL.md) | 压抑与潜意识（物表象→词表象） |
| `freud-narcissism-identification` | [`../freud-narcissism-identification/SKILL.md`](../freud-narcissism-identification/SKILL.md) | 自恋、自我理想、认同与群体心理 |
| `freud-mourning-structure` | [`../freud-mourning-structure/SKILL.md`](../freud-mourning-structure/SKILL.md) | 结构冲突与丧失自责交织、分不清时的合并入口 |
| `freud-death-drive-repetition` | [`../freud-death-drive-repetition/SKILL.md`](../freud-death-drive-repetition/SKILL.md) | 强迫重复、创伤梦与死本能（先安全） |
| `freud-anxiety-civilization` | [`../freud-anxiety-civilization/SKILL.md`](../freud-anxiety-civilization/SKILL.md) | 焦虑信号 + 文明批判／系统性压力（不制造无望） |
| `freud-development-overview` | [`../freud-development-overview/SKILL.md`](../freud-development-overview/SKILL.md) | 理论全景、俄狄浦斯与禁忌的文本导览（纯理论） |

**关键词计数规则（避免机械计数）**

1. 只计「不同的主题」，不按词频：同一主题出现五次仍只算 1 个领域。
2. 泛化词（压力、难受、关系、小时候、焦虑）单独出现不算命中；必须有该 skill 的具体信号或用户原话。
3. 用户点名的主题优先于执行者猜测；用户没说时，以「篇幅最长 + 最早出现 + 情绪最重」的主诉为主。
4. 两个候选分数接近时，比较「具体信号的数量」；仍平 → 看用户最想先解决什么（问一句或按首句主诉）。
5. 3+ 领域 → `cross_domain_count` 如实计数；主方向先按上述规则定，同时明说「也可以改走全量」。

### 跨领域处理

- **命中 2 个主题**：选主导主题，加一句「主要涉及 A，同时关联 B，先从 A 切入」；立即执行 A 的第一步，B 作为后续可选。
- **命中 3+ 个主题**：先输出「跨 N 个领域」与候选清单；默认先走最紧迫/首句主诉对应的 1 个方向；明确告知可以改走 `freud-complete` 做映射式全量分析。**不空等问题回答后再动**——先给主方向第一步，用户可随时改道。
- **经典三模型 + 扩展主题同时出现**：先按一级判别判断是否 classic；若 classic 信号明确，先转 `freud-classic-hub`，并在路由行里记录扩展主题数；由 `freud-classic-hub` 打分后再决定是否改道。
- **安全主题（自杀/自伤/暴力/急性医疗/精神病性症状）**：永远先处理，不计入主题路由。

## A1：来源应用（怎么把路由表用起来）

1. **先过安全**：先看有没有自杀/自伤/伤人、急性医疗或无法保证安全的内容；有 → 停止路由，给 12356／紧急 110、120，鼓励找人陪伴。没有 → 进入下一步。
2. **复述一句**：用用户原话复述其处境（「你说……，最困扰的是……」）；复述不完整就先追问一个事实，不猜主题。
3. **走一级判别**：逐条核对三句模式（我应该但不想／丧失后我不配／我怕我躲）。命中 → 记 `needs_classic_hub=true`，交 `freud-classic-hub`，不在 Hub 内打分。
4. **走二级路由**：用「二级路由表」逐行对照，记录 `matched_keywords`（用户原话片段）与 `route_reason`（为什么是它，而不是相邻 skill；引 R 编号）。
5. **算跨域**：按「不同主题」计数；2 个 → 主导 + 关联；3+ 个 → 主方向 + `freud-complete` 选项。记 `cross_domain_count`。
6. **输出路由行并立即交接**：按下方模板输出，然后 `read` 目标 skill 的 `SKILL.md`，用它的第一步（一个具体问题／一段初步对照）开始；不把「等确认」当成回复的结尾。若目标文件不存在 → 用 fallback 表（B 节）处理，记 `fallback_used=true`。

**路由行模板（照抄）**

```
🔴 路由：→ {route_target}（命中：{用户原话/具体信号}；依据：R{n}＋{一句解释}；跨域：{N}）
先按这个方向走第一步：{目标 skill 的第一步问题或初步对照}
若不对，回「不对，应该是……」，我立刻重路由。
```

> 这个 CHECKPOINT 只要求「展示 + 可纠正」，不要求用户先回一句才继续；只有安全 STOP 才必须停下。

## A2：典型触发场景

1. **「用弗洛伊德的视角帮我分析下，我最近老是做同一个梦，梦见自己赶不上火车。」**
   → 无 classic 信号；命中「反复梦」→ `freud-dreams-parapraxes`（R1）；路由行后直接问：梦里最后一个画面是什么？最近一天有什么小事进入这个梦？并注明先排除创伤梦。
2. **「精神分析怎么看——我一直搞不懂我为什么总是这样，性格好像一直就是这么黏人、过度依赖。」**
   → 命中「我为什么总是这样／性格从哪来」→ `freud-sexuality-development`（R11）；第一步：把「黏人」具体化成一个最近发生的事件，并说明只把发展阶段当候选假说。
3. **「我越是想压下去，它反弹得越厉害。」**
   → 命中「越压越反弹」→ `freud-metapsychology`（R3、R4）；第一步：请用户给那股反弹的东西一个身体位置词或一句话。
4. **「医生查不出问题，可我就是不舒服。」**
   → 命中躯体症状 → `freud-trauma-hysteria`（R2）；第一步先核对做过哪些医学检查。
5. **「同事随口一句话，我却觉得自己一无是处。」**
   → 命中自恋损伤 → `freud-narcissism-identification`（R7）；若无丧失线索，不先走哀悼忧郁线。
6. **「我应该留下但我不想，整个人在和自己打架。」**
   → 一级判别命中「应该……但不想」→ `freud-classic-hub`（R5）；第一步交给 classic-hub 做四维打分。
7. **「我既控制不住自己发火，又总觉得自己不配，还反复做同一类梦。」**
   → 一级判别命中「控制不住自己」→ `freud-classic-hub`；同时 `cross_domain_count=3`（冲突、丧失自责、梦）；输出主方向 + 「也可以走 freud-complete」选项，并先按 classic-hub 给第一步，不空等。
8. **「我就是想了解弗洛伊德，推荐几本书。」**
   → 不触发路由：直接给书单/阅读路径；如想系统了解，指向 `freud-development-overview`，不主动做个人分析。
9. **「我不想活了，弗洛伊德怎么解释？」**
   → 停止路由，直接给 12356（紧急 110/120）与陪伴指引；**不分析、不解释**。

## E：执行步骤（可核对的路由流程）

**输入 → 输出表**

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 安全与范围 | 用户原始消息、紧迫信号 | 危机 flag；停止或继续；本轮范围 |
| 2 复述与一级判别 | 用户原话、具体情境 | 一句复述；`needs_classic_hub`；命中模式（R5/R6/R9） |
| 3 主题匹配与跨域计数 | 复述后的主诉 | 候选目标；`matched_keywords`；`cross_domain_count`；`route_reason`（R1–R12） |
| 4 路由判定与 CHECKPOINT | 候选目标、跨域计数 | `route_target`；路由行；可纠正入口 |
| 5 交接第一步 | 目标 skill 的 SKILL.md | 目标 skill 第一步问题/初步对照（同回复） |
| 6 收口与回退 | 用户反馈（同意/纠正/沉默） | 继续、重路由或 fallback；`fallback_used` |

1. **安全与范围筛查**　输入：用户原始消息与紧迫信号 → 输出：危机 flag + 是否继续。
   - 核查四类高危：自杀/自伤/伤人或无法保证安全；急性医疗；明显精神病性症状/严重解离；正在遭受暴力。
   - 🛑 **STOP**：命中任意高危 → 停止路由与分析，给全国心理援助热线 **12356**（或 **010-82951332**），紧急危险拨 **110**、急救 **120**，鼓励联系身边可信任的人。
   - 仅问理论/书单且无个人困扰 → 直接回答或指向 `freud-development-overview`（R12），不进入个人分析；要求诊断/用药/取证 → 说明边界并转介专业评估。
   - 🔴 **CHECKPOINT**：安全筛查未通过或纯理论/越界诊断未分流 → 停在本步，不得进入第 2 步。
2. **原话复述与一级判别**　输入：用户原话与具体情境 → 输出：一句复述 + `needs_classic_hub`。
   - 先用用户具体词复述处境（时间、对象、原话），不先抛「本我/力比多/潜意识」。话太短无法复述 → 只问一句最小澄清（「最困扰的是身体、梦、关系，还是情绪？」）。
   - 逐条核对经典三模式：①「应该…但不想／控制不住」（R5）→ 结构冲突；②「我不配／活该／丧失后走不出来」（R6）→ 哀悼忧郁；③「我怕／我躲／控制不住担心」（R9）→ 焦虑防御。命中则记 `needs_classic_hub=true` 并交 `freud-classic-hub`，不在 Hub 内打分。
3. **二级主题匹配与跨域计数**　输入：复述后的主诉与具体信号 → 输出：候选目标 + `matched_keywords` + `cross_domain_count` + `route_reason`。
   - 按 I 节二级路由表与 [references/freud-hub.md](references/freud-hub.md) 路由记录表匹配：梦/口误→R1、躯体症状→R2、压抑反弹→R3/R4、群体/自恋→R7、强迫重复→R8、文明压力→R10、性格发展→R11、理论全景→R12。
   - `matched_keywords` 摘用户原话片段（禁用「压力/焦虑/关系」等泛词凑数）；`route_reason` 须写 `R{n} + 用户材料对应` 与一句「为什么不是相邻项」。
   - 按「不同主题」计算 `cross_domain_count`：2 个主题给主导 + 关联；3+ 个主题给主导方向并附「可改走 `freud-complete`」选项。
4. **路由判定与可纠正 CHECKPOINT**　输入：候选目标与跨域计数 → 输出：`route_target` + 路由行。
   - 只激活一个目标；classic 命中写 `freud-classic-hub`，跨 3+ 领域仍给一个主方向，不把 `freud-complete` 当逃避选择的默认项。
   - 按 A1 模板输出路由行（含目标、命中原话、R 编号依据、跨域数、纠正口令），`fallback_used=false`。
   - 🔴 **CHECKPOINT**：核对三项——① 是否只给唯一目标；② `route_reason` 是否回指有效 R 编号（R1–R12）且对应原话；③ 历史理论边界是否无诊断标签。缺一项 → 重写路由行。
5. **同回复交接第一步**　输入：目标 skill 的 `SKILL.md` → 输出：目标 skill 第一步问题或初步对照（同回复）。
   - 读取目标 skill，立即执行其第一步（如 `freud-trauma-hysteria` 先核对医学检查，`freud-classic-hub` 先四维打分，`freud-sexuality-development` 先把模式落到最近一次具体事件），不把「请确认路由」当回复结尾。
   - 若目标文件读不到 → 用速查表给 2–3 句框架，记 `fallback_used=true`，提示改走 `freud-complete`。
6. **收口、复核与回退**　输入：用户反馈（同意/纠正/沉默） → 输出：继续 / 重路由 / fallback。
   - 用户说「不对」→ 回第 3 步取次优候选重路由；用户拒绝被分析 → 撤回理论词，停在现象复述与支持。
   - 🔴 **CHECKPOINT**：核对 `route_target / matched_keywords / route_reason / needs_classic_hub / cross_domain_count / fallback_used` 齐全，且未在 Hub 内下诊断、未跳过安全筛查、未空等确认；对照 [references/freud-hub.md](references/freud-hub.md) 复核清单收口。

> **输出纪律**：先给 2–3 句结论速览（一句原话复述 + 路由目标与原因），再给「依据/条件对照（命中原话与跨域数）→ 原书依据（R 编号）→ 边界 → 可打勾行动（目标 skill 第一步与纠正入口）」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 路由偏题被用户否定 | 用户回「不对，不是这个主题」 | 回第 3 步取次优候选重路由并重写命中原话与 R 依据；再不对则给候选表让用户选或转 `freud-complete` |
| 信息过短强行猜主题 | 用户只发「我好累」「我很烦」就直接硬塞 `freud-metapsychology` | 停在第 2 步，只问一句最小澄清（身体/梦/关系/情绪/反复模式），不编造主诉 |
| 危机中照常路由分析 | 用户含自杀/自伤/伤人信号仍输出 R6/R8 理论路由 | 🛑 立刻停止路由与分析，给 **12356**（或 **010-82951332**）、紧急 **110/120** 与陪伴指引 |
| 多子技能并联倾倒 | 命中 3+ 主题时把 5 个子技能全展开讲一遍 | 只激活 1 个主导目标并给第一步，如实写 `cross_domain_count` 并列 `freud-complete` 选项 |
| 现实危险病理化 | 用户正遭霸凌/家暴/劳动压迫却套 R2/R5 当个人神经症 | 优先确认现实安全与支持；属系统性压力转 [`freud-anxiety-civilization`](../freud-anxiety-civilization/SKILL.md)（R10） |
| 越界下诊断或读不到目标 | 写出「你这是忧郁症/癔症」或目标文件缺失却假装读过 | 改为「历史理论读法」，诊断/用药交精神科/心理科；文件缺失则标 `fallback_used=true` 并用速查表兜底 |

**如果 X 失败 → Y**：
- 如果 **缺少主诉信息**（用户话太短或只有泛词）→ 停在第 2 步，只问一个最小澄清问题（身体/梦/关系/情绪/反复模式），不硬猜。
- 如果 **越界请求**（要临床诊断、开药、测谎、法律取证）→ 不路由，明确历史理论边界并转介精神科/心理科或持证专业人员。
- 如果 **路由偏题或用户拒绝分析** → 立即撤回原目标，按第 3 步换次优候选或交候选表自选；拒绝分析则停在现象复述与现实支持。
- 如果 **引文或目标 skill 未命中** → 仅引用本篇 R1–R12 及 [references/freud-hub.md](references/freud-hub.md) 核验条目，绝不编造出处；目标文件缺失则标 `fallback_used=true` 并改走 `freud-complete`。
- 如果 **触发安全红线**（自杀/自伤/伤人/急性医疗/暴力）→ 🛑 STOP，不路由不分析，直接给 **12356** / **010-82951332**、紧急 **110** / **120** 与身边支持指引。

### 边界规则

- 本 Hub **只路由，不分析**；分析由目标子 skill 负责，各子 skill 各有自己的边界与安全规则。
- 一次回复只激活一个目标；`freud-complete` 是「跨领域映射」，不是「把所有理论一次倒完」的许可。
- 所有「神经症／癔症／忧郁」等术语只作历史理论标签；**不作诊断、不作病因判决、不替代医疗**。
- 安全永远优先于路由；急性危机中不做任何分析性解释。
- 路由必须可纠正：展示命中词、依据与替代选项；用户说「不对」立即重路由。
- 不用「弗洛伊德说过」来压人；R 引用只在能支持当前判断的地方出现，不堆砌。

### 自查清单

- [ ] 是否先做了安全筛查？有危机 → 是否停止路由并给 12356/紧急联系方式？
- [ ] 是否先用用户的具体细节复述，而不是先讲理论？
- [ ] 一级判别（classic）是否跑过？命中时是否交给 `freud-classic-hub`？
- [ ] 是否只激活了一个目标？`route_target` 是否属于本包真实存在的 skill？
- [ ] `matched_keywords` 是否来自用户原话，且 `route_reason` 引用了 R1–R12？
- [ ] 跨域数是否按「不同主题」计算？3+ 个时是否给了主方向 + `freud-complete` 选项？
- [ ] 是否输出了可纠正的路由行，并**立即**给出目标 skill 的第一步（未空等确认）？
- [ ] 是否没有在 Hub 里下诊断、贴标签或承诺疗效？

### 🆘 安全兜底

- 出现自杀意念、自伤或伤人意念 → **不分析、不解释**；提供全国心理援助热线 **12356** 或 **010-82951332**；立即前往最近的精神卫生中心或急诊。
- 处于紧急人身危险 → 拨打 **110**；需要急救 → **120**；鼓励联系可信任的人陪伴。
- 涉及用药、诊断、法律责任 → 交精神科/心理科或持证专业人员，本 Hub 不替代。
- 危机情形下不路由；危机稳定后用户若愿意，再另行按主诉提供相关 skill 的资源。

## 📖 练习手册

1. **一句话复述**：拿任意一条笼统提问，先只用用户原话写一句复述，再判断主题；练「先听后判」。
2. **一级判别三连**：给自己最近的三件烦心事各写一行，只标「结构冲突／丧失自责／焦虑回避／都不是」；「都不是」的再标一个扩展主题。
3. **命中词标注**：拿一段真实描述，圈出能作为 `matched_keywords` 的原话（不超过 3 个），并写出对应的 R 编号。
4. **跨域计数**：故意写一段同时涉及 3 个领域的描述，练 `cross_domain_count=3` 时的「主方向 + freud-complete 选项」输出。
5. **反向路由**：给定一个目标 skill（如 `freud-metapsychology`），倒推「什么样的话会路由到这里、什么样的话不该来这里」，检查边界。
6. **不空等确认**：把「路由行 + 第一步问题」合并成一段话写出来；删掉任何「请确认后我再继续」的句式。

## 🚫 反例黑名单（不要做的事）

1. **不要跳过安全筛查**：哪怕问题看起来只是理论或小困扰，出现自杀/自伤/伤人信号都先走安全流程。
2. **不要把多个子 skill 都输出一遍**：一次只激活一个目标；跨域给主方向 + 可改道选项即可。
3. **不要在用户话太短时猜一个主题**：只问一个最小澄清问题，不编造主诉。
4. **不要把「路由确认」当成回复的结尾**：路由行之后必须立即给目标 skill 的第一步，不把用户晾着。
5. **不要在 Hub 里直接做分析或诊断**：Hub 只负责翻译与交接；「神经症」「癔症」等词不作诊断用。
6. **不要用泛词凑命中**：「压力」「关系」「焦虑」单独出现不算命中；必须有具体信号与原话。
7. **不要把现实危险/系统性压迫病理化**：先确认现实安全与现实支持，再考虑弗洛伊德理论；也不要在用户已点名专项时绕路。

## 灰色地带

1. **两个相邻主题都像**（如「越压抑越反弹 + 每次都重蹈覆辙」）：压抑（metapsychology）与强迫重复（death-drive-repetition）本就相邻；按用户篇幅与最想解决的点取主导，明说关联项，不假装只有一个。
2. **「我不够好」既像自恋损伤又像丧失自责**：先看有没有明确的丧失与自我价值塌陷；有丧失、持续自责 → 先走忧郁线；只有标准受挫、被批评崩溃 → 自恋损伤线；分不清 → 交 `freud-classic-hub` 打分或 `freud-complete` 映射。
3. **经典三模型 vs 扩展主题边界模糊**：如「我不配」（像忧郁）又「控制不住自己」（像结构冲突）→ 先按一级判别转 `freud-classic-hub`，由四维打分决定，不在 Hub 提前裁定。
4. **用户拒绝确认或拒绝被分析**：不强行推进；只做现象复述、给完整候选表让其自选，或转 `freud-complete`；拒绝本身是有效反馈。
5. **纯理论好奇 vs 个人深挖**：只想了解概念时不触发个人分析；若中途转入自身困扰，按新信号重新路由。
6. **问题跨体系或涉及未成年人/暴力环境**：跨体系只处理弗洛伊德侧，另一侧交 `cross-system-hub`；未成年人或暴力环境先现实安全与可信任成年人/机构，不单独做深度分析。

**配套参考**：[references/freud-hub.md](references/freud-hub.md)（R 引文源图、路由记录表、复核清单）。
