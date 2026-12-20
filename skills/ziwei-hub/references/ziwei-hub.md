# ziwei-hub：来源地图与入口路由工作表

- 主来源：`../../../sources/ziwei-doushu-quanshu.txt`（《紫微斗数全书》全览，2457 行；维基文库本）
- 配套：`../SKILL.md`、`../test-prompts.json`
- 用法：本入口只做「过闸门 → 核输入 → 路由 → 收口」；星曜、宫位、格局的读法交给对应 `ziwei-*` skill。引文以 R 节为准，行号供回核。

## A. 来源地图（R 编号 → 篇名与源文行）

| R | 内容要点 | 篇名 | 源文起始行 |
|---|---|---|---|
| R1 | 斗数至玄至微，星分所属，寿夭贤愚富贵贫贱不可一概而论 | 卷一·太微赋 | 12 |
| R2 | 星布十二垣、三十六位；入庙为奇、失度为虚；以身命为福德之本 | 卷一·太微赋 | 13 |
| R3 | 星有同躔，须明生克之要、得垣失度之分 | 卷一·太微赋 | 14 |
| R4 | 命居生旺、身坐空亡各有读法 | 卷一·斗数准绳 | 106 |
| R5 | 大抵在人之机变，更加作意之推详 | 卷一·斗数准绳 | 112 |
| R6 | 谈星要论次序：命宫 → 身主 → 迁移财帛官禄 → 福德 | 谈星要论 | 1960–1963 |
| R7 | 先明格局，次看众星；同生辰者有贫贱富贵寿夭之异 | 斗数骨髓赋 | 488 |
| R8 | 或在恶限/旺乡；祸福不可一途而惟，吉凶不可一例而断 | 斗数骨髓赋 | 489 |
| R9 | 寅上起正月，顺数至生月；逆数生时安命、顺数生时安身 | 安身命例 | 748 |
| R10 | 十二宫宫名（命宫、兄弟、妻妾、子女、财帛、疾厄、迁移、奴仆、官禄、田宅、福德、父母） | 安十二宫例 | 753 |
| R11 | 子亥二时最难定；子时有十刻；若差讹则命不准 | 论人生时要审的确 | 2019–2020 |
| R12 | 命宫有正曜吉星、庙旺化吉、三方吉星会合，方为「上上之命」 | 谈星要论 | 1969 |

## B. 全书结构速查（行号供定位）

| 区块 | 行号 | 路由到 |
|---|---|---|
| 卷一赋论：太微赋、形性赋、星垣论、斗数准绳、发微论、重补斗数彀率、增补太微赋 | 11–195 | `ziwei-tawei-fu`、`ziwei-xingyuan-xinfa` |
| 诸星问答论（十四主星、辅佐、煞星、四化等） | 196–485 | `ziwei-zhuxing-wendalun`、`ziwei-fuxing-wendalun`、`ziwei-shaxing-wendalun`、`ziwei-zhuxing-wendalun` 等 |
| 斗数骨髓赋 | 486–570 | `ziwei-doushu-gusui-fu` |
| 女命骨髓赋与杂格论 | 571–641 | `ziwei-nvming-gusui-fu` |
| 定富贵贫贱十等论、得地/失陷诸格诀 | 642–746 | `ziwei-maode-shideng`、`ziwei-fugui-pinjian-ju` |
| 安身命例、安十二宫例、起五行寅例、纳音歌 | 747–762 | `ziwei-anming-shiergong` |
| 安南北斗诸星诀、安昌曲辅弼魁钺马禄羊陀火铃四化空劫、安大限小限命主身主、生克制化 | 763–912 | `ziwei-anxing-paipan` |
| 五行局紫微定位表（水二/木三/金四/土五/火六局） | 913–1180 | `ziwei-anxing-paipan`（查表） |
| 十二宫论（命宫、兄弟、妻妾、子女、财帛、疾厄、迁移、奴仆、官禄、田宅、福德、父母） | 1181–1957 | `ziwei-mingong-zhuxing`、`ziwei-mingong-fuxing`、`ziwei-xiongdi-caibo`、`ziwei-jiyi-qianyi-nupu-guandlu`、`ziwei-tianzhai-fude-fumu` |
| 谈星要论、论人命入格、论格星数高下 | 1958–2002 | `ziwei-mingong-zhuxing`、`ziwei-maode-shideng`、`ziwei-geju-koujue` |
| 论男女命同异、论小儿、论人生时、论大限/流年/太岁 | 2003–2170 | `ziwei-tanxing-daxian-liunian`、`ziwei-nvming-gusui-fu` |
| 诸星/格局诗诀（卷三） | 2170–2457 | `ziwei-geju-koujue`、`ziwei-fugui-pinjian-ju` |

## C. 入口参数表（缺项看这里）

| 字段 | 格式 | 用在哪 | 缺了会怎样 |
|---|---|---|---|
| 性别 | 女/男/未说明 | 大限顺逆（阳男阴女顺行、阴男阳女逆行）及部分星曜问答 | 大限方向待定；安命身本身男女同法 |
| 历法 | 公历 / 农历 | 农历月数起宫 | 月数不确定，命宫、身宫、五行局都不定 |
| 年、月、日 | 农历（或可换算的公历） | 年干支、月宫、局与紫微 | 缺年/月/日则对应步骤停 |
| 生时 | 时支（子丑寅…亥）或 HH:MM | 命身、昌曲、空劫、子时边界 | 命宫、身宫不定 |
| 闰月 | 是/否，闰几月 | 原书仅举闰正月例（安身命例 749 行） | 月数口径待确认 |
| 出生地/时区 | 城市或经纬度 + UTC 偏移 | 真太阳时校正（补充）与子时边界 | 交界出生者可能落错一日 |
| 已有盘面 | 软件/手排的十二宫、星曜、四化 | 抽核用 | 缺盘面时按输入重算，或只给文本读法 |

## D. 路由判断工作表

| 用户原话里的对象词 | 主路由 | 备选/辅路由 | 说明 |
|---|---|---|---|
| 赋文、太微赋、星垣论、全书怎么读 | `ziwei-tawei-fu` | `ziwei-xingyuan-xinfa` | 文本题，不索取生日 |
| 某星性情、形貌、所主 | `ziwei-zhuxing-wendalun` | `ziwei-xingxing-fu` | 问单星，不排盘 |
| 昌曲、辅弼、魁钺、禄存、天马、四化 | `ziwei-fuxing-wendalun` | `ziwei-anxing-paipan` | 问星义走前者；问怎么安走后者 |
| 羊陀、火铃、空劫、刑姚、哭虚 | `ziwei-shaxing-wendalun` | `ziwei-anxing-paipan` | 同上 |
| 骨髓赋、女命赋、杂格 | `ziwei-doushu-gusui-fu` / `ziwei-nvming-gusui-fu` | `ziwei-geju-koujue` | 按赋名分流 |
| 富贵贫贱十等、得地失陷、定局 | `ziwei-maode-shideng` / `ziwei-fugui-pinjian-ju` | — | 只谈条件 |
| 安命宫、身宫、十二宫怎么排 | `ziwei-anming-shiergong` | — | 含起五行局 |
| 安紫微、天府、四化、大限、小限、命主身主 | `ziwei-anxing-paipan` | — | 先要命身与五行局 |
| 命宫主星、某星入命、命宫辅星 | `ziwei-mingong-zhuxing` / `ziwei-mingong-fuxing` | — | 宫位读法 |
| 兄弟/夫妻/子女/财帛/疾厄/迁移/官禄/田宅/福德/父母 | `ziwei-xiongdi-caibo` / `ziwei-jiyi-qianyi-nupu-guandlu` / `ziwei-tianzhai-fude-fumu` | — | 按宫位归属 |
| 大限、小限、流年、太岁、入格 | `ziwei-tanxing-daxian-liunian` | `ziwei-geju-koujue` | 不讲应期 |
| 某成格条件 | `ziwei-geju-koujue` | `ziwei-maode-shideng` | 按格名 |

## E. 入口自检工作表（每次回答前打勾）

- [ ] 闸门：用户原话里是否出现紫微/斗数/紫微盘/十四主星/四化盘等显式词？
- [ ] 未过闸门：激活矩阵与正文里整行是否不出现（也没有「本轮不激活」字样）？
- [ ] 问法：文本/术语题是否没有索要生日？个人盘是否进入参数表？
- [ ] 字段：性别、历法/闰月、年月日、生时、出生地/时区，逐项标「已给/缺/待确认」？
- [ ] 路由：是否只有一个主路由，并写得出命中词？
- [ ] 引文：R 编号是否能在 `sources/ziwei-doushu-quanshu.txt` 回核？
- [ ] 边界：是否没有应期、寿命、疾病、婚姻/职业结果断言？
