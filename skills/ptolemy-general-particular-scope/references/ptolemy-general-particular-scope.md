# ptolemy-general-particular-scope 参考工作页

- 主来源：`../../../sources/tetrabiblos-ashmand.txt`（Book II, Ch. I, L2880–L2944）
- 测试题：`../test-prompts.json`
- 配套 skill：`../SKILL.md`
- 用法：先填 A 表的事实，再用 B 表做分层与入口，最后用 C 表核对数据与边界。没有事实的格写 `[待确认]`，不补造。

## 1. 来源地图

| R | 关键原文（定位用） | 源行 | 章节 | 在 skill 里的用途 |
|---:|---|---|---|---|
| 1 | “confine the whole doctrine within the limits of natural reason” | L2891–L2892 | Book II, Ch. I | safety_limit；禁止命定论措辞 |
| 2 | “two great and principal divisions” | L2894–L2898 | Book II, Ch. I | 通用 / 特定两支定义、layer_split |
| 3 | “priority to that which has the more general application” | L2900–L2902 | Book II, Ch. I | 通用优先的次序 |
| 4 | “causes greater and more compulsatory” | L2902–L2903 | Book II, Ch. I | priority_note 第一条理由 |
| 5 | “natures of more extended potency” | L2904–L2905 | Book II, Ch. I | priority_note 第二条理由 |
| 6 | “particular events … comprehended in those of general influence” | L2906–L2907 | Book II, Ch. I | priority_note 第三条理由 |
| 7 | “treat first of those which are general” | L2907–L2909 | Book II, Ch. I | 操作次序（先通用后特定） |
| 8 | “subdivided … entire countries … certain cities or districts” | L2913–L2916 | Book II, Ch. I | 通用支的对象层级 |
| 9 | “war, pestilence, famine, earthquakes, inundations” | L2917–L2920 | Book II, Ch. I | 大原因 / 长周期 |
| 10 | “slighter causes … revolution of the seasons” | L2920–L2924 | Book II, Ch. I | 轻原因 / 季节与物产 |
| 11 | “familiarity of the zodiacal signs and the fixed stars” | L2931–L2933 | Book II, Ch. I | 通用入口①：地域亲缘 |
| 12 | “eclipses of the Sun and Moon … transits … matutine … stations” | L2934–L2936 | Book II, Ch. I | 通用入口②：日月食与行星过运 |

**章节边界**：本 skill 只到 Book II, Ch. I；Ch. II 起的地域气候/民族材料在 `ptolemy-region-familiarity`，日月食在 `ptolemy-general-event-eclipse`，年季时令在 `ptolemy-annual-atmosphere`，个人本命在 `ptolemy-nativity-framework`。不要把后续章节的具体判词搬进分层输出。

## 2. A 表：问题事实与分层记录

| 字段 | 填写 | 来源 / 用户原话 | 状态 |
|---|---|---|---|
| 原问题（逐句摘录） |  |  | 已给 / 待确认 |
| 分析对象 |  |  | 群国 / 城市 / 地区 / 个人 / 混合 |
| 大致时段 |  |  | 已给 / 待确认 |
| 地点或区域 |  |  | 已给 / 待确认 |
| 是否要落个人盘 | 是 / 否 |  |  |
| 若落个人盘：出生日期、时间、时区、经纬度 |  |  | 已给 / 缺项 |
| `layer_split`（写两句） | General：…；Particular：… |  |  |
| `priority_note`（三条理由） | ①更大、更具强制性的原因 ②更广作用范围支配更小者 ③个人包含于通用 |  |  |

**判层规则**：
- 只问群体、地区、时代 → `General`。
- 只问个人 → `Particular`；如果要先给背景，可附通用层约束，但不把通用层判词安到个人头上。
- 两者都在 → `Mixed`，拆成两条并列，先写 general 的约束，再写 particular 的落点。

## 3. B 表：通用支的两小类与两入口

| 项目 | 用户材料里的对应内容 | 是否可判 | 走哪个下游 |
|---|---|---|---|
| 对象层级：整片国土 / 地区 vs 某些城市或地区 |  |  |  |
| 成因层级：战争、瘟疫、饥荒、地震、洪水等大原因 |  |  |  |
| 成因层级：季节寒暑、天气、丰歉等较轻原因 |  |  |  |
| 入口①：黄道宫 / 恒星与地区的 familiarity（R11） |  |  | `ptolemy-region-familiarity` |
| 入口②：日月食、行星晨见 / 留驻过运（R12） |  |  | `ptolemy-general-event-eclipse` / `ptolemy-annual-atmosphere` |
| 特定支是否转个人本命 |  |  | `ptolemy-nativity-framework` |

**判定提示**：
- 书里说通用支内部先看“整片国土＋大原因”，不是“任何群体话题都同等重要”。
- “企业、球队、社团”属对象层级的补充类推，不冒充原书原词；写 `（补充）`。
- 灾难、疫情、战争等词只作原书“大原因”分类，不可写成现实预测。

## 4. C 表：取数与复核工作单

### C1. 框架题（无需盘）

| 检查步骤 | 应产出的内容 | 自检 |
|---|---|---|
| 复述 | 一句话复述用户的时段、地区/对象、具体问题 | [ ] |
| 分层 | General / Particular / Mixed + 两条并列 | [ ] |
| 优先理由 | R4–R6 三条理由 + R7 操作次序 | [ ] |
| 入口 | R11、R12 两入口 + 下游 skill | [ ] |
| 边界 | R1 自然理性 + 不落笔定吉凶 | [ ] |
| 缺项 | `[缺时段]` / `[缺地点]` / `[缺出生数据]` | [ ] |

### C2. 盘题（需要个人落盘时）

1. 在包根运行（仅缺依赖时先装；Windows 控制台加 UTF-8 开关）：
   ```bash
   python -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple pymeeus
   python -X utf8 tools/paipan.py --date YYYY-MM-DD --time HH:MM --tz 8 --lat LAT --lon LON --place "出生地"
   ```
2. 只抄工具真实输出：上升、中天、七政黄经 / 星座、整宫位、日月角距、6° 内相位、晨见东出 / 昏见西没。
3. 记录工具未给项：福点、恒星、尊贵 / 接纳、面、精确象限、应用 / 分离、前次朔望。需要时写 `[工具未给]`，不补数。
4. 只知“辰时”等时段：允许用时段中点排，但上升、中天、宫位一律写“未校正”；只知日期：不报上升、中天、宫位，也不进入个人落盘。

**示例（仅作命令与字段核对，不作个人结论）**：
`docs/排盘与星历.md` 的上饶示例中，工具返回上升 240.0695°、中天 157.6903°、太阳 227.3390°、月亮 313.8985°。这些只是工具字段，不可凭此写“某国大势”或“某年事件”。

### C3. 常见失败 → 处理

| 失败 | 处理 |
|---|---|
| 没有地区或时段 | 回到框架层；列 `[缺地区]` / `[缺时段]`，不给事件倾向 |
| 只有“看看大势” | 输出分层与两入口，不落笔具体结论 |
| 用户要求“必然 / 逃不掉” | 改写为条件句，重引 R1 |
| 用户把通用优先理解为个人无用 | 重述 R4–R6 是阅读次序，不是价值判断 |
| 没有盘面却要个人配置 | 只给文本层；有真实出生数据再跑 `tools/paipan.py` |
| 把古代地域描述当现实事实 | 转 `ptolemy-region-familiarity`，保留历史文本边界 |

## 5. 收口末检

- [ ] `layer_split` 是否把两支都说清，且 `Mixed` 有并列？
- [ ] `priority_note` 是否只用了 R4–R6 三条理由，没有写成命定论？
- [ ] 通用支是否落到对象 / 成因两小类与 R11 / R12 两入口？
- [ ] `entry_point` 是否指明了下一步 skill，而不是抢答？
- [ ] `two_essentials` 是否分别标了“有 / 缺”？
- [ ] `safety_limit` 是否包含自然理性与“只谈倾向”？
- [ ] 所有缺项是否可见，所有具体盘面字段是否来自工具真实输出？
