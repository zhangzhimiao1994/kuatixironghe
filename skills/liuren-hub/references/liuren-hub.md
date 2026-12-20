# 大六壬总入口 — 路由地图与分流工作表

配套：[SKILL.md](../SKILL.md) ｜ 源文件：`sources/liuren-zhinan.txt`（《六壬指南》卷一至卷四）｜本文件是 SKILL.md 的配套路由速查表与工作纸，不单独作为 skill 触发。

## 一、总纲原文锚点地图（R1–R12）

| R | 出处 | 源文行 | 总纲作用 | 对应下游子 skill |
|---|---|---|---|---|
| R1 | 卷一·心印赋 | 9 | 日辰根本与十干寄宫 | `liuren-xinyin-shang` |
| R2 | 卷一·心印赋 | 13–15 | 十二中气月将加占时（报数不可从） | `liuren-xinyin-shang` |
| R3 | 卷一·心印赋 | 17 | 四课阴阳（干阳/干阴/支阳/支阴） | `liuren-xinyin-shang` |
| R4 | 卷一·心印赋 | 20 | 贼克（重审/元首）与相因三传 | `liuren-xinyin-shang` / `liuren-xinyin-zhong` |
| R5 | 卷一·心印赋 | 21 | 克者动也，元首主速、重审主迟 | `liuren-xinyin-zhong` / `liuren-xinyin-xia` |
| R6 | 卷一·心印赋 | 27 | 遥克（蒿矢/弹射） | `liuren-xinyin-shang` |
| R7 | 卷一·心印赋 | 30 | 昴星（四课无克无遥） | `liuren-xinyin-shang` |
| R8 | 卷一·心印赋 | 33 | 别责（三课不备无克无遥） | `liuren-xinyin-shang` |
| R9 | 卷一·心印赋 | 35 | 伏吟与返吟 | `liuren-xinyin-shang` |
| R10 | 卷一·心印赋 | 38 | 八专（干支同位二课无克） | `liuren-xinyin-shang` |
| R11 | 卷二·指掌赋 | 555 | 日为人而辰为事总纲 | `liuren-zhizhang-shang` / 全会纂 |
| R12 | 卷二·指掌赋 | 558 | 月将中时、四象三才、生主和而克发用 | `liuren-zhizhang-shang` / `liuren-zhizhang-xia` |

## 二、15 支子 skill 关键词路由速查表

| 子 skill | 核心关键词 | 重叠分流优先级 |
|---|---|---|
| `liuren-xinyin-shang` | 寄宫、月将加时、四课、九宗门、重审、元首、比用、涉害、遥克、昴星、别责、八专、伏吟、返吟 | 问「怎么排/怎么取传」优先本支 |
| `liuren-xinyin-zhong` | 龙首、斫轮、铸印、励德、天乙顺逆、五气旺相、旺鬼衰鬼 | 问「课体/旺相」优先本支 |
| `liuren-xinyin-xia` | 占从将意、天神与天将分工、功曹/传送等通论类神 | 问「通论类神/断法总则」走本支 |
| `liuren-zhizhang-shang` | 太阳少阳太阴少阴、天心、回环、门府宫、发用义理 | 问「结构义理」优先本支 |
| `liuren-zhizhang-xia` | 十二神类象、天将组合、六亲动变、三传纯六亲、贵神带印 | 问「神将组合/六亲」优先本支 |
| `liuren-hui-tianshi-dili` | 总论、天时、晴雨雪、阴地、风水、迁移、搬家、香火 | 阴地详《寻原》未收须明说 |
| `liuren-hui-hunyin-yunchan` | 婚姻、婚成、偕老、媒人、夫妻、再娶、子嗣、六甲、孕产 | 不测胎儿性别、不劝分合 |
| `liuren-hui-jibing` | 疾病、病源、虎鬼、生龙、自墓传生、子爻医药 | 医疗安全急停红线优先 |
| `liuren-hui-chuxing-xingren` | 出行、远行、水陆、行人、归期、书信 | 真实失联优先现实求助 |
| `liuren-hui-kexuan-wuju` | 趋谒、干谒、选举、科举、考试、考公笔试、武举 | 考试/武举走本支，升迁走仕宦 |
| `liuren-hui-shihuan` | 仕宦、升迁、调动、文龙武常、催官、黜落、蹉跎 | 官职升迁任免走本支 |
| `liuren-hui-qiucai-songdao` | 求财、买卖、讨债、占讼、官司、隐遁、逃亡、贼盗 | 现实纠纷走合法程序 |
| `liuren-hui-tianchu-liuchu` | 田蚕、五谷、农事、六畜、家畜、走失牲畜 | 区分总纲与失马占例 |
| `liuren-shensha-tu` | 岁煞、月煞、旬煞、干煞、支煞全图与起例 | 查起例全图走本支 |
| `liuren-shensha-shi-biane` | 驿马、天喜、天耳、六害、华盖、大煞辨讹、贵人顺逆 | 查释义与庄氏辨讹走本支 |

## 三、总入口分流工作纸

| 步 | 检查项 | 记录 | 判定 |
|---|---|---|---|
| 1 | 是否含显式大六壬词（大六壬/六壬/四课/三传/月将/天地盘） |  | 未过 → 整行不显示 |
| 2 | 题型判定（总览文本题 / 单课盘题） |  | 文本题不索时间地点 |
| 3 | 医疗/法律/安全红线筛查 |  | 有急危症状 → 立即提示急救 |
| 4 | 主路由 `liuren-*`（及必要时的 1 个副路由） |  |  |
| 5 | 缺项 `missing_info`（盘题最多追问 2 项） |  |  |
