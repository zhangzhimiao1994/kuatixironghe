# ptolemy-region-familiarity 工作纸：来源映射与核对

## 1. 来源映射（`sources/tetrabiblos-ashmand.txt`）

| 内容 | 出处 | R 锚点 | 说明 |
|---|---|---|---|
| 全民族特性按平行圈/角、相对太阳与黄道的位置分 | BOOK THE SECOND, CHAPTER II | R1 | 逐字核 |
| 南方带（赤道—夏至线）太阳过顶、酷热 | BOOK THE SECOND, CHAPTER II | R2 | 逐字核 |
| 北方带寒湿、肤白直发、身材高大 | BOOK THE SECOND, CHAPTER II | R3 | 逐字核 |
| 温带寒暑有变而不烈 | BOOK THE SECOND, CHAPTER II | R4 | 逐字核 |
| 东方人勇敢、公开（太阳性：东方、昼、阳、右） | BOOK THE SECOND, CHAPTER II | R5 | 逐字核；同章解释 |
| 西方人温和、阴柔、内敛（月亮性：西方、阴、左） | BOOK THE SECOND, CHAPTER II | R6 | 逐字核；同章解释 |
| 每个气候与星座/行星有自然亲缘 | BOOK THE SECOND, CHAPTER II | R7 | 逐字核 |
| 这些特质不必然在每个个体出现，只作一般分布 | BOOK THE SECOND, CHAPTER II | R8 | 逐字核；本 skill 限界句 |
| 四组三方星座、象限、主星/同掌星 | BOOK THE SECOND, CHAPTER III | R9 | 逐字核 |
| 整象限配一组；近“地的中央”叠加对面一组 + 水星 | BOOK THE SECOND, CHAPTER III | R10 | 逐字核；同章还有四象限古地理划分 |
| 沿黄道极线同线的恒星与地区亲缘 | BOOK THE SECOND, CHAPTER IV | R11 | 逐字核 |
| 建城时日月经过的黄道度数，尤重上升点 | BOOK THE SECOND, CHAPTER IV | R12 | 逐字核 |
| 建城日期不可考时，以当政君主/长官命盘天顶替代 | BOOK THE SECOND, CHAPTER IV | — | 原文紧接 R12 后，未入 R 节 |
| CH. III 各国对应与性格断语 | BOOK THE SECOND, CHAPTER III 及表 | — | 原文材料；只能作象征/历史文本，反歧视硬线 |

引用核验口径：NFKC 后只保留 ASCII 字母数字、转小写，R1–R12 每句须为源文件归一化文本的子串。
核验结果：R1–R12 共 12 条全部命中 `sources/tetrabiblos-ashmand.txt`，无未命中。

## 2. 关键表（据 R9、R10 与 CH. III 原文整理）

### 2.1 三方星座与四大象限

| 象限/地区（古地理） | 三方星座 | 主星（因） | 同掌星（方位） |
|---|---|---|---|
| 西北（欧洲 / Celto-galatia） | 白羊·狮子·射手 | 木星（北） | 火星（西） |
| 东南（大亚细亚南部 / 东埃塞俄比亚） | 金牛·处女·摩羯 | 金星（南） | 土星（东） |
| 东北（斯基泰 / 大亚细亚北部） | 双子·天秤·水瓶 | 土星（东） | 木星（北） |
| 西南（利比亚 / 西埃塞俄比亚） | 巨蟹·天蝎·双鱼 | 火星（西） | 金星（南） |

近“地的中央”的部分：叠加对面象限那一组三方星座，并加水星；远离中央的部分只取本象限一组（R10）。

### 2.2 CH. III 表：每星座对应的古代地区（工作用）

| 星座 | 远离地中部的地区 | 近地中部的地区 |
|---|---|---|
| 白羊 | Britain, Galatia, Germany, Barsania | Caelesyria, Idumaea, Judaea |
| 金牛 | Parthia, Media, Persia | Cyclades, Cyprus, Asia Minor |
| 双子 | Hyrcania, Armenia, Mantiana | Cyrenaica, Marmarica, Lower Egypt |
| 巨蟹 | Numidia, Carthage, Africa | Bithynia, Phrygia, Colchis |
| 狮子 | Italy, Apulia, Sicily, Gaul | Phoenicia, Chaldaea, Orychnia |
| 处女 | Mesopotamia, Babylonia, Assyria | Hellas, Achaia, Crete |
| 天秤 | Bactriana, Casperia, Serica | Thebais, Oasis, Troglodytica |
| 天蝎 | Metagonitis, Mauritania, Getulia | Syria, Commagene, Cappadocia |
| 射手 | Tuscany, Celtica, Spain | Arabia Felix |
| 摩羯 | India, Arriana, Gedrosia | Thrace, Macedonia, Illyria |
| 水瓶 | Sauromatica, Oxiana, Sogdiana | Arabia, Azania, Middle Ethiopia |
| 双鱼 | Phazania, Nasamonitis, Garamantica | Lydia, Cilicia, Pamphylia |

说明：以上是原书古代地名。现代国家与这些地名的对应不确定；只能做“大致方位/气候带”的落位，列可能项并标不确定（工作纸约定）。

### 2.3 气候带与东西轴

| 层 | 判据 | 书里的倾向词（象征层） | 出处 |
|---|---|---|---|
| 南方带 | 赤道—夏至线之间（太阳过顶） | 热、黑肤卷发、身材矮小、性情热而急 | CH. II（R2） |
| 北方带 | 北极圈及以北 | 寒湿、肤白直发、身材高大、性冷而野 | CH. II（R3） |
| 温带 | 夏至线与北极圈之间 | 体态匀称、性情良好、聚居社会、有文明习惯；偏南者更勤勉灵巧、更适合学问 | CH. II（R4 及同章） |
| 东 | 太阳性：东方、昼、阳、右 | 勇敢、行事公开 | CH. II（R5） |
| 西 | 月亮性：西方、阴、左 | 温和、阴柔、内敛 | CH. II（R6） |

这些词是公元二世纪文本的分类，不是对今天任何地区居民的事实判断。任何画像都必须并读 R8。

## 3. 取数工作纸（城市锚点 / 当政者天顶）

### 3.1 命令

```bash
python tools/paipan.py --date YYYY-MM-DD --time HH:MM --tz 8 --lat LAT --lon LON --place "城市"
```

依赖：`python -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple pymeeus`。工具不联网。

### 3.2 只抄工具输出，不手填位置

| 锚点类型 | 要读的字段 | 允许报告的条件 | 必须标注 |
|---|---|---|---|
| 建城盘（准到分钟） | 太阳黄经、月亮黄经、上升星座与度数 | 建城日期、时间、时区、经纬度齐全，且古代历法换算已确认 | 数据来源与精度 |
| 建城盘（只到日或时段） | 太阳/月亮黄经（时间只到时段时日月可为星座级） | 只取有把握的层级 | 只到日：不给上升；只到时段：上升标「未校正」 |
| 当政者命盘（无建城日期） | 中天（MC）星座与度数 | 有当政者出生日期、时间、地点 | 这是替代锚点，不是建城盘 |
| 两者皆无 / 历法不确定 / 工具失败 | — | 不报度数 | 明确写“无城市级锚点” |

样例取数核对（`docs/排盘与星历.md` 样例，仅核对工具输出格式，**不是**任何真实城市）：

| 字段 | 输出 |
|---|---|
| 上升 | 射手 00°04′（240.0695°） |
| 中天 | 处女 07°41′（157.6903°） |
| 太阳 | 天蝎 17°20′（227.3390°） |
| 月亮 | 水瓶 13°54′（313.8985°） |

若这张样例盘被当作某城奠基盘，则 R12 的锚点字段为太阳/月亮黄经与上升；但本表不主张它对应任何真实城市。

### 3.3 城市锚点填写表

| 项 | 填入 |
|---|---|
| 城市名 | |
| 建城/当政日期（历法） | |
| 时区、经纬度 | |
| 工具命令 | |
| 太阳黄经/星座 | |
| 月亮黄经/星座 | |
| 上升（仅准点） | |
| 或当政者中天（MC） | |
| 精度/缺口 | |
| 锚点是否成立（是/否/仅条件式） | |

## 4. 核对清单

- [ ] `region_name` 与 `climate_band` 已明确；没把“看看这个地方”当成有地区数据。
- [ ] 气候带结论用 R2–R4，并带 R8 的“不必然在每个个体出现”。
- [ ] 东西轴说明是象征分类，没有写成价值高低或事实评价。
- [ ] 三方星座/象限用 R9；近中央叠加与主从用 R10，没有用叠加替代本象限。
- [ ] 没有把公元二世纪的族群断语当现实事实；没有复述贬义内容做现实评价。
- [ ] 城市锚点来自真实 paipan 输出，或明确写“无城市级锚点”；没有虚构度数。
- [ ] 恒星亲缘缺数据时只写 R11 原则，不编星名度数。
- [ ] 全文用倾向语言，无“天生/必然/注定”。

常见误读 → 回退：
- “某地人天生如何” → 回 R8，改述为象征素材。
- “这个国家就是古书里的某族” → 古地名与现代国界不一一对应；列可能项并标不确定。
- “没有建城日期也能排城市盘” → 回第 3.2 节，留空并标无锚点。
