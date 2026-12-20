# occult-hub 源图与工作纸

- 主来源：`sources/picatrix.txt`（《Picatrix》，Source Library AI 英译 v1.0.0，未经人工审校）与《Three Books of Occult Philosophy》（1651 OCR 文本）
- 正文：`../SKILL.md`；触发测试：`../test-prompts.json`
- 用法：本文件用于入口层的快速总纲定位与 `occult-*` 子 skill 路由核对。入口层只取 1–3 条总纲 R 原句，具体分题细节一律转交对应子 skill。

## A. 源文地图与总纲 R 索引

| 区块 | 对应 R | 源文位置 | 核心主题 | 路由去向 |
|---|---|---|---|---|
| 导言与全书四卷结构 | R8–R12 | `picatrix.txt` L30~L44（Introduction） | 魔法非迷信、四卷结构、护符为「活体」 | `occult-picatrix-wisdom-magic` / `occult-picatrix-talismans` |
| 四论大纲与智慧第一因 | R14–R24 | `picatrix.txt` L374~L446（Book I） | Book II–IV 总纲、智慧定义、第一因与治理 | `occult-picatrix-wisdom-magic` / `occult-picatrix-human-macrocosm` |
| 魔法定义、二分与择时 | R1–R2、R6–R7、R13 | `picatrix.txt` L494~L603（Book I） | 原因隐微、理论/实践二分、择时即护符、护符定义 | `occult-picatrix-wisdom-magic` / `occult-picatrix-talismans` |
| 护符天地两向原理 | R4–R5 | `picatrix.txt` L4977~L4992（Book III 回溯 Book I/II） | 天界形相对应、相似物激活、天地两向作用 | `occult-picatrix-talismans` / `occult-picatrix-planetary-spirits` |
| 阿格里帕三书分工 | R3 | 《Three Books》1651 OCR | 自然魔法 / 天界魔法 / 仪式魔法三书 | `occult-agrippa-*` 对应子 skill |

## B. 全量 `occult-*` 路由速查表

| 用户问题关键词 | 归属书目 | 目标子 skill | 入口层先引 R |
|---|---|---|---|
| 魔法本质、智慧、第一因、理论/实践二分 | Picatrix Book I | `occult-picatrix-wisdom-magic` | R1–R2、R17–R24 |
| 造像比例（celestial proportions）、选时蓝图 | Picatrix Book I ch.4~5 | `occult-picatrix-talisman-proportions` | R4–R7 |
| 人的位阶、小宇宙/大宇宙、存在之链 | Picatrix Book I | `occult-picatrix-human-macrocosm` | R18–R24 |
| 获得此学、两类天象图像、日月与行星影响 | Picatrix Book II ch.1~3 | `occult-picatrix-science-images` | R10、R14 |
| 天球进动、列国分配、properties/gift | Picatrix Book II ch.4~6 / III ch.3 | `occult-picatrix-nations-properties` | R10、R15 |
| 范畴（Categories）、自然等级、恒星合相 | Picatrix Book I ch.3 / II ch.1~2,7~9,12 | `occult-picatrix-categories-stars` | R2、R14 |
| 行星之石、宝石亲缘、石上刻像 | Picatrix Book II ch.10 | `occult-picatrix-planetary-stones` | R10 |
| 黄道十二面（faces/decans）、度数图像 | Picatrix Book I ch.3 / II ch.2,11~12 | `occult-picatrix-zodiac-faces` | R14 |
| 行星 spirituality、治理期、Perfect Nature | Picatrix Book III ch.1,6 / Section (7) | `occult-picatrix-planetary-spirits` | R4–R5、R15 |
| 护符总论、行星图像、历史操作例 | Picatrix Book I/III | `occult-picatrix-talismans` | R4–R7、R11–R12 |
| 祈祷、spoken word、灵名、熏香姿态 | Picatrix Book I ch.5 / III / IV ch.2 | `occult-picatrix-prayers` | R6 |
| 月力吸取、显现叙述、七行星熏香 | Picatrix Book III ch.3 / IV ch.2,6 | `occult-picatrix-spirits-moon` | R10、R16 |
| 植物/动物/矿物隐秘属性、三界归属 | Picatrix Book II ch.6,8 / III ch.1 | `occult-picatrix-substances` | R10、R15 |
| 魔法操作条件链、墨、混合物、献祭 | Picatrix Book I~IV | `occult-picatrix-operations` | R5–R7、R16 |
| 阿格里帕三书（元素/数字/方阵/神名/仪式等） | Three Books (1651) | `occult-agrippa-*` 对应子 skill | R3 |

## C. 实操判断工作纸

### C1 入口分流四步表

| 检查项 | 判断问题 | 结果（是/否） | 处理动作 |
|---|---|---|---|
| 硬闸门 | 是否含显式触发词（西方秘学/Picatrix/Agrippa 等）？ |  | 否 → 整行不显示 |
| 题型 | 是纯文本/总览题，还是涉及具体时刻的择时题？ |  | 文本题不索要时间地点 |
| 书目 | 落在《Picatrix》还是《Three Books》，还是两书对照？ |  | 两书并陈，各标版本 |
| 路由 | 应交由哪 1–2 个 `occult-*` 子 skill？ |  | 给总纲 R + 路由说明 |

### C2 收口自查清单

- [ ] 硬闸门已核，未凭泛化词激活？
- [ ] 只给 1–3 条总纲 R 原句，未在入口层抢答子领域细节？
- [ ] 已给出明确 `occult-*` 子 skill 路由与版本边界？
- [ ] 未承诺超自然效果，未给现实护符制作或择时指令？
