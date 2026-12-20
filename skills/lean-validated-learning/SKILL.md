---
name: lean-validated-learning
description: 触发词：我们到底进步了没有、忙了半年说不上来学到什么、怎么衡量进展、做了很多但没人用、“价值”和“浪费”分不清、复盘开成表彰会。把“经证实的认知”确立为创业进步的度量单位，用真实客户行为证据替代自说自话的复盘，解决“成功执行了一个导致失败的计划”。
input_schema:
  required: [已投入的努力, 声称的收获, 可用的客户证据]
  optional: [最近的里程碑, 用过的指标, 谁在质疑进展, 时间跨度]
output_schema:
  primary: {这些是否算经证实的认知: string, 价值与浪费的划分: string, 下一步: string}
  secondary: [需要补的证据, 误把什么当成了学习, 边界提示]
---

# 经证实的认知：把“学到了什么”变成可证伪的证据

**来源**：The Lean Startup（Eric Ries），Part One VISION，第3章 Learn｜全表速查与工作纸：[references/lean-validated-learning.md](references/lean-validated-learning.md)｜证据等级：firsthand。R 节 12 条英文句逐字取自 `sources/lean-startup.txt`；未标原文的阈值、样本线与节奏均标“（补充）”。

## 触发条件

**应该触发**：
- “我们忙了半年，上线 12 个功能，团队天天加班；老板问到底证明了什么，我答不上来。”
- “季度复盘开成了表彰会，人人都说学到很多，可用户数没涨。”
- “做了很多功能，用户就是不买账。”
- “怎么才算真的学到了东西，而不是自己安慰自己？”
- “哪些投入是创造价值，哪些只是白忙？”
- “我们的‘学习’能不能算进展或里程碑？”

**不应触发**：
- 问“该不该转向、怎么开转向会” → `lean-pivot-or-persevere`。
- 问“用哪几个指标、怎么建同期群/看板” → `lean-innovation-accounting`。
- 问“该做什么实验、MVP 怎么设计” → `lean-minimum-viable-product`。
- 问“怎么拆批次、发布节奏” → `lean-small-batches`。
- 问“这算不算创业、要不要用创业管理” → `lean-entrepreneurial-management`。
- 要一个“公司是否成功”的终局评价或投资判断 → 本 skill 只给当前证据强度与下一步。

## R：原文锚点

**R1.** "Validated learning is the process of demonstrating empirically that a team has discovered valuable truths about a startup’s present and future business prospects."（第3章 Learn，章首）

**R2.** "Validated learning is not after-the-fact rationalization or a good story designed to hide failure."（第3章 Learn，章首）

**R3.** "It is the principal antidote to the lethal problem of achieving failure: successfully executing a plan that leads nowhere."（第3章 Learn，章首）

**R4.** "I’ve come to believe that learning is the essential unit of progress for startups."（第3章 Learn，VALUE VS. WASTE）

**R5.** "The effort that is not absolutely necessary for learning what customers want can be eliminated."（第3章 Learn，VALUE VS. WASTE）

**R6.** "I call this validated learning because it is always demonstrated by positive improvements in the startup’s core metrics."（第3章 Learn，VALUE VS. WASTE）

**R7.** "As we’ve seen, it’s easy to kid yourself about what you think customers want."（第3章 Learn，VALUE VS. WASTE）

**R8.** "Thus, validated learning is backed up by empirical data collected from real customers."（第3章 Learn，VALUE VS. WASTE）

**R9.** "Lean thinking defines value as providing benefit to the customer; anything else is waste."（第3章 Learn，VALUE VS. WASTE）

**R10.** "But in a startup, who the customer is and what the customer might find valuable are unknown, part of the very uncertainty that is an essential part of the definition of a startup."（第3章 Learn，VALUE VS. WASTE）

**R11.** "Anything we had done during those months that did not contribute to our learning was a form of waste."（第3章 Learn，VALUE VS. WASTE）

**R12.** "What we needed to demonstrate was that our product development efforts were leading us toward massive success without giving in to the temptation to fall back on vanity metrics and “success theater”—the work we do to make ourselves look successful."（第3章 Learn，THE AUDACITY OF ZERO）

## I：核心解释

1. **“学习”被当成失败遮羞布**：书里说，学习常是执行失败时最老的借口；不能拿去银行、不能花、不能给客户（第3章章首）。所以它必须被改造成可检验的东西——经证实的认知。
2. **定义**：经证实的认知，是用实证证明团队发现了关于公司当下与未来前景的有价值事实（R1）；它不是事后合理化或掩盖失败的好故事（R2）；是对“成功执行了一个通向无处的计划”这一致命问题的解药（R3）。
3. **不是所有“知道了一点什么”都算**：它要由核心指标的正向改善来证明（R6），并由从真实客户收集的实证数据支撑（R8）；人很容易骗自己（R7），也容易学到完全无关的东西。判断时要同时问：这关乎价值/增长吗？如果它是错的，我会看到什么？客户是“做了”还是只是“说了”？
4. **努力的必要性检验**：对学习客户想要什么不是绝对必要的工作可以去掉（R5）。这不是说探索都浪费，而是每项投入都要能回答“它促成了哪条经证实的认知，或哪条待验证假设”。
5. **价值与浪费在创业里要重定义**：精益把价值定义为给客户带来好处，其余是浪费（R9）；但创业里“谁是客户、什么对他有价值”本身是未知的（R10），所以真正进步是学到“什么创造客户价值”；对学习没贡献的工作就是某种浪费（R11）。
6. **成功剧场与“零的胆量”**：零收入、零用户时反而更容易激发想象、拿到资源；小数字会招来“能不能做大”的追问，于是产生“拖到确定成功才拿数据”的残酷激励（第3章 THE AUDACITY OF ZERO）。书的应对是展示产品开发正通向巨大成功，而不退回虚荣指标与成功剧场（R12）。
7. **输出是证据等级，不是终局判决**：本 skill 评的是“这条收获有没有被客户行为证实”、把努力划分为已证实学习/可更早更省的浪费/未贡献学习的浪费，再转成 1–3 条下一轮可证伪假设。它不替用户判断“公司是否成功”。

## A1：来源应用 — 书里的具体做法

- **IMVU 的早期教训**：团队给自己 6 个月（180 天）期限，做了一个要兼容多个即时通讯网络、跨多种电脑的 IM 插件，好让产品在既有网络里病毒式传播。发布后“什么都没发生”——用户连下载都不下载。第一个月定了 300 美元收入目标，勉强靠亲友凑到；后来目标加到 350、400 美元，越来越难。产品每天都在改进，客户行为却没变；他们从客户的行动与不行动里学到真相，而不是从焦点小组（第3章 VALIDATED LEARNING AT IMVU）。
- **价值 vs 浪费的回头账**：作者回看：那段时间真正进步的是学到了“什么为客户创造价值”；凡是当时没有促成这种学习的工作，都是一种浪费（R11）。判断办法是问：“同样的事，能不能更早、更省地学到？”（第3章 VALUE VS. WASTE）。
- **“零的胆量”**：零收入、零客户、零 traction 时更容易融资或拿到资源，因为还想象得出爆发；少量数字反而招致“能不能做大”的追问，于是有人主张把产品撤出市场、退回隐身模式。作者认为这种激励会推迟拿数据、增加浪费；经证实的认知是对它的缓解（第3章 THE AUDACITY OF ZERO）。
- **跨行业适用**：这套以学习为进步单位的判断不限于互联网创业（第3章 LESSONS BEYOND IMVU）。

## A2：典型触发场景

- 每周进度汇报全是“完成度 80%”“上线 12 个功能”，没有客户行为变化。
- 老板或投资人问“这个季度到底证明了什么”，答不上来。
- 功能上线后没人用，之前的优化全部落空。
- 复盘会上把“我们学会了团队协作”“至少我们努力过”当成绩。
- 想砍掉一批“看起来在忙”的工作，却说不清依据。
- 团队只拿问卷、访谈、焦点小组当“用户说满意”的证据。

## E：执行步骤

**先复述再分析**：开头用用户给的投入（时间、人数、功能数）与他那句“学到了什么”复述处境，不先背定义；一次最多问 1 个必要问题。证据账本模板见 [references/lean-validated-learning.md](references/lean-validated-learning.md)。

1. **摊开“声称的收获”与全部投入，拆开内部活动与客户触点**　输入：`已投入的努力`、`声称的收获`、成果清单 → 输出：`claim_inventory`（每条声称对应的投入、属于内部活动还是真实客户行为、原始凭证位置）。
   - 依据 R1–R4，没有客户行为触点的内部交付先标“尚未验证”；无记录时用 changelog/工单回填并由用户确认。
   - 🔴 **CHECKPOINT**：声称清单、周期与投入是否已获用户确认无漏项？确认前不进入证据定级。

2. **逐条做 A/B/C 证据定级与证伪检验**　输入：`claim_inventory`、`可用的客户证据` → 输出：`evidence_grades`（A 行为证据 / B 意见证据 / C 无证据 + “如果为假会看到什么”证伪答案 + 关乎哪条价值/增长假设）。
   - 依据 R6–R8，只有真实客户行为且推动核心指标改善（R6、R8）并达样本/时间窗（默认 ≥ 30 且 ≥ 2 时间点，补充）才升 A 级；问卷/访谈一律停在 B 级；样本不足标“方向性信号”。
   - 🔴 **CHECKPOINT**：所有标为“经证实”的条目是否 100% 属于 A 级行为证据？用户坚持把 B/C 叫“经证实”时保留真实等级并写明升级所需证据。

3. **划分价值与浪费，并做“更早更省”复盘**　输入：`evidence_grades`、本周期全部投入 → 输出：`waste_ledger`（三类：① 促成 A 级核心认知；② 可更早更省学到的浪费；③ 未贡献学习的浪费 + 若重来的最小测试与估算节省）。
   - 依据 R5、R9–R11，非绝对必要于“学习客户要什么”的努力皆为浪费；注意确认“某条路不通”的 A 级证伪同样是有价值的认知。
   - 🛑 **STOP**：用户看到浪费比例后要求据此裁员、关停或追责个人 → 停止把账本用作人事处分清单，说明这是资源重分配工具，人事/资金处置交专业负责人。

4. **把缺口与被证伪项转成 1–3 条下一轮可证伪假设**　输入：`evidence_grades`、`waste_ledger` → 输出：`next_hypotheses`（≤ 3 条假设，每条含客户群、可观察行为、指标阈值、期限、负责人与最小测试形态）。
   - 超过 3 条按“不确定最高 + 测试最便宜”截断；若证据已足以判去留，路由 `lean-pivot-or-persevere`。

5. **建立持续更新的证据账本并锁定复查日**　输入：前四步输出、现有核心指标基线 → 输出：`learning_ledger`（声称/假设、等级、行为指标、基线、目标、来源链接）+ 复查日（默认 2–4 周）。
   - 依据 R12，杜绝成功剧场与虚荣指标；无基线先转 `lean-innovation-accounting`。
   - 🔴 **CHECKPOINT**：每条核心学习是否均已绑定下一轮验证实验或明确弃用？只归档不改下一轮计划即退回补动作。

**一步工作纸与可行动指标（默认起点，补充）**

```text
周期：__ 至 __｜投入：__ 人日 / __ 元 / __ 个功能
声称收获：__｜证据等级：A 行为(__) / B 意见(__) / C 无证据
证伪检验：如果为假会看到 __；实际看到 __｜关乎假设：价值 / 增长 / 引擎
价值-浪费分类（R9–R11）：已证实学习 / 可更早更省浪费 / 未贡献学习浪费
若重来最小测试：__（预计省 __ 天 / __ 元）
下一轮 1–3 条假设：__（指标 __；阈值 __；期限 __）｜复查日：__
```

| 指标 | 算法 | 默认阈值 / 判读 | 越线动作 |
|---|---|---|---|
| 经证实认知数 | A 级且关乎核心假设条目数 / 周期 | ≥ 1（R6、R8）；0 → 不宣称进步 | 回步骤 2/4 排 1 个行为验证 |
| 证据等级纯净度 | 标“经证实”条目中 A 级占比 | 必须 100%（R2、R7） | B/C 级立即降级重贴标签 |
| 样本与时间窗 | 每同期群可判定用户数与时间点数 | 默认 ≥ 30 且 ≥ 2 时间点 | 不足标“方向性信号” |
| 学习→验证转化率 | 转为下轮实验的核心学习 ÷ 宣称核心学习 | 目标 100% | 未转化即故事会，补实验 |

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 把忙碌与功能数当学习 | “加班半年上线 12 个功能，一定有进步” | 按 R4–R8 拆开内部活动与客户行为，无行为证据不称经证实 |
| 事后合理化/成功剧场 | “虽然没涨但我们学到很多”，只挑漂亮故事 | 按 R2、R12 用证伪问句核验，写不出“若为假会看到什么”则标未验证 |
| 拿问卷/访谈意见充当证实 | “焦点小组说很满意，说明需求成立” | 定为 B 级意见证据，转 `lean-minimum-viable-product` 做行为测试 |
| 没增长就判“半年全白忙” | 把经营结果与认知混为一谈 | 核查 A 级证伪型学习（确认某渠道/需求无效），去留交 `lean-pivot-or-persevere` |
| 拿浪费账本去追责或裁人 | “一半是浪费，那把谁开了” | 停止人事处分，明确账本仅用于下轮资源重配，人事交 HR/管理层 |
| 复盘完直接归档不改行动 | 写完漂亮账本却不改下一轮排期 | 强制每条核心学习落到下一轮 1–3 条可证伪假设或明确弃用 |

**如果 X 失败 → Y**：
- **如果用户只提供模糊投入或缺少客户行为凭证** → 先用 changelog/工单回填声称清单并标“待核实”，不急着定级或判浪费。
- **如果用户索要“公司行不行”的终局评价或投资/裁员/关停裁决** → 停在当前证据强度与下一步，明确不做终局预测与人事/财务处置，交专业负责人。
- **如果问题实际属于转向决策、同期群指标看板、MVP 搭建或批次拆小** → 路由 `lean-pivot-or-persevere`、`lean-innovation-accounting`、`lean-minimum-viable-product` 或 `lean-small-batches`。
- **如果引文或书中 IMVU 案例核验未命中** → 回查 `sources/lean-startup.txt` 与 [references/lean-validated-learning.md](references/lean-validated-learning.md)，删改未核内容。
- **如果复盘引发团队严重情绪危机、持续低落或劳动纠纷风险** → 立即触发安全分流，优先处理人员关怀或交专业 HR/法务流程，暂停追责式盘点。

**边界规则**：
1. 本 skill 负责判定“是否算经证实的认知”、划分价值/浪费并转出下一轮假设，不替用户判断公司终局成败。
2. 取数看板见 `lean-innovation-accounting`，MVP 见 `lean-minimum-viable-product`，转向见 `lean-pivot-or-persevere`。
3. 不提供投资、法律、财务或人事处置意见；不承诺“学得多就必然成功”。

**自查清单**：
- [ ] 已将内部活动（加班、功能数）与真实客户行为彻底拆开（R6、R8）？
- [ ] 所有标为“经证实”的条目均为 A 级行为证据且通过证伪问句（R1–R2）？
- [ ] 已做“更早更省”浪费盘点，且保留了有价值的 A 级证伪认知（R5、R9–R11）？
- [ ] 已将缺口转化为 1–3 条带阈值和期限的下一轮假设，避开“零的胆量”拖延（R12）？
- [ ] 守住不借盘点做裁员/关停/终局裁决的边界？

## 📖 练习手册

1. **证据分级（20 分钟）**：拿出上季度 5–10 条成果逐条标 A/B/C，并写“若为假会看到什么”，统计真正 A 级条数。
2. **“更早更省”重做（15 分钟）**：挑 1 个已上线功能，设计只花 1/5 成本就能拿到同等认知的最小测试，估算省下的时间与资金。
3. **“零的胆量”自查（10 分钟）**：列出正在推迟采集的数据或不敢跑的测试，给每项写死最晚测量日（R12）。
4. **假说改写（10 分钟）**：把“我们学到客户喜欢 X”改写成“我们相信 __ 客户会在 __ 前出现 __ 行为达 __ 阈值，否则 __”。

## 🚫 反例黑名单（不要做的事）

1. **把活动量与功能上线数等同于进步**：内部产出不等于客户价值（R4–R8），必须逐条要客户行为证据。
2. **拿“客户说满意”当经证实的认知**：口头评价仅属 B 级意见，必须设计行为测试验证。
3. **用“失败没关系、重要的是过程”自我安慰**：违背 R2 非事后合理化，必须改写成可证伪命题并下轮验证。
4. **用漂亮复盘故事替代可核对的证据账本**：好故事容易掩盖失败（R2），必须附原始行为数据与来源链接。
5. **把毛指标或与核心假设无关的数据当经证实**：违背 R6、R8，必须绑定核心价值/增长假设与可行动指标。
6. **因“用户数没涨”就否定全部证伪型学习**：A 级证伪同样避免更大浪费，须区分认知证据与经营去留。
7. **借“等做完再测”推迟拿数据（零的胆量）或自认为学到了就够**：R7、R12 警示人最易自欺，必须设最晚测量日并用真实客户数据核验。

## 灰色地带

- **早期客户极少（如 5 位客户全付费）**：属强方向性信号但样本小，标“方向性”并写下批复制标准（如下批 20 人达 __%）。
- **探索性研究暂未连回核心指标**：允许有限预算与期限并标“探索性”，到期须连回价值/增长假设，否则按浪费处理。
- **团队士气与协作收获**：属真实组织收益，但不属关于客户/生意的经证实认知，单列记录不进主进度账本。
- **长销售周期与收入滞后**：可用先行行为（付费试点、采购里程碑、高频使用）作证据，并标明与最终营收的距离。
- **用户数未涨但拿到 A 级证伪**：确认“客户不需要 X/某渠道无效”是有价值认知，下一步交 `lean-pivot-or-persevere`。
- **内部流程/工具改进学习**：归入运营账本，不拿来替代客户侧的产品进步。
