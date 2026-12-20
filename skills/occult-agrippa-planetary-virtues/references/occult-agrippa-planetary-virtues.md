# occult-agrippa-planetary-virtues 速查表与工作纸

- 主来源：`sources/agrippa-three-books.txt`（《Three Books of Occult Philosophy》，1651 年英文 OCR 本，Book I 七行星与恒星对应诸章）
- 正文：[SKILL.md](../SKILL.md)｜触发测试：[test-prompts.json](../test-prompts.json)
- 用法：先按 §A 定位用户所问行星或恒星对应的 R 编号，按需只展开相关段落；引文保留 1651 OCR 形态（如 `AZars`、`7upiter`、`c/Mcez`），重要断句回页图核对。

## A. 七行星核心对应速查表（Book I）

| 行星 | 治理智灵（R2） | 七香料（R3） | 元素与体液（R4–R10） | 味道与金属（R4–R10） | 植物部位与石头品德（R12–R13） | 对应 R |
|---|---|---|---|---|---|---|
| Saturn（土星） | Oriphiel | Pepper-wort | Earth, Water / moist black Choller | soure, tart, dead / Lead, Gold(因重) | roots / weight, clamminefs, stipticknefs | R2–R4, R11–R13 |
| Jupiter（木星） | Zachariel | Nutmeg | Aire / blood, spirit of life | sweet, pleasant / Tin, Silver, Gold(因中和) | fruit / use, temperament | R2–R3, R5, R11–R13, R15 |
| Mars（火星） | Zamael | Lignum-aloes | Fire / Choller | bitter, tart, burning / Iron, red Brass | Wood / hardnefs; all strength | R2–R3, R6, R11–R13, R15 |
| Sun（太阳） | Michael | Mastick | lucid flame / purer blood, spirit of life | quick mixed with sweetness / Gold | active causes / life | R2–R3, R7, R11, R13, R16 |
| Venus（金星） | Anael | Saffron | Aire, Water / Flegm, Blood, Spirit, Seed | sweet, unctuous / Silver, yellow & red Brass | Flowers / beauty, fairnefs | R2–R3, R9, R11–R13, R16 |
| Mercury（水星） | Raphael | Cinnamon | Water / mixed humors, Animall spirit | various, strange, mixed / Quicksilver, Tin | Seed, Bark / occult vertue | R2–R3, R10–R13, R16 |
| Moon（月亮） | Gabriel | Myrtle | Earth, Water / moist things, flegme | salt, insipid / Silver | leaves / common use; matter | R2–R3, R8, R11–R13, R17 |

## B. 原书条目索引（R1–R29）

| 主题区块 | 对应 R | 核心内容摘要 |
|---|---|---|
| 多星混合归属与七智灵/七香料 | R1–R3, R29 | 单一物常受多星共治（R1, R29）；七行星智灵名（R2）；七香料复方（R3） |
| 七行星分章对应总表 | R4–R10 | Saturn(R4), Jupiter(R5), Mars(R6), Sun(R7), Moon(R8), Venus(R9), Mercury(R10) |
| 万物治理、植物部位与石头属性 | R11–R13 | 四元素与自然因按行星分工（R11）；植物各部（R12）；石头品德（R13） |
| 行星与星座对应的地域/国家 | R14–R18 | Jupiter/Mars(R15), Sun/Venus/Mercury(R16), Moon(R17), 地域神谕说(R18) |
| 恒星与草药/宝石对应 | R19–R28 | 地上动物对应天星（R19）；Apuleius 与 Hermes/Albertus 药草表（R20–R21）；十五颗恒星对应（R22–R28） |

## C. 实操判断工作纸

### C1 问法分流表

| 问法类型 | 典型问句 | 必填字段 | 动作 | 缺项处理 |
|---|---|---|---|---|
| 单颗行星对应型 | 「Agrippa 书里土星对应哪些金属和植物？」 | 行星名 | 只展开该行星对应 R（如 Saturn→R4, R11–R13），不混其他行星 | 缺行星名则先问指哪一颗或给七行星简表 |
| 某物归属反查型 | 「Agrippa 把大蒜/金刚石/金归在哪颗星？」 | 具体物名 | 在 R1–R29 中反查并标明是否受多星共治（R1, R29） | R 未载则明说「R 节未载」，不凭记忆补 |
| 恒星/地域对应型 | 「十五恒星里的 Algol 或 Spica 对应什么宝石？」 | 恒星名或地域名 | 定位 R15–R18 或 R22–R28 逐字对照 | 缺具体名则列索引表让用户选 |
| 越界因果/操作型 | 「土星重是不是会生病？帮我配个木星护符」 | 用户诉求 | 停在文本对应表，标明非因果/非医疗/不做护符择时 | 拒绝诊断与操作步骤 |

### C2 行星对应核对工作纸（可抄进回答）

| 行星/恒星 | 所问门类（元素/体液/金属/石头/植物/动物/地域） | 原文条目（保留 OCR） | 对应 R | 多星共治/边界备注 |
|---|---|---|---|---|
|  |  |  |  |  |
|  |  |  |  |  |

## D. 收口检查与易错点

- [ ] 显式点名 Agrippa / 阿格里帕 / Three Books / 西方秘学？
- [ ] 问单颗行星时只引该行星段，未混入其他行星或漏掉多星共治提示（R1, R29）？
- [ ] 已明确区分「书里归类对应」与「现代因果/医疗/人格诊断」？
- [ ] 保留 1651 OCR 拼写与截断提示，不凭记忆补造 R 未载的对应物？
- [ ] 未由对应表推导出护符制作、配药或择时操作？
