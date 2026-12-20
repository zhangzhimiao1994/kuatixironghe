# ptolemy-dignities 查表与计算单

- 主来源：`../../../sources/tetrabiblos-ashmand.txt`（Ptolemy, *Tetrabiblos*, trans. J. M. Ashmand）
- 排盘工具：`../../../tools/paipan.py`（说明：`../../../docs/排盘与星历.md`）
- 测试题：`../test-prompts.json`
- 用法：术语题直接查 R 与表；盘面题先跑 paipan（或抄用户给的落座），再逐格填下面的计算单。空格没数据就标 `[待确认]`，不猜。

## 1. 原文出处图（R → 源文件行号）

| R | 引文首词 | Book / Ch. | 源文件行号 |
|---|---|---|---|
| R1 | Those stars which are denominated planetary orbs… | Book I, Ch. XX, HOUSES OF THE PLANETS | 2284–2288 |
| R2 | The triplicity preserves accordance… | Book I, Ch. XXI, THE TRIPLICITIES | 2351–2355 |
| R3 | By day, therefore, the Sun claims… | Book I, Ch. XXI | 2361–2362 |
| R4 | The Moon rules it by night… | Book I, Ch. XXI | 2373 |
| R5 | Saturn rules it by day | Book I, Ch. XXI | 2386 |
| R6 | the Moon by night and Venus by day… | Book I, Ch. XXI | 2397–2398 |
| R7 | his exaltation, therefore, is determined to be in Aries… | Book I, Ch. XXII, EXALTATIONS | 2425–2428 |
| R8 | There are two methods of disposing the terms… | Book I, Ch. XXIII, THE DISPOSITION OF THE TERMS | 2466–2469 |
| R9 | Of these two distributions of the terms… | Book I, Ch. XXIII | 2601–2603 |
| R10 | The lord of the exaltation is placed first… | Book I, Ch. XXIV, THE TERMS ACCORDING TO PTOLEMY | 2630–2632 |
| R11 | The beginnings of the signs… | Book I, Ch. XXV, THE PLACES AND DEGREES OF EVERY PLANET | 2726–2728 |
| R12 | all these imaginary attributes… | Book I, Ch. XXV | 2719–2722 |

章节正文位置（便于查上下文）：Ch. XX = 2281–2345；Ch. XXI = 2346–2415；Ch. XXII = 2416–2462；Ch. XXIII 正文 = 2463–2618（埃及界表 2542–2568、度数和 2570–2572、迦勒底界 2574–2600）；Ch. XXIV 正文 = 2619–2707（托勒密界表 2671–2705）；Ch. XXV = 2708–2740。

> 行号对应 `sources/tetrabiblos-ashmand.txt` 当前版本；如源文件更新，以"归一化后逐字子串"回检为准（见第 6 节）。

## 2. 庙 / 旺查表（Book I, Ch. XX、XXII）

| 行星 | 庙 | 失势 | 旺 | 落 |
|---|---|---|---|---|
| 太阳 | 狮子 | 水瓶 | 白羊 | 天秤 |
| 月亮 | 巨蟹 | 摩羯 | 金牛 | 天蝎 |
| 土星 | 水瓶、摩羯 | 狮子、巨蟹 | 天秤 | 白羊 |
| 木星 | 射手、双鱼 | 双子、处女 | 巨蟹 | 摩羯 |
| 火星 | 白羊、天蝎 | 天秤、金牛 | 摩羯 | 巨蟹 |
| 金星 | 金牛、天秤 | 天蝎、白羊 | 双鱼 | 处女 |
| 水星 | 双子、处女 | 射手、双鱼 | 处女 | 双鱼 |

## 3. 三分性查表（Book I, Ch. XXI）

| 元素 | 星座 | 昼主 | 夜主 | 原文要点 |
|---|---|---|---|---|
| 火 | 白羊、狮子、射手 | 太阳 | 木星 | 火星因与太阳性质相反未列为主（R3） |
| 土 | 金牛、处女、摩羯 | 金星 | 月亮 | R4 |
| 风 | 双子、天秤、水瓶 | 土星 | 水星 | R5 只引昼主；同章："Saturn rules it by day, owing to his condition, and Mercury by night."（此处夹有编者注 [52]） |
| 水 | 巨蟹、天蝎、双鱼 | 金星（与火星同掌） | 月亮（与火星同掌） | R6：原文"the Moon by night and Venus by day … govern it, together with Mars"；有些现代简表把夜主写作火星，用时须注明所用表 |

**昼夜判定**：日间盘 = 太阳在地平线之上；paipan 的整宫位下，太阳在 7–12 宫判日盘，1–6 宫判夜盘。时段输入必须双分支标注。

## 4. 埃及界表（Book I, Ch. XXIII；默认界系）

半开区间 `[起, 止)`，整数起点归新界。

| 星座 | 界序（主星 起°–止°） | 度数和抽查 |
|---|---|---|
| 白羊 | 木 0–6；金 6–12；水 12–20；火 20–25；土 25–30 | 木 6、金 6、水 8、火 5、土 5 |
| 金牛 | 金 0–8；水 8–14；木 14–22；土 22–27；火 27–30 | 金 8、水 6、木 8、土 5、火 3 |
| 双子 | 水 0–6；木 6–12；金 12–17；火 17–24；土 24–30 | 水 6、木 6、金 5、火 7、土 6 |
| 巨蟹 | 火 0–7；金 7–13；水 13–19；木 19–26；土 26–30 | 火 7、金 6、水 6、木 7、土 4 |
| 狮子 | 木 0–6；金 6–11；土 11–18；水 18–24；火 24–30 | 木 6、金 5、土 7、水 6、火 6 |
| 处女 | 水 0–7；金 7–17；木 17–21；火 21–28；土 28–30 | 水 7、金 10、木 4、火 7、土 2 |
| 天秤 | 土 0–6；水 6–14；木 14–21；金 21–28；火 28–30 | 土 6、水 8、木 7、金 7、火 2 |
| 天蝎 | 火 0–7；金 7–11；水 11–19；木 19–27；土 27–30 | 火 7、金 4、水 8、木 8、土 6 |
| 射手 | 木 0–12；金 12–17；水 17–21；土 21–26；火 26–30 | 木 12、金 5、水 4、土 5、火 4 |
| 摩羯 | 水 0–7；木 7–14；金 14–22；土 22–26；火 26–30 | 水 7、木 7、金 8、土 4、火 4 |
| 水瓶 | 水 0–7；金 7–13；木 13–20；火 20–25；土 25–30 | 水 7、金 6、木 7、火 5、土 5 |
| 双鱼 | 金 0–12；木 12–16；水 16–19；火 19–28；土 28–30 | 金 12、木 4、水 3、火 9、土 2 |

各行星在埃及界中的度数合计（源文 2570–2572）：土 57、木 79、火 66、金 82、水 76，合计 360。

## 5. 托勒密界：规则与读表

**规则（Book I, Ch. XXIV，R10 及同章正文）：**

1. 排序依据：旺（exaltation）、三分性、庙；同一宫中有两项权柄的行星排最前；未占双权的凶星排最后。
2. 常规次序：旺主 → 三分性主 → 庙主，按宫序排。
3. 巨蟹、狮子是月亮/太阳的庙，光体不占界：巨蟹首度给火星，狮子首度给土星（同章："Mars, consequently, receives the first degrees in Cancer, and Saturn in Leo"）。
4. 度数：吉星木/金各 7°，凶星土/火各 5°，水星 6°；有双权者加 1°，从单权者减，多从土星、木星减（同章）。
5. 读表：源表在 2671–2705，分两半（白羊–处女、天秤–双鱼），部分格子分两行、含多段，**不要凭 OCR 断行硬读**。可核样张：白羊 = 木 6 → 金 8 → 水 7 → 火 5 → 土 4（0–6、6–14、14–21、21–26、26–30，合计 30）。其余格子若读不稳，标"待核"。

**建议**：没有用户明确要求时一律用埃及界（R9）；要用托勒密界时在答案里写明"按 Ch. XXIV 表，个别格待核"。

## 6. 引文回核（可复跑）

把所有 R 引文做与 `tools/verify_citations.py` 相同的归一化：`NFKC → 只保留 ASCII 字母数字 → 小写`，再检查是否为 `sources/tetrabiblos-ashmand.txt` 归一化全文的子串。快速核对（在仓库根目录）：

```bash
python -X utf8 - <<'PY'
import re, unicodedata
from pathlib import Path
src = Path("sources/tetrabiblos-ashmand.txt").read_text(encoding="utf-8")
norm = lambda s: "".join(c for c in unicodedata.normalize("NFKC", s) if c.isascii() and c.isalnum()).lower()
full = norm(src)
text = Path("skills/ptolemy-dignities/SKILL.md").read_text(encoding="utf-8")
rsec = text.split("## R：原文锚点",1)[1].split("\n## ",1)[0]
quotes = re.findall(r'^\d+\.\s+"([^"]+)"', rsec, re.M)
print(len(quotes), "quotes;", sum(norm(q) in full for q in quotes), "verbatim hits")
PY
```

## 7. 计算单（逐题填写）

| 字段 | 填写 | 依据 |
|---|---|---|
| 题型（术语 / 盘面） |  |  |
| 出生信息或用户给的落座 |  |  |
| paipan 命令与关键回显（复制数字） |  | 工具输出 |
| 昼夜（sect）与依据（太阳在整宫第几宫） |  |  |
| 行星 / 星座 / 度分 |  |  |
| 庙 / 失势 |  | Ch. XX |
| 旺 / 落 |  | Ch. XXII |
| 三分性元素、昼主、夜主、是否在其三分性 |  | R3–R6 |
| 界系（埃及 / 托勒密 / 迦勒底） |  | R8–R9 |
| 界主与起止度；是否在边界 |  | A1 表 / 源表 |
| 权柄项数 + 反证 |  |  |
| 结论（偏有力 / 混合 / 偏无力）+ 数据来源声明 |  |  |

## 8. 真实算例（可复查）

输入：1994-11-10 07:30，UTC+8，上饶（28.4546N, 117.9686E）。命令：

```bash
python -X utf8 tools/paipan.py --date 1994-11-10 --time 07:30 --tz 8 \
  --lat 28.4546 --lon 117.9686 --place 江西上饶
```

回显要点：上升 240.0695°（射手 00°04′）；太阳 227.3390°（天蝎 17°20′，第 12 宫）；月亮 313.8985°（水瓶 13°54′）；水星 207.9962°（天秤 28°00′）；金星 212.6298°（天蝎 02°38′）；火星 141.5873°（狮子 21°35′）；木星 231.3217°（天蝎 21°19′）；土星 338.1930°（双鱼 08°12′）。

- 昼夜：上升射手 → 天蝎为整宫第 12 宫 → 太阳在地平线上 → 日间盘。
- 金星（天蝎 02°38′）：失势；不在旺/落；水象昼主金星 → 在三分性；埃及界天蝎 0–7° → 火星界。合读：1 项权柄（三分性）+ 失势 + 落火星界 → 混合偏弱。
- 水星（天秤 28°00′）：不庙不失势、不旺不落；风象昼主土星 → 不在三分性；埃及界天秤 28–30° → 火星界（起点归新界）。合读：四项皆无 + 落火星界 → 偏弱。
- 木星（天蝎 21°19′）：不庙不失势、不旺不落；水象昼主金星 → 不在三分性；埃及界天蝎 19–27° → 木星界。合读：仅在本星界 → 混合偏弱。

## 9. 自查清单

- [ ] 术语题没有追问出生信息；盘面题有出生信息或落座 + 昼夜
- [ ] 行星位置来自 paipan 回显或用户，未编造
- [ ] 庙/旺/三分性/界逐项填了，未把失势/落漏掉
- [ ] 昼夜依据写了；时段输入给了双分支
- [ ] 界系只选了一套；边界用半开区间；没有用度权
- [ ] 没把权柄强弱说成命好/命坏/必然
