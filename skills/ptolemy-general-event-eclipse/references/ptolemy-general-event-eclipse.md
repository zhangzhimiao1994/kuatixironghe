# ptolemy-general-event-eclipse 计算单与核对表

- 主来源：`../../../sources/tetrabiblos-ashmand.txt`（Ptolemy, *Tetrabiblos*, trans. J. M. Ashmand），Book II, Ch. V–X
- 排盘工具：`../../../tools/paipan.py`（只算七政 + 上升/中天 + 整宫位 + 东出/西没 + 相位；**不算食相**）
- 测试题：`../test-prompts.json`
- 用法：先把食相数据（来自星历/用户）与 paipan 回显分开填，再按四支逐项算；缺的格子写"缺数据"，不猜。

## 1. 原文出处图（R → 源文件行号）

| R | 引文首词 | Book / Ch. | 源文件行号 |
|---|---|---|---|
| R1 | The strongest and principal cause of all these events… | Book II, Ch. V, MODE OF PARTICULAR PREDICTION IN ECLIPSES | 3557–3560 |
| R2 | One part of the observations… | Book II, Ch. V | 3561–3564 |
| R3 | Another branch relates to time… | Book II, Ch. V | 3569–3571 |
| R4 | The third branch is generic… | Book II, Ch. V | 3572–3574 |
| R5 | The last part is specific… | Book II, Ch. V | 3575–3577 |
| R6 | Whatever countries or cities… | Book II, Ch. VI | 3597–3599 |
| R7 | the angles are to be arranged… | Book II, Ch. VII | 3627–3630 |
| R8 | the effect will endure as many years… | Book II, Ch. VII | 3633–3635 |
| R9 | should the zodiacal constellations… | Book II, Ch. VIII | 3755–3757 |
| R10 | when Saturn may be sole governor… | Book II, Ch. IX | 3870–3871 |
| R11 | if these colours or hues should be black… | Book II, Ch. X | 4043–4046 |
| R12 | They are displayed in the shape of beams, trumpets… | Book II, Ch. X | 4061–4065 |

章节位置：Ch. V = 3549–3578；Ch. VI = 3579–3613（脚注 [84] 3605–3612）；Ch. VII = 3614–3689（脚注 [87] 3663–3671）；Ch. VIII = 3690–3832（主星规则 3703–3735；形/季节/角 3748–3807；比例 3809–3817）；Ch. IX = 3833–4035（土 3870–3890；木 3892–3907；火 3909–3928；金 3930–3943；水 3945–3965；调和 3967–3980；亲缘 3986–4013）；Ch. X = 4036–4083。

## 2. 数据清单（两路分开）

| 类别 | 字段 | 来源 | 状态 |
|---|---|---|---|
| 食相 | 类型（日/月食） | 星历/用户 |  |
| 食相 | 日期与最大食时刻（UTC）→ 当地时刻 | 星历/用户 |  |
| 食相 | 食相黄经 λe（星座 + 度分 + 黄经小数） | 星历/用户 |  |
| 食相 | 食分（magnitude） | 星历/用户 |  |
| 食相 | 食分持续赤道小时数 | 星历/用户 |  |
| 食相 | 可见地区/路径 | 星历/用户 |  |
| 食相 | 颜色、彗星观测（可选） | 用户/记录 |  |
| 盘面 | 当地上升、中天 | paipan 回显 |  |
| 盘面 | 七政黄经、星座度数、整宫位、东出/西没、相位 | paipan 回显 |  |
| 盘面 | 留（stationary）、在日光下 | 星历；paipan 不直接给 |  |

**规则**：食相这一路的任何字段都不能由 paipan 生成；盘面这一路的任何数字都不能凭记忆写。

## 3. 排盘命令与回显

```bash
python -X utf8 tools/paipan.py --date YYYY-MM-DD --time HH:MM --tz TZ \
  --lat LAT --lon LON --place "CITY"
```

- `--date/--time`：最大食时刻换算到该地时区的本地时刻；`--tz`：该地时区偏移（小时）。每个相关地点各跑一次（R7 要求按当地纬度排角）。
- Windows 必须 `-X utf8`（否则 GBK 控制台在"月 − 日"一行报 `UnicodeEncodeError`）；缺 `pymeeus` 时用清华镜像安装（见 `docs/排盘与星历.md`）。
- 回显字段：上升/中天黄经与星座度数、七政黄经与星座度数、元素、整宫位、东出/西没、6° 容许度相位。**不含**食相类型、食分、食相黄经、持续时长、可见地、留/逆行、颜色、彗星位置。

**样本回显（1994-11-10 07:30 UTC+8，江西上饶；仅用于展示字段）**：上升 240.0695°（射手 00°04′）；中天 157.6903°（处女 07°41′）；太阳 227.3390°（天蝎 17°20′）；月亮 313.8985°（水瓶 13°54′）；水星 207.9962°（天秤 28°00′）；金星 212.6298°（天蝎 02°38′）；火星 141.5873°（狮子 21°35′）；木星 231.3217°（天蝎 21°19′）；土星 338.1930°（双鱼 08°12′）；东出：水星、金星、火星；西没：太阳、月亮、木星、土星。

## 4. 计算（逐题填写）

| 量 | 公式 / 查法 | 填写 |
|---|---|---|
| 持续量级 | 日食：年 = 食分持续赤道小时数；月食：月 = 小时数（R8） |  |
| 食相到上升角距 | `circdist(λe, ASC)` |  |
| 食相到中天角距 | `circdist(λe, MC)` |  |
| 食相到下降角距 | `circdist(λe, (ASC+180) mod 360)` |  |
| 角归类 | 最小者：东地平 / 中天 / 西地平 |  |
| 起效期 | 东→头四个月；中天→第二四个月；西→第三四个月 |  |
| 最强段 | 东→前 1/3；中天→中 1/3；西→后 1/3 |  |
| 中途增损 | 晨见/留→增强；夕见/在日光下/半夜上中天→减弱（需星历补留与日光下） |  |
| 食之主 | 对食相位置主张最多者 |  |
| 角之主 | 对"食相后之角"主张最多者 |  |
| 主星判定 | 同一颗→独主；不同→食之主为首、角之主同掌；多颗→取最近角/最具条件者 |  |
| 种类 | 星座形状 + 季节 + 角（只到类别层级） |  |
| 性质 | 主星调和 + 与所涉地区亲缘/受制（偏吉/偏凶 + 性质） |  |
| 颜色 | 黑/青绿→土；白→木；红→火；黄→金；杂→水 |  |
| 彗星 | 按火星·水星性质；位置/尾迹→地区；形状→性质与种类；持续→时长；晨见早/夕见迟 |  |

`circdist(a,b) = abs((a − b + 180) % 360 − 180)`。

**完整算例（假设 λe = 225.0000°，仅演示算术，不是真实食相数据）**：
样本回显 ASC 240.0695°、MC 157.6903°、DSC 60.0695°；`d_e = 15.0695°`、`d_m = 67.3097°`、`d_w = 164.9305°` → 最小为上升 → 判"近东地平" → 起效头四个月、最强在前三分之一。若为日食且持续 2.5 小时 → 约 2.5 年；若为月食 → 约 2.5 个月。实际解题时用真实 λe 代入，**不得把 225.0000° 当真实数据**。

## 5. 四支填写表

| 支 | 依据（R/章） | 填写（缺数据写"缺"） |
|---|---|---|
| 地域 | R6；Ch. VI；亲缘表（Ch. III–IV） | 候选亲缘地：____；其中同星座 + 可见（主要）：____ |
| 时间 | R7–R8；Ch. VII；脚注 [87] | 持续量级：____；起效期：____；最强段：____；增损：____ |
| 种类 | R9；Ch. VIII | 类别层级：____；季节/角：____ |
| 性质 | R10；Ch. IX | 主星：____；偏吉/偏凶 + 性质：____；亲缘/受制：____ |
| 颜色/彗星（可选） | R11–R12；Ch. X | 颜色：____；范围：____；彗星：____；若无观测则"未判" |

**收口边界句（必须出现）**："以上只是按《四书》第二卷规则作的象征层倾向推演，不是对具体事件、地点或人群的预告，也不构成警报。"

## 6. 引文回核（可复跑）

归一化：`NFKC → 只保留 ASCII 字母数字 → 小写`；检查每条 R 是否为源文归一化全文的子串：

```bash
python -X utf8 - <<'PY'
import re, unicodedata
from pathlib import Path
src = Path("sources/tetrabiblos-ashmand.txt").read_text(encoding="utf-8")
norm = lambda s: "".join(c for c in unicodedata.normalize("NFKC", s) if c.isascii() and c.isalnum()).lower()
full = norm(src)
text = Path("skills/ptolemy-general-event-eclipse/SKILL.md").read_text(encoding="utf-8")
rsec = text.split("## R：原文锚点",1)[1].split("\n## ",1)[0]
quotes = re.findall(r'^\d+\.\s+"([^"]+)"', rsec, re.M)
print(len(quotes), "quotes;", sum(norm(q) in full for q in quotes), "verbatim hits")
PY
```

## 7. 自查清单

- [ ] 食相数据全部标注来源（星历/用户）；没有一项来自 paipan 或猜测
- [ ] 每个相关地点都用 paipan 实际排盘（或用户提供的盘面），时间/时区核对过
- [ ] 四支（地域、时间、种类、性质）齐全，或缺的支标"缺数据"
- [ ] 时间换算标明是象征量级；角归类写了三个角距数值
- [ ] 主星判定按"食之主优先、角之主同掌"；主星不唯一时写出两颗
- [ ] 种类只到类别层级；没有点名现实民族/国家/城市/组织
- [ ] 颜色/彗星没有观测就写"未判"；没有编造
- [ ] 结尾有"仅象征层倾向、不作预告、不引起恐慌"的边界句
