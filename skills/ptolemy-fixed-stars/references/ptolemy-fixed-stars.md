# ptolemy-fixed-stars 全表与计算单

- 主来源：`../../../sources/tetrabiblos-ashmand.txt`（Ptolemy, *Tetrabiblos*, trans. J. M. Ashmand），Book I, Ch. IX–XI
- 排盘工具：`../../../tools/paipan.py`（只算七政 + 上升/中天；**不算恒星黄经**）
- 测试题：`../test-prompts.json`
- 用法：纯性质题直接查第 2–4 节；盘面题填第 6 节计算单，星位要另有来源（用户星历/星盘），没有就标 `[待确认]`。

## 1. 原文出处图（R → 源文件行号）

| R | 引文首词 | Book / Ch. | 源文件行号 |
|---|---|---|---|
| R1 | Next in succession, it is necessary to detail… | Book I, Ch. IX, THE INFLUENCE OF THE FIXED STARS | 1708–1711 |
| R2 | The stars in the head of Aries… | Book I, Ch. IX | 1715–1716 |
| R3 | Of the stars in the head, that one of the Hyades… | Book I, Ch. IX | 1723–1724 |
| R4 | The three in the neck are like Saturn… | Book I, Ch. IX | 1743–1744 |
| R5 | is ruddy and more luminous, are similar to Mars… | Book I, Ch. IX | 1786–1787 |
| R6 | that called Spica Virginis… | Book I, Ch. IX | 1754–1755 |
| R7 | The constellations north of the zodiac… | Book I, Ch. X, CONSTELLATIONS NORTH OF THE ZODIAC | 1843–1845 |
| R8 | the bright and ruddy star, called Arcturus… | Book I, Ch. X | 1854–1855 |
| R9 | The influences of the constellations south… | Book I, Ch. XI, CONSTELLATIONS SOUTH OF THE ZODIAC | 1877–1879 |
| R10 | The bright star in the mouth is like Jupiter… | Book I, Ch. XI | 1890–1891 |
| R11 | Those of the greatest magnitude… | Book I, Ch. XI — Ashmand’s note quoting Whalley | 1913–1915 |
| R12 | Likewise such as are in partial conjunction… | Book I, Ch. XI — Ashmand’s note quoting Whalley | 1917–1921 |

章节正文位置：Ch. IX = 1705–1839（十二宫表 1715–1819，脚注 1821–1838）；Ch. X = 1840–1873（北天表 1848–1872）；Ch. XI = 1874–1922（南天表 1881–1905，Whalley 注 1913–1921）。

## 2. 黄道十二宫恒星表（Book I, Ch. IX）

| 星座 | 部位 | 像哪些行星 |
|---|---|---|
| 白羊 | 头部 | 火星、土星（R2） |
| 白羊 | 口部 | 水星，略似土星 |
| 白羊 | 后足 | 火星 |
| 白羊 | 尾部 | 金星 |
| 金牛 | 被切割处（abscission） | 金星，略似土星 |
| 金牛 | 昴星团（Pleiades） | 月亮、火星 |
| 金牛 | 头部毕宿五（Facula；亮而红） | 火星 |
| 金牛 | 头部其余 Hyades | 土星，部分像水星 |
| 金牛 | 角顶 | 火星 |
| 双子 | 双足 | 水星，适度像金星 |
| 双子 | 大腿 | 土星 |
| 双子 | 头上两亮星：Apollo（Castor，先） | 水星 |
| 双子 | 头上两亮星：Hercules（Pollux，后） | 火星 |
| 巨蟹 | 双眼 | 水星，适度像火星 |
| 巨蟹 | 螯 | 土星、水星 |
| 巨蟹 | 胸中星团（Præsepe） | 火星、月亮 |
| 巨蟹 | 星团两侧两星（Asini） | 火星、太阳 |
| 狮子 | 头部两星 | 土星，部分像火星 |
| 狮子 | 颈部三颗 | 土星，略似水星（R4） |
| 狮子 | 之心（Regulus） | 火星、木星 |
| 狮子 | 腰部与尾中亮星 | 土星、金星 |
| 狮子 | 大腿 | 金星，略似水星 |
| 室女 | 头部与南翼顶端 | 水星，略似火星 |
| 室女 | 同翼其余亮星与腰带 | 水星，适度像金星 |
| 室女 | 北翼亮星（Vindemiator） | 土星、水星 |
| 室女 | 角宿一（Spica Virginis） | 金星，部分像火星（R6） |
| 室女 | 足端与衣底 | 水星，适度像火星 |
| 天秤 | 天蝎之爪尖 | 木星、水星 |
| 天秤 | 爪之中部 | 土星，略似火星 |
| 天蝎 | 身体前部亮星 | 火星，部分像土星 |
| 天蝎 | 身中三颗（中央为心宿二 Antares，红而更亮） | 火星，适度像木星（R5） |
| 天蝎 | 尾节 | 土星，部分像金星 |
| 天蝎 | 尾刺 | 水星、火星 |
| 天蝎 | 星云 | 火星、月亮 |
| 人马 | 箭尖 | 火星、月亮 |
| 人马 | 弓与握弓之手 | 木星、火星 |
| 人马 | 面前星云 | 太阳、火星 |
| 人马 | 腰与背 | 木星，适度像水星 |
| 人马 | 双足 | 木星、土星 |
| 人马 | 尾中四边形 | 金星，略似土星 |
| 摩羯 | 双角 | 金星，部分像火星 |
| 摩羯 | 口部 | 土星，部分像金星 |
| 摩羯 | 足与腹 | 火星、水星 |
| 摩羯 | 尾部 | 土星、木星 |
| 水瓶 | 双肩 | 土星、水星 |
| 水瓶 | 左手与面部 | 土星、水星 |
| 水瓶 | 大腿 | 水星较多、土星较少 |
| 水瓶 | 水流 | 土星，适度像木星 |
| 双鱼 | 南鱼头部 | 水星，略似土星 |
| 双鱼 | 鱼身 | 木星、水星 |
| 双鱼 | 鱼尾与南线 | 土星，适度像水星 |
| 双鱼 | 北鱼身与脊骨 | 木星，略似金星 |
| 双鱼 | 北线 | 土星、木星 |
| 双鱼 | 结上亮星 | 火星，适度像水星 |

原书脚注的古今星名：Facula = Aldebaran（毕宿五）；Apollo = Castor；Hercules = Pollux；Regulus = Cor Leonis（轩辕十四）；Antares = Kalb al Akrab / Scorpion’s heart；Procyon = Canis Minor。

## 3. 北天星座表（Book I, Ch. X）

| 星座 | 像哪些行星 |
|---|---|
| Ursa Minor（小熊）亮星 | 土星，略似金星 |
| Ursa Major（大熊） | 火星；尾下星云像月亮、金星 |
| Draco（天龙）亮星 | 土星、火星 |
| Cepheus（仙王） | 土星、木星 |
| Bootes（牧夫） | 水星、土星；大角星（Arcturus）像火星、木星（R8） |
| Corona Borealis（北冕） | 金星、水星 |
| Hercules（Hercules / Kneeler） | 水星 |
| Lyra（天琴） | 金星、水星 |
| Cygnus（天鹅） | 金星、水星 |
| Cassiopeia（仙后） | 土星、金星 |
| Perseus（英仙） | 木星、土星；剑柄星云像火星、水星 |
| Auriga（御夫）亮星 | 火星、水星 |
| Serpentarius（蛇夫） | 土星，适度像金星 |
| Serpens（巨蛇） | 土星、火星 |
| Sagitta（天箭） | 土星，适度像金星 |
| Aquila（天鹰） | 火星、木星 |
| Delphinus（海豚） | 土星、火星 |
| Equus / Pegasus（飞马）亮星 | 火星、水星 |
| Andromeda（仙女） | 金星 |
| Delta / Triangle（三角） | 水星 |

## 4. 南天星座表（Book I, Ch. XI）

| 星座 | 像哪些行星 |
|---|---|
| Piscis Australis（南鱼）口部亮星 | 金星、水星 |
| Cetus（鲸鱼） | 土星 |
| Orion（猎户）肩部 | 火星、水星；其余亮星像木星、土星 |
| Fluvius / Eridanus（波江）最后一颗亮星 | 木星；其余像土星 |
| Lepus（天兔） | 土星、水星 |
| Canis（大犬）口部亮星 | 木星，部分像火星（R10）；其余像金星 |
| Procyon（小犬）亮星 | 水星，略似火星 |
| Hydrus（水蛇）亮星 | 土星、金星 |
| Crater（巨爵） | 金星，略似水星 |
| Corvus（乌鸦） | 火星、土星 |
| Argo（南船）亮星 | 土星、木星 |
| Centaurus（半人马）人身部分 | 金星、水星；马身亮星像金星、木星 |
| Lupus（豺狼）亮星 | 土星，部分像火星 |
| Ara（天坛） | 金星，略似水星 |
| Corona Australis（南冕）亮星 | 土星、木星 |

## 5. 强度说明（Ashmand 脚注引 Whalley；编辑注，非正文）

- 星等越大越有力；在或近黄道者比远离黄道者更强。
- 北纬/北赤纬者影响更大；在天顶者影响更大。
- 与行星部分合相、互成反照（antiscion）、与行星同升同落同上中天、或被行星注视者，力量增加。
- 恒星本身不发光（"of themselves the fixed stars emit no rays"）。

**标注要求**：用到这层规则时写"据 Ashmand 版注引 Whalley（编辑注）"，不要说成托勒密正文。

## 6. 盘面数据与计算单

### 6.1 排盘（只拿七政与角度）

```bash
python -X utf8 tools/paipan.py --date YYYY-MM-DD --time HH:MM --tz TZ \
  --lat LAT --lon LON --place "CITY"
```

Windows 必须 `-X utf8`（否则 GBK 控制台在"月 − 日"一行报 `UnicodeEncodeError`）；缺 `pymeeus` 时用清华镜像安装（见 `docs/排盘与星历.md`）。输出不含恒星黄经。

**样本回显（1994-11-10 07:30 UTC+8，江西上饶）**：上升 240.0695°（射手 00°04′）；中天 157.6903°（处女 07°41′）；太阳 227.3390°（天蝎 17°20′）；月亮 313.8985°（水瓶 13°54′）；水星 207.9962°（天秤 28°00′）；金星 212.6298°（天蝎 02°38′）；火星 141.5873°（狮子 21°35′）；木星 231.3217°（天蝎 21°19′）；土星 338.1930°（双鱼 08°12′）。

### 6.2 逐项填写

| 字段 | 填写 | 来源/公式 |
|---|---|---|
| 恒星 / 星座部位 |  | 用户原话 |
| 书表条目与类比 |  | 第 2–4 节；R 编号 |
| 行星黄经（全部或相关） |  | paipan 回显 |
| 上升/中天 |  | paipan 回显 |
| 恒星黄经 λ*、历元、黄道类型 |  | 用户星盘/星历（**非 paipan**） |
| 与目标行星的角距 d |  | `d = abs((λ* − λp + 180) % 360 − 180)` |
| 接触分层 |  | `<1°` 同度；`1–6°` 辅助（须声明为工作区约定）；`>6°` 不作见证 |
| 强度备注 |  | R11–R12（编辑注） |
| 主题倾向句 |  | 类比性质 + 接触 + 强度 |
| 数据缺口 |  | 无星位/无时刻/无主题等 |

### 6.3 算例（公式演示；星位为假设值）

样本盘（同上）金星 212.6298°、木星 231.3217°。**假设**用户星历给出某颗恒星 λ* = 220.0000°（**仅演示算术，不对应任何真实恒星位置**）：

- 与金星：`abs((220.0000 − 212.6298 + 180) % 360 − 180) = 7.3702°` → 超过 6°，按工作区约定不作接触见证。
- 与木星：`abs((220.0000 − 231.3217 + 180) % 360 − 180) = 11.3217°` → 不作见证。
- 与上升（240.0695°）：`20.0695°` → 不判上升接触。

若用户给出真实星位，把真实数值代入同一公式重算，并在答案中写明星历来源与历元；**不要把本段假设值当作任何恒星的实际位置引用**。

## 7. 引文回核（可复跑）

归一化：`NFKC → 只保留 ASCII 字母数字 → 小写`；检查每条 R 是否为源文归一化全文的子串：

```bash
python -X utf8 - <<'PY'
import re, unicodedata
from pathlib import Path
src = Path("sources/tetrabiblos-ashmand.txt").read_text(encoding="utf-8")
norm = lambda s: "".join(c for c in unicodedata.normalize("NFKC", s) if c.isascii() and c.isalnum()).lower()
full = norm(src)
text = Path("skills/ptolemy-fixed-stars/SKILL.md").read_text(encoding="utf-8")
rsec = text.split("## R：原文锚点",1)[1].split("\n## ",1)[0]
quotes = re.findall(r'^\d+\.\s+"([^"]+)"', rsec, re.M)
print(len(quotes), "quotes;", sum(norm(q) in full for q in quotes), "verbatim hits")
PY
```

## 8. 自查清单

- [ ] 纯性质题没硬要出生信息；盘面题有行星黄经 + 恒星黄经
- [ ] 恒星/部位与书表条目对上了；未列已明说
- [ ] 恒星黄经不是从 paipan 或示例值冒出来的；历元写明
- [ ] 角距按公式算并写出数值；容许度声明为工作区约定
- [ ] 强度用 R11–R12 时标了"编辑注（Whalley）"
- [ ] 没有把性质类比读成疾病、寿数或必然命运
