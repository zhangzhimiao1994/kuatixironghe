# ptolemy-friends-and-enemies 计算单与核对表

- 主来源：`../../../sources/tetrabiblos-ashmand.txt`（Ptolemy, *Tetrabiblos*, trans. J. M. Ashmand），Book IV, Ch. VII（FRIENDS AND ENEMIES）；福点公式见 Book III, Ch. XIII
- 排盘工具：`../../../tools/paipan.py`（说明：`../../../docs/排盘与星历.md`）；回显不含福点，福点按 R12 公式计算
- 测试题：`../test-prompts.json`
- 用法：双人题先把两盘四处填进第 2 节表，再按第 3 节次序判；单人题只填一行并留白 B 行；文本题直接看第 1、5 节。

## 1. 原文出处图（R → 源文件行号）

| R | 引文首词 | Book / Ch. | 源文件行号 |
|---|---|---|---|
| R1 | With respect to friendship and enmity… | Book IV, Ch. VII, FRIENDS AND ENEMIES | 7545–7550 |
| R2 | Indications of great and lasting friendships… | Book IV, Ch. VII | 7552–7556 |
| R3 | It is consequently essential to observe the places… | Book IV, Ch. VII | 7556–7557 |
| R4 | should all these in both nativities be in the same signs… | Book IV, Ch. VII | 7558–7561 |
| R5 | On the other hand, should they be in signs inconjunct… | Book IV, Ch. VII | 7562–7564 |
| R6 | they will then produce minor friendship… | Book IV, Ch. VII | 7565–7568 |
| R7 | The friendship and enmity, which men bear towards each other… | Book IV, Ch. VII | 7581–7585 |
| R8 | the friendship, or enmity, consequent on the familiarity… | Book IV, Ch. VII | 7595–7598 |
| R9 | For instance, Saturn and Jupiter… | Book IV, Ch. VII | 7625–7628 |
| R10 | Saturn and Mars create contention… | Book IV, Ch. VII | 7628–7629 |
| R11 | It will, however, be necessary to pay still further attention… | Book IV, Ch. VII | 7601–7604 |
| R12 | The part of Fortune is ascertained… | Book III, Ch. XIII, THE NUMBER OF PROROGATORS, AND ALSO THE PART OF FORTUNE | 5450–5453 |

**Ch. VII 正文分段位置**（便于查上下文）：总类 7546–7551；四处与长久友/敌 7552–7572（脚注 7574–7580）；三类来源 7581–7600；行星高低与相位 7601–7612（脚注 7614）；偶发过运 7616–7624；十组两星 7625–7646；强度/落角 7647–7657；仆人段 7658–7674（脚注 [258]：第十二宫）。Book III 福点段 5443–5466（脚注 [144] 起 5467）。

## 2. 四处对照表（逐题填写）

| 盘 | 太阳（星座 + 度分 + 黄经） | 月亮 | 上升 | 福点（公式算） |
|---|---|---|---|---|
| A（用户） |  |  |  |  |
| B（对方） |  |  |  |  |

**数据取得命令（两盘各跑一次；仓库根目录；Windows 带 `-X utf8`）：**

```bash
python -X utf8 tools/paipan.py --date YYYY-MM-DD --time HH:MM --tz TZ \
  --lat LAT --lon LON --place "CITY"
```

回显字段：上升/中天、七政黄经（4 位小数）+ 星座度数、元素、整宫位、东出/西没、6° 容许度相位。**不含福点** → 用第 4 节计算。

## 3. 判定次序表（整宫星座关系）

星座序号：白羊 0、金牛 1、双子 2、巨蟹 3、狮子 4、处女 5、天秤 6、天蝎 7、射手 8、摩羯 9、水瓶 10、双鱼 11。`d = (B 的星座序号 − A 的星座序号) mod 12`。

| d | 关系 | 规则落点 |
|---|---|---|
| 0 | 同星座 | 长久友情条件之一（R4） |
| 2 | 六合（sextile） | 小友情（R6） |
| 3 | 刑（quartile） | 小敌意（R6）；凶星过运时友情受抑 |
| 4 | 三合（trine） | 小友情（R6） |
| 6 | 冲（opposition） | 长久敌意（R5） |
| 1、5、7、11 | 不合意（inconjunct） | 长久敌意（R5） |

**逐条核对（每一处都做，四处为 Sun / Moon / ASC / POF）：**

| 处 | A 星座 | B 星座 | d | 关系 | 备注 |
|---|---|---|---|---|---|
| 太阳 |  |  |  |  |  |
| 月亮 |  |  |  |  |  |
| 上升 |  |  |  |  | 两上升度数差：____°（≤17°？） |
| 福点 |  |  |  |  |  |

**次序判定：**

1. 四处是否**全部同星座**，或**全部/大部分互换位置（counterchanged）**？→ 若是：R4 长久友情（两上升 ≤17° 只作"尤其"加强条件，写出差值）。
2. 否则：四处是否落在**不合意或相冲**？→ 若是：R5 长久敌意。
3. 否则：是否仅以**三合/六合**（小友情）或**刑**（小敌意）成相？→ R6；并注明凶/吉星过运时强弱会变。
4. 都不满足 → 不判长久友/敌；仅按过运段看偶发交情/冲突。

> **counterchanged 的操作化定义（原文未给严格定义，采用时须写明）**：A 的某几处与 B 的某几处呈交叉——例如 A 的太阳星座 = B 的月亮星座，且 B 的太阳星座 = A 的月亮星座；或 A 的上升星座 = B 的福点星座，且 B 的上升星座 = A 的福点星座。按"至少两对交叉"记为"大部分/全部互换"，并在输出中写出你采用的配对与结果。

## 4. 福点计算（R12）

```text
POF = (ASC + 月亮黄经 − 太阳黄经) mod 360
```

在仓库根目录可复跑（Windows 带 `-X utf8`）：

```python
import sys; sys.path.insert(0, 'tools')
from datetime import datetime
from paipan import compute, fmt

def four(date, time, tz, lat, lon, place=''):
    dt = datetime.strptime(f"{date} {time}", "%Y-%m-%d %H:%M")
    d = compute(place, dt, tz, lat, lon)
    p = d['pos']
    pof = (d['asc'] + p['月亮'] - p['太阳']) % 360
    for nm, val in (('太阳', p['太阳']), ('月亮', p['月亮']),
                    ('上升', d['asc']), ('福点', pof)):
        print(nm, f"{val:.4f}°", fmt(val))

four('1994-11-10', '07:30', 8, 28.4546, 117.9686, '江西上饶')
```

**真实回显**：太阳 227.3390°（天蝎 17°20′）；月亮 313.8985°（水瓶 13°54′）；上升 240.0695°（射手 00°04′）；福点 326.6289°（水瓶 26°38′）。

**验算**：`(240.0695 + 313.8985 − 227.3390) mod 360 = 326.6289` → 水瓶 26°38′（`fmt` 四舍五入到分）。若出生时刻只到时段（如辰时），上升/福点标"未校正"。

## 5. 三类来源与十组两星

**三类来源（同章正文，R7–R8）：**

| 熟悉的四处 | 关系来源 | 原文评语 |
|---|---|---|
| 日、月 | 自发意愿（spontaneous wilfulness） | 由此而生的友情最好最牢；敌意最坏最险 |
| 福点 | 利益（profit） | 基于利益 |
| 上升 | 彼此激起的苦乐（pain and pleasure） | 基于苦乐 |
| 全部/大部分四处 | 三类皆立 | — |
| 四处全不 familiar | 三类敌意皆立 | — |

**十组两星过运（同章正文）：**

| 组合 | 交情/冲突缘起 |
|---|---|
| 土 + 木 | 农事或继承的约定而友（R9） |
| 土 + 火 | 自发的争执与背叛（R10） |
| 土 + 金 | 亲族间的友情，易很快转冷 |
| 土 + 水 | 生意、利益或某种秘术/密艺而友 |
| 木 + 火 | 事务方向与官位而友 |
| 木 + 金 | 女性、宗教或神谕之事而友 |
| 木 + 水 | 雄辩、学术与哲思而友 |
| 火 + 金 | 恋情、通奸、淫乱 |
| 火 + 水 | 生意往来中的冒犯或巫术而结怨 |
| 金 + 水 | 技艺、学术、文学或女性而成交 |

**强弱**：过运落在对方四处的角、福点或日月位置 → 更显；离得远 → 不显；伤/利程度看相位星吉凶（同章正文）。**paipan 只算指定时刻的位置，不生成过运日期表**；没有行运表就不写"某日某星入某处"。

**仆人段（Ch. VII 末）**：看第十二宫（evil dæmon 之宫）的星座与主星、与四处的 familiarity、以及过运/冲照。仅作象征参照，不作人事结论。

## 6. 引文回核（可复跑）

归一化：`NFKC → 只保留 ASCII 字母数字 → 小写`；检查每条 R 是否为源文归一化全文的子串：

```bash
python -X utf8 - <<'PY'
import re, unicodedata
from pathlib import Path
src = Path("sources/tetrabiblos-ashmand.txt").read_text(encoding="utf-8")
norm = lambda s: "".join(c for c in unicodedata.normalize("NFKC", s) if c.isascii() and c.isalnum()).lower()
full = norm(src)
text = Path("skills/ptolemy-friends-and-enemies/SKILL.md").read_text(encoding="utf-8")
rsec = text.split("## R：原文锚点",1)[1].split("\n## ",1)[0]
quotes = re.findall(r'^\d+\.\s+"([^"]+)"', rsec, re.M)
print(len(quotes), "quotes;", sum(norm(q) in full for q in quotes), "verbatim hits")
PY
```

## 7. 自查清单

- [ ] 分了文本题 / 单人题 / 双人题；双人题有双方可排盘数据
- [ ] 两盘四处齐全（日/月/上升来自回显，福点来自公式并写算式）
- [ ] 只有日期没有时刻时，没有报上升/福点，四处判读标"不完整"
- [ ] 按"同座/互换 → 不合意/冲 → 三合六合/刑 → 不定"次序判定，并引 R4–R6
- [ ] counterchanged 的定义写明了；17° 只作加强条件
- [ ] 三类来源/十组两星只作象征分类，没有指控动机
- [ ] 没有给真人贴标签、没有替用户做关系决定、没有编过运日期
- [ ] 没有把 servants（第十二宫）段当作一般"敌人"判法
