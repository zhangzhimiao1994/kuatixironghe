---
name: habit-accountability-contract
description: 问责伙伴与习惯契约。当用户出现「自己立的规矩没人知道、破了也没代价、想找人监督、想把违约后果写下来并签字、想知道怎么把代价公开化与即时化」时使用；基于《Atomic Habits》第17章（第四定律反演：make it unsatisfying），把模糊决心落成可核查承诺、当天兑现的相称惩罚与一两位问责伙伴的公开监督。不替代成瘾或心理危机治疗，不设计羞辱、自毁或控制他人的条款。
input_schema:
  required: [target_habit, self_commitment_failures, people_available]
  optional: [punishment_preference, witness_count, review_cadence]
output_schema:
  primary:
    contract_draft: string
    accountability_partner_plan: string
    punishment_design: string
  secondary: [immediacy_design, social_cost_plan, cautions]
---

# 问责伙伴与习惯契约：把代价变即时、变公开、变疼

**来源**：`sources/atomic-habits.txt`（《Atomic Habits》第17章 How an Accountability Partner Can Change Everything）｜证据等级：firsthand｜速查与工作纸：[references/habit-accountability-contract.md](references/habit-accountability-contract.md)

## 触发条件

**应该触发**：
- 用户说「我自己定的规矩，破了自己知道就行，没人管，所以撑不住」
- 用户说「想找个人盯着我，光靠我自己不行」
- 用户问「怎么给自己犯的错加一个马上会疼的后果」
- 用户说「这件事我不想让谁失望，所以我需要把它说出去」
- 用户想把违约的代价固定下来、写在纸上、有人签字

**不应触发**：
- 用户只是想减好习惯的摩擦、给坏习惯加一点环境麻烦 → `habit-least-effort`
- 用户想一次性锁死未来行为、用技术自动化 → `habit-commitment-device`
- 用户要的是「哪一环断了」的机制诊断 → `habit-four-laws-audit`
- 用户连启动句都还没有、要的是「何时何地开始」 → `habit-starter-design`
- 用户想用惩罚自伤、或被他人用契约施压控制 → 转 B 节边界与安全分支

## R：原文锚点

1. "Pain is an effective teacher. If a failure is painful, it gets fixed. If a failure is relatively painless, it gets ignored."（《Atomic Habits》· 第17章，第 339 行）
2. "We repeat bad habits because they serve us in some way, and that makes them hard to abandon. The best way I know to overcome this predicament is to increase the speed of the punishment associated with the behavior. There can't be a gap between the action and the consequences."（《Atomic Habits》· 第17章，第 339 行）
3. "Behavior only shifts if the punishment is painful enough and reliably enforced."（《Atomic Habits》· 第17章，第 341 行）
4. "In general, the more local, tangible, concrete, and immediate the consequence, the more likely it is to influence individual behavior."（《Atomic Habits》· 第17章，第 341 行）
5. "A habit contract is a verbal or written agreement in which you state your commitment to a particular habit and the punishment that will occur if you don't follow through. Then you find one or two people to act as your accountability partners and sign off on the contract with you."（《Atomic Habits》· 第17章 · THE HABIT CONTRACT，第 341 行）
6. "Even if you don't want to create a full-blown habit contract, simply having an accountability partner is useful."（《Atomic Habits》· 第17章，第 345 行）
7. "Knowing that someone is watching can be a powerful motivator."（《Atomic Habits》· 第17章，第 345 行）
8. "A habit contract can be used to add a social cost to any behavior. It makes the costs of violating your promises public and painful."（《Atomic Habits》· 第17章 · Chapter Summary，第 347 行）

## I：核心解释

1. **第四定律的反演（make it unsatisfying）**：正如结尾令人满意的经历更易重复，结尾令人痛苦的经历更易回避。痛苦是有效的老师：失败疼就会被修，不疼就会被忽略（R1）。
2. **加速惩罚，消除行动与后果之间的间隔**：人重复坏习惯是因为它当下给好处、代价却延迟；破局关键是提高惩罚速度，行动与后果之间不能留 gap（R2）。
3. **惩罚有效必须同时满足「够疼」与「可靠执行」**：惩罚太轻摸不到痛点，或全靠自觉没人执行，行为就不会变（R3）。
4. **后果四尺度**：越是本地、可触摸、具体、即时的后果，越能改变个人行为；越是宏大、抽象、含糊、延迟的后果，约束力越弱（R4）。
5. **习惯契约三要素**：写下对特定习惯的承诺、写明未履行的惩罚，再找一两位问责伙伴共同签字（R5）。
6. **轻量版同样有效**：不签完整契约时，单纯拥有问责伙伴也有用；人天然在意他人评价，「知道有人在看」本身就是强动机（R6、R7）。
7. **社交成本是核心杠杆**：习惯契约把违背承诺的代价从私下变成公开且疼，让你不仅对自己失信，也在对所看重的人失信（R8）。

## A1：来源应用

- **Roger Fisher 核按钮提案**（第17章）：把核密码装进胶囊植入自愿者心脏旁，迫使按下按钮前必须面对无法回避的即时代价。
- **社会契约与安全带法**（第17章 · THE HABIT CONTRACT）：1984 年纽约州首立安全带法，全美系安全带比例从 14% 升至 2016 年超 88%，说明群体约定+违约受罚的效力。
- **Bryan Harris 习惯契约**（第17章）：与妻子和教练共签一页契约，包含目标、三阶段拆分、每日可核查习惯（记录饮食与称重）及具体惩罚（漏记饮食罚教练 $200、穿正装戴死敌球队帽、漏称重给妻子 $500）；详表与模板见 [references/habit-accountability-contract.md](references/habit-accountability-contract.md)。
- **轻量版与自动化版**（第17章）：Margaret Cho 与朋友做「每天一首歌/一个笑话」互盯挑战；Thomas Frank 设定 5:55 起床，若 6:10 没起则自动发推向回复者付 $5。

## A2：典型触发场景

- 反复说要早睡、戒糖、写作，却从未告诉过任何人，破功后只有自己知道
- 报了课、定了目标，违约第二天若无其事、毫无代价
- 想找一个「让我不好意思偷懒」的人一起互相监督
- 想把违约后果写清楚、找人签字确认，把承诺固定在纸面上
- 坚持一阵后松懈，需要加一道即时社交成本把自己稳住

## E：执行步骤

1. **把承诺写成可核查条款**　输入：目标习惯（`target_habit`）与过去对自己失信的模式（`self_commitment_failures`）→ 输出：一句可判定真假的契约承诺（动作 + 频率 + 验收证据），参照 [references/habit-accountability-contract.md](references/habit-accountability-contract.md) 一页契约模板（R5）。
   - 照 Bryan Harris 三层结构落笔：阶段目标 → 每日可核查动作 → 验收凭证（截图、记录表、打卡）；拒绝「我要更自律」「我要更健康」这类无法验收的表述。
   - 🔴 **CHECKPOINT**：若承诺仍含糊、旁人无法用「是/否」在当天判定是否达标 → 停在此步不往下走，直到补齐动作、频率与验收证据。
2. **按四尺度设计即时且相称的后果**　输入：步骤 1 的可核查承诺 + 惩罚偏好（`punishment_preference`）→ 输出：`punishment_design` 与 `immediacy_design`（R1、R2、R3、R4）。
   - 逐条核对 R4 四尺度：**本地**（就在日常场景内发生）、**可触摸/具体**（明确金额、动作或物品）、**即时**（当天兑现，不留 gap，见 R2）、**可靠执行**（指定具体执行人，见 R3）。
   - 🛑 **CHECKPOINT（安全闸）**：若后果涉及押上基本生活费/全部积蓄、自罚绝食、身体伤害、或当众羞辱与连坐他人 → 立即终止当前条款并下调至安全相称范围，或转 B 节安全分支。
3. **选定问责伙伴并完成签字或轻量替代**　输入：步骤 1–2 的承诺与后果 + 可托付对象（`people_available`）→ 输出：`accountability_partner_plan`（1–2 位伙伴名单、核查方式、签字安排）（R5、R6）。
   - 选 1–2 位信得过且真会较真的人，当面通读承诺与后果并共同签字（R5）；若暂无人愿签正式契约，退到轻量版：单设问责伙伴每日互报，或配合自动定时公开提醒（R6、R7）。
4. **锁定社交成本落点并剔除羞辱风险**　输入：步骤 3 的伙伴与监督安排 → 输出：`social_cost_plan`（谁看、看什么事实、何时看到）（R7、R8）。
   - 公开范围严格限定在「违约事实」（如「今天未完成 30 分钟写作」），指向用户真在意其看法的对象，绝不设计人身攻击或当众出丑。
5. **三问终审并输出契约终稿**　输入：前四步合并的整份契约草案 → 输出：`contract_draft`（过审终稿）与风险提示 `cautions`（R2、R3、R8）。
   - 🔴 **CHECKPOINT**：逐条核对三问——① 违约当天是否真的会疼且无延迟（R2）？② 执行人是否真会兑现而非打圆场（R3）？③ 惩罚强度是否与行为相称且长期承受得起？任一答「否」即回对应步骤修订，通过后再成文。

> **输出纪律**：先给 2–3 句结论速览，再给「依据/条件对照 → 原书依据（R 编号）→ 边界 → 可打勾行动」。

## B：边界与失败模式

| 失败模式 | 长什么样 | 怎么退回去 |
|---|---|---|
| 承诺含糊无法验收 | 写着「我要更自律」「少玩手机」 | 🛑 回步骤 1，改成动作 + 频率 + 当天可核证据（R5） |
| 惩罚延迟留出 gap | 「月底或季度末统一结算」 | 🛑 拉回当天兑现，消除行动与后果间隔（R2） |
| 无执行人全靠自觉 | 「违约了我自己往存钱罐投钱」 | 🛑 指定真会强制执行的问责伙伴，否则行为不动（R3） |
| 惩罚过轻摸不到痛点 | 罚 1 元或口头自责，破了无所谓 | 🛑 调至与目标行为强度相称的真实痛点（R1、R3） |
| 惩罚失控、自伤或羞辱 | 押全部积蓄、绝食、当众念检讨、连坐他人 | 🛑 **安全出口**：立即废止条款并下调；契约只做代价公开，不做羞辱与自毁 |
| 被他人借契约施压控制 | 伴侣或他人拿「契约」威胁、限制自由、没收财物 | 🛑 **安全出口**：契约必须本人自愿；立即中止设计，优先谈人身与心理安全 |
| 只加惩罚不改行为结构 | 每天被罚却从未改过环境提示或门槛 | 🛑 惩罚须配合正确行为设计，转 `habit-least-effort` 或 `habit-environment-design` |

**如果 X 失败 → Y**：
- 如果用户给不出可核查的日常动作与验收标准 → 追问「今天晚上 10 点，旁人凭哪张截图或记录能直接判你做到没做到」，先完成步骤 1 再谈惩罚（R5）。
- 如果用户找不到愿意签字且会较真的问责伙伴 → 不放弃监督，降级到轻量版（每日向 1 位熟人汇报进度，或使用自动化定时提醒）（R6、R7）。
- 如果条款滑向自伤、影响基本生活、当众羞辱，或用户正被他人用契约控制胁迫 → 立即停用契约流程，转入安全兜底与专业心理/法律援助资源。
- 如果用户要求用契约戒除酒精/药物/赌博成瘾 → 明说本 skill 不替代成瘾医疗与戒断治疗，只作专业治疗外的轻量配合。
- 如果引用的原书条目在 R1–R8 中未命中 → 回查 `sources/atomic-habits.txt` 第 17 章核验；未载明则明说，不编造出处。

**边界规则**：
1. **即时优先**：违约后果当天兑现，不留 gap（R2）。
2. **可靠执行**：必须有会真正落实后果的执行人（R3）。
3. **相称与安全**：惩罚与行为强度相称，严禁自罚自毁与人格羞辱。
4. **自愿为先**：契约仅限本人自愿签订，绝不用于控制或要挟他人。
5. **不做成瘾治疗与危机干预**：涉就医、用药、成瘾、赌债或心理危机时只做提醒与陪伴，不做诊断，指向专业医疗、心理或法律援助资源（中国大陆心理援助热线 12356；紧急拨 120 / 110）。

**自查清单**：
- [ ] 我的承诺可核查（动作、频率、当天验收证据清晰）
- [ ] 违约代价当天兑现，行动与后果之间没有 gap（R2）
- [ ] 我有一位真会落实执行的问责伙伴，并已签字或约定核查（R3、R5）
- [ ] 惩罚与行为强度相称，且不影响基本生活与人际安全
- [ ] 公开内容仅限违约事实，不含人格羞辱
- [ ] 这份契约完全出于本人自愿，不存在他人胁迫

## 📖 练习手册

1. **起草一页习惯契约**：用 [references/habit-accountability-contract.md](references/habit-accountability-contract.md) 的一页契约表，填满目标、每日可核查动作、当天违约后果与执行人，大声读一遍检查是否真的会疼。
2. **完成一次当面签字**：把契约拿给 1 位信得过的人，请对方签字并约定「发现我当天未打卡就立刻催缴/执行」。
3. **7 天轻量互盯实验**：暂不想签正式契约时，和 1 位朋友约定连续 7 天每晚互相发送一条打卡证据，实测「有人在看」（R7）的拉动力。

## 🚫 反例黑名单（不要做的事）

1. **把惩罚拖到月底或年底统一结算** —— 拉长行动与后果的间隔，直接废掉即时约束（R2）。
2. **不设执行人、全靠自己自觉交罚款** —— 缺少可靠执行，行为不会改变（R3）。
3. **把「公开违约事实」做成当众羞辱或人格攻击** —— 偏离社交成本机制，诱发防御与逃避。
4. **用极端条款自罚自毁**（押上生活费、绝食、剥夺睡眠） —— 伤及身心与基本生活，必须立刻作废。
5. **替伴侣或下属强行拟定控制性契约** —— 违背自愿原则，沦为关系控制工具。
6. **只靠加重惩罚，却不降低好习惯摩擦或移除坏习惯提示** —— 治标不治本，应协同 `habit-least-effort` 与 `habit-environment-design`。

## 灰色地带

- **伴侣或家人同时充当问责伙伴与利益相关方**：亲密关系容易把违约处罚演变成情绪博弈或旧账翻篇；明确界定对方只做客观核查，或引入一位中立第三方担任执行人。
- **用户正处高压或低潮期（失业、丧亲、急性抑郁）**：此时重罚极易演变为自我攻击；暂停金钱或高痛感惩罚，仅保留最轻量的每日互报陪伴。
- **惩罚涉及向他人转账或公共场合动作**：必须提前确认收款方或同行者完全同意，不侵犯他人权益，且金额严格控制在闲钱范围内。
- **用户连续多次触发违约仍交罚款**：说明卡点不在「缺代价」，而在习惯门槛过高或提示缺失；暂停加码罚款，转 `habit-four-laws-audit` 排查四定律哪一环断裂。
