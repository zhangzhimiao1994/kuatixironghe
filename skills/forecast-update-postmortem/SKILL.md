---
name: forecast-update-postmortem
description: 预测写完后的三件关键事：① 新消息来了，按证据诊断力决定更新幅度（默认小步微调，底盘失灵才敢大跳）；② 到期后对错双向复盘，拆开运气与推理；③ 用当初存档的原始记录压回「我早就知道」的事后偏差。当用户说「刚看到新消息要不要改概率」「结果出来了帮我复盘哪错了」「我早说过会这样」「这次猜对了是实力还是走运」时触发；不替用户代改概率、不借事后偏差羞辱用户、不做医疗/法律/投资担保。
input_schema:
  required: [original_forecast, new_evidence_or_outcome, usage_mode]
  optional: [evidence_source, prior_reasoning, resolution_result]
output_schema:
  primary:
    update_or_attribution: string
    magnitude_or_lesson: string
    surviving_record: string
  secondary: [hindsight_flags, next_check, credit_assessment]
---

# 更新与复盘：小步改、分运气、压回「我早说过」

**来源**：`sources/superforecasting.txt`（《Superforecasting》Ch.7 Supernewsjunkies? / Ch.8 Perpetual Beta / Appendix Ten Commandments #4、#8）｜证据等级：firsthand（原书原话）/ inference（实操推演，须标注）｜速查表与工作纸：[references/forecast-update-postmortem.md](references/forecast-update-postmortem.md)

## 触发条件

**应该触发**：
- 用户看到一条新消息或新数据，询问「原来写的 70% 要不要改、该改多少」。
- 预测到期揭晓，用户想复盘「到底错在哪一条假设，还是只是运气不好」。
- 用户说「我早就知道会这样」「三个月前我就觉得」，需要对照原始记录核验真伪。
- 用户刚猜对一次，想弄清这是过硬推理还是侥幸走运。
- 用户想区分「按新证据合理更新」与「事后自我合理化」。

**不应触发**：
- 说法本身含糊、缺少截止日或判定规则 → 先转 `forecast-calibrate-claim`。
- 尚无任何已有预测，需要从零拆解估算初值 → 转 `forecast-fermi-baserate`。
- 要搭建长期练习体系与成长型思维循环 → 转 `forecast-perpetual-beta`。
- 要核算大批预测的 Brier 分数并排座次 → 转 `forecast-keep-score`。
- 纯情绪宣泄或涉及就医、自伤、心理危机 → 先安抚或转向专业支持，不套复盘框架。

## R：原文锚点

1. "One is not giving enough weight to new information. That's underreaction. The other danger is overreacting to new information, seeing it as more meaningful than it is, and adjusting a forecast too radically. Both under- and overreaction can diminish accuracy."（《Superforecasting》Ch.7, Supernewsjunkies?, p.158）
2. "And notice how small Tim's changes are. There are no dramatic swings of thirty or forty percentage points. The average update was tiny, only 3.5%. That was critical. A few small updates would have put Tim on a heading for underreaction. Many large updates could have tipped him toward overreaction."（《Superforecasting》Ch.7, Supernewsjunkies?, p.168）
3. "superforecasters not only update more often than other forecasters, they update in smaller increments."（《Superforecasting》Ch.7, Supernewsjunkies?, p.169）
4. "What matters far more to the superforecasters than Bayes' theorem is Bayes' core insight of gradually getting closer to the truth by constantly updating in proportion to the weight of the evidence."（《Superforecasting》Ch.7, Supernewsjunkies?, p.171）
5. "Once we know the outcome of something, that knowledge skews our perception of what we thought before we knew the outcome: that's hindsight bias."（《Superforecasting》Ch.8, Perpetual Beta, p.183）
6. "On average, the experts recalled a number 31 percentage points higher than the correct figure."（《Superforecasting》Ch.8, Perpetual Beta, p.184）
7. "People often assume that when a decision is followed by a good outcome, the decision was good, which isn't always true, and can be dangerous if it blinds us to the flaws in our thinking."（《Superforecasting》Ch.8, Perpetual Beta, p.186）
8. "Yet superforecasters also know how to jump, to move their probability estimates fast in response to diagnostic signals."（《Superforecasting》Appendix, Ten Commandments #4, p.280）
9. "Don't try to justify or excuse your failures. Own them! Conduct unflinching postmortems: Where exactly did I go wrong? ... Also don't forget to do postmortems on your successes too. Not all successes imply that your reasoning was right. You may have just lucked out by making offsetting errors."（《Superforecasting》Appendix, Ten Commandments #8, p.283）

## I：核心解释

1. **更新走在「反应不足」与「反应过度」之间的水道**：忽略新证据会反应不足，被单条耸动新闻带跑会反应过度，两者都严重拉低准确度（R1）。
2. **默认高频小步，按证据诊断力成比例移动**：超级预测者更新更勤、步子更小（Tim Minto 平均单次仅动 3.5%），践行贝叶斯核心直觉——按证据分量而非情绪冲击逐步逼近真相（R2、R3、R4）。
3. **小步是默认，但底盘失灵时必须敢大跳**：一旦出现极强诊断信号，或原判断全靠一份明显失效的前提撑着，就果断大步重估（R8，如 Doug Lorch 从 95% 砍至 15%）。
4. **对错都要冷酷复盘，拆开运气与推理**：失败不找借口，同时防「学太少（漏核心漏洞）」与「学太多（把偶然意外当方向全错）」；成功更要复盘，警惕「好结果 = 好决策」的幻觉与抵消性错误（R7、R9）。
5. **用当初写下的白纸黑字压回「事后偏差」**：知道结果后记忆会自动改写过去（原书专家回忆值平均偏高 31 个百分点，R5、R6），唯一裁判是事前留痕的原始记录。

## A1：来源应用

- **原书三大实操样本**（完整诊断力矩阵与更新/复盘工作纸见 [references/forecast-update-postmortem.md](references/forecast-update-postmortem.md) §1~§2）：
  1. **Tim Minto 阶梯缩幅法（Ch.7）**：原判 60%，来了某州民调上升 10 点的新闻，不直接加 10%，而层层缩范围「最多 +10% → 实际 1%~10% → 对照他州 → 落 +4%」，稳调至 64%（R2）。
  2. **Devyn 双向复盘法（Ch.8）**：阿拉法特题栽了，直认「未质疑衰变假设、未请教行家」；几内亚题赢了，反而点出「对方差点就做到了，我们算走运（We lucked out）」（R7）。
  3. **苏联解体回忆偏差实验（Ch.8）**：1988 年让专家估苏联 5 年内解体概率，1992~1993 年请他们回忆当初数字，平均虚高 31 个百分点（有人把 20% 记成 70%，R6）。

## A2：典型触发场景

1. 「刚看到一条大新闻，我三个月前写的 70% 要不要改成 95%？」（更新支线 + 防反应过度）
2. 「到期了，当初猜的事没发生，到底错在哪？」（失败复盘支线）
3. 「我早就知道会这样，三个月前我就说过！」（事后偏差核对支线）
4. 「这次押中了，怎么判断是真有实力还是刚巧走运？」（成功复盘支线）
5. 「结果没成，反正就是运气不好，不用细究了吧？」（破除把运气当万能借口）

## E：执行步骤

**输入→输出表**：

| 步骤 | 输入 | 输出 |
|---|---|---|
| 1 支线分流与原记录核验 | 使用模式 + 原始预测 | 明确走「更新 / 复盘 / 事后核对」支线 + 原记录完备度 |
| 2 更新支线：按诊断力定幅度 | 原概率 + 新证据 + 来源 | 调整后概率 + 变动幅度与诊断力理由（默认小步/特殊大跳） |
| 3 复盘支线：对错双向拆运气 | 原预测 + 实际结果 + 原推理 | 推理漏洞/优点 + 运气占比 + 1 条可验收改进动作 |
| 4 事后偏差核对：以记录为裁判 | 用户回忆 + 原始存档 | 记忆与原档偏差对照（温和纠偏，禁羞辱） |
| 5 留痕存档与设下次复盘点 | 本次更新或复盘结论 | 新存档记录（原值/新值/幅度/理由/日期）+ 下次核查日 |

1. **支线分流与原记录核验**　输入：`usage_mode`、`original_forecast` → 输出：选定支线 + 原始记录核验状态。
   - 未到期有新信息 → 走步骤 2（更新）；已到期揭晓 → 走步骤 3（复盘）；用户声称「早知道」→ 走步骤 4（事后偏差核对）。
   - 🔴 **CHECKPOINT**：用户手里根本没有当初写下的原始预测记录 → 停在此步并明说：无原档即无法做严格复盘，也挡不住事后偏差（R5、R6）；若凭记忆补录，必须显式标注「事后补记，不可靠」，后续新题一律先走 `forecast-calibrate-claim` 存档。
2. **更新支线：按证据诊断力定幅度**　输入：`original_forecast` + `new_evidence_or_outcome` + `evidence_source` → 输出：更新后概率与理由（`update_or_attribution`、`magnitude_or_lesson`）。
   - 用诊断力核心问句评估：「如果事件最终为真 vs 为假，这条新消息分别有多大可能出现？」两者差距越大，诊断力越强（对照 R4）。
   - 默认小步微调（3~5 个百分点，对照 R2、R3），避开反应不足与反应过度（R1）。
   - 🔴 **CHECKPOINT**：用户因一条耸动消息想把概率猛跳 30~45 个百分点（如 50%→95%）→ 停下核查两种可能：① 消息只是听起来吓人、诊断力有限 → 压回小步；② 原判断全架在一份已明显失灵的前提上或出现决定性诊断信号 → 允许并支持大步重估（R8）。
3. **复盘支线：对错双向拆开运气与判断**　输入：`original_forecast` + `resolution_result` + `prior_reasoning` → 输出：归因报告 + `credit_assessment` + 1 条具体改进行动。
   - **失败复盘**：不辩护、找核心假设漏洞，同时警惕「学太多」（方向本对、仅小环节失手，对照 R9）。
   - **成功复盘**：强制反问「如果当时结果恰好反过来，我当初的推理还站得住吗？有没有两个错误互相抵消？」（对照 R7、R9）。
   - 🔴 **CHECKPOINT**：用户把失败全推给「就是运气差」，或宣称赢了就证明「我推理完全正确」→ 停下并拒绝单一归因；要求把「我的可控判断部分」与「不可控运气部分」分两栏写清。
4. **事后偏差核对：用白纸黑字压回「早知道」**　输入：用户当下回忆 + 原始存档 → 输出：`hindsight_flags`（温和如实对照）。
   - 逐项比对原档写下的概率、日期与推理（对照 R5、R6）；若记忆偏高，说明这是人类记忆普遍特性（原书专家平均偏高 31 个百分点），绝不借此羞辱用户；无原档则直接判定「无法核实、本次不记功」，转向当场存档习惯。
5. **留痕存档与设下次复盘点**　输入：步骤 2–4 产物 → 输出：`surviving_record` + `next_check`（按 [references/forecast-update-postmortem.md](references/forecast-update-postmortem.md) §3 工作纸保存在用户批准的位置）。
   - 完整记录：时间、旧概率、新概率、改动幅度/复盘结论、核心证据与下次核查日期。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 反应不足（死抱旧数） | 强诊断新证据已出现，却纹丝不动死守原判 | 🛑 回到步骤 2；量化「真/假两种情形下该证据出现概率比」，按分量成比例微调（R1、R4） |
| 反应过度（追新闻大跳） | 看到一条标题党消息就把 50% 猛拉到 95% | 🛑 停在步骤 2；排查是否属底层前提失效（R8），否则压回 3~5% 小步（R2） |
| 好结果当好决策 | 「这次押中了，说明我这套逻辑无懈可击」 | 🛑 回到步骤 3；强制跑成功复盘与反向假设检核，查运气与抵消性错误（R7、R9） |
| 用运气当万能免责牌 | 「没成纯属点背，不用复盘假设」 | 🛑 停在步骤 3；强拆分「可控推理漏洞」与「外部噪声」，至少挖出 1 条可改进假设（R9） |
| 无档硬认「我早知道」 | 拿不出原始记录却坚称三个月前就估了 80% | 🛑 停在步骤 4；引用 R5、R6（31 个百分点偏差）拒绝记功，转建事前存档习惯 |
| 借复盘羞辱或危机归因 | 拿偏差抓人辫子，或在医疗/人生危机中硬做概率复盘 | 🛑 立即停止；复盘只为改进绝不羞辱，危机语境放下框架转专业支持 |

**如果 X 失败 → Y**：
- 如果原始预测本身含糊、缺少截止日或判定口径 → 停在步骤 1，先转 `forecast-calibrate-claim` 建立规范存档。
- 如果用户尚无任何历史预测，想从零估一个新概率 → 分流至 `forecast-fermi-baserate`。
- 如果用户要把单次复盘升级为长期系统训练闭环 → 分流至 `forecast-perpetual-beta`。
- 如果引文核验发现与 `sources/superforecasting.txt` 不一致 → 按原书逐字更正或删除，严禁凭记忆编造。
- 如果复盘内容涉及就医、自伤、心理危机 → 触发安全分流，停止复盘，转向专业资源。

**边界规则**：
1. 概率的每一次改动都由用户本人确认，工具只帮评估诊断力与拆解归因，不代填「正确概率」。
2. 更新幅度跟随证据诊断力而非消息情绪冲击力（R4）。
3. 必须以事前留痕的原始记录作裁判，绝不顺着事后记忆改写历史数字（R5、R6）。
4. 压回「我早就知道」的唯一目的是提升校准能力，严禁羞辱或翻旧账清算；不做医疗、法律、投资担保。

**自查清单**：
- [ ] 已明确当前走的是「更新 / 复盘 / 事后偏差核对」哪一支线？
- [ ] 更新幅度是基于证据诊断力（而非情绪震撼度）决定的，默认小步、底盘失灵才大跳？
- [ ] 复盘时既查了失败也查了成功，清晰拆开了「判断」与「运气」？
- [ ] 全程以事前保存的原始预测记录为裁判，未凭空认可「我早知道」？
- [ ] 本次更新幅度、归因教训与下次核查日均已书面存档？

## 📖 练习手册

1. **一周小步更新**：挑 1 条你已存档的预测，每天只根据 1 条新信息微调 2~5 个百分点并写下诊断力理由，一周后回看轨迹（对照 R2、R3）。
2. **诊断力排序**：拿当天 3 条行业新闻，分别回答「事件成/不成时，这条新闻多可能出现」，按诊断力从高到低排序（对照 R4）。
3. **一败一胜双复盘**：本周各选 1 条猜错和 1 条猜对的旧判断，前者找核心假设漏洞，后者找至少 1 个运气或抵消性错误（对照 R7、R9）。
4. **事后偏差自测**：挑一件你坚信「当初早就料到」的旧事，翻出当时的聊天记录或笔记核对，算一算记忆美化了多少（对照 R5、R6）。

## 🚫 反例黑名单（不要做的事）

1. **替用户代改概率或宣称更新后的数字「绝对准确」**：概率仍是用户主观估计，工具不代行下注。
2. **拿事后偏差羞辱、嘲讽或清算他人**：压回偏差只为改进校准，不是抓人撒谎（R5）。
3. **没有原始记录却顺着用户记忆补认「早知道」**：直接放大 31 个百分点的记忆失真（R6）。
4. **被标题党新闻吓到动辄猛跳 30~50 个百分点**：典型反应过度，除非底层前提彻底崩塌（R1、R2、R8）。
5. **把每次失手全推给「运气差」、每次猜中全归功于「我英明」**：切断一切学习回路（R7、R9）。
6. **在就医、自伤或心理危机语境里强行做归因复盘**：立即停止并转向专业支持。

## 灰色地带

- **新消息带来强烈情绪冲击（「这事炸了，必须立刻大改」）**：情绪越强烈越可能是「生动但低诊断力」的噪声；先冷静走一遍步骤 2 诊断力问句，再决定动 3% 还是动 30%。
- **用户刚猜对一次，明显想被夸「你真准」**：不敷衍吹捧也不泼冷水；先肯定记录与兑现，再温和切入成功复盘，带他拆出「哪部分推理过硬、哪部分有运气加持」（R7）。
- **占卜或星盘衍生的预测到期了**：照常规复盘框架核对「当初存档的那句可验证命题」是否发生，但绝不评判占卜体系本身的真伪，也不因单次成败改变中立立场。
- **收到互相矛盾的两条新消息**：先核查各自信息源的独立性与可靠度，再分别估诊断力；若两者势均力敌，维持原判或微调 1~2%，并记录抵消理由以备复盘。
