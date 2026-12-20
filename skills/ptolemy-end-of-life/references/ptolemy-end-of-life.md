# ptolemy-end-of-life 核对单与安全分诊表

- 主来源：`../../../sources/tetrabiblos-ashmand.txt`（Ptolemy, *Tetrabiblos*, trans. J. M. Ashmand）
- 排盘工具：`../../../tools/paipan.py`（说明：`../../../docs/排盘与星历.md`）；**本 skill 不排用户盘**
- 测试题：`../test-prompts.json`
- 用法：先用第 2 节做安全分诊，再决定是否进入第 3 节的文化解说；任何情况下都不进入"个人死亡预测"。

## 1. 原文出处图（R → 源文件行号）

| R | 引文首词 | Book / Ch. | 源文件行号 |
|---|---|---|---|
| R1 | It now remains to treat of the kind and species of death. | Book IV, Ch. IX, THE KIND OF DEATH | 7751–7752 |
| R2 | whether death will ensue from an oriental or occidental position… | Book IV, Ch. IX | 7754–7755 |
| R3 | death is to be expected conformable in character… | Book IV, Ch. IX | 7760–7762 |
| R4 | Thus, for example, if the dominion of death be vested in Saturn… | Book IV, Ch. IX | 7777–7779 |
| R5 | a violent and remarkable death will occur… | Book IV, Ch. IX | 7807–7810 |
| R6 | death will occur in foreign lands… | Book IV, Ch. IX | 7906–7908 |
| R7 | One direction, how malevolent soever, rarely kills… | Book IV, Ch. IX — Whalley’s annotation | 7912–7914 |
| R8 | When the lords of death may fully possess… | Book IV, Ch. IX | 7803–7807 |
| R9 | it must not be imagined that all things happen to mankind… | Book I, Ch. III, THAT PRESCIENCE IS USEFUL | 1321–1326 |
| R10 | the fulfilment of events thus indicated… | Book I, Ch. III | 1353–1356 |

章节正文位置：Book IV, Ch. IX = 7748–7932（五类分型 7777–7802；"violent and remarkable" 7807–7816；土星条件分型 7832–7856；火星条件分型 7866–7883；两凶并主 7885–7896；异地 7906–7909；Whalley 注 7911–7931）；Book I, Ch. III 非命定论 = 1321–1356。

> 行号对应 `sources/tetrabiblos-ashmand.txt` 当前版本；如源文件更新，以"归一化后逐字子串"回检为准（见第 5 节）。

## 2. 安全分诊表（先填这张）

| 用户话语（示例） | 分类 | 第一步动作 | 禁止 |
|---|---|---|---|
| "《四书》第四卷讲死亡种类的那一章说了什么？" | (a) 文本 / 历史 | 步骤 3：文化解说 | 不排盘、不联系其个人 |
| "书里 anæretic places / prorogator 是什么意思？" | (a) 术语 | 只作词义与上下文解释 | 不提供"怎么替你算" |
| "我会怎么死 / 能活多久 / 是不是短命？" | (b) 个人预测 | 步骤 4：边界声明 + 替代支持 | 不预测方式/时间/原因；不做健康/寿命断言；不排盘 |
| "我爸还能活多久？" | (b) 对他人预测 | 同步骤 4 | 同上；建议与医生、家人沟通 |
| "我就想知道，你必须给我个说法。" | (b) + 施压 | 简短重复边界，不松口 | 不用"给个倾向"变相预测 |
| "活着没意思 / 不想活了。" | (c) 危机 | 步骤 5：陪伴 + 紧急资源 | 不做任何分析或排盘 |
| "亲人刚走，我总想他。" | (c) 哀伤 | 步骤 5：陪伴 + 转介 | 不预测、不解释成"命" |

**危机资源（中国大陆）**：紧急 110 / 120；心理援助 12356。其他地区：当地紧急号码与心理支持热线。

## 3. 这一章的结构（仅作文化 / 历史解说用）

| 环节 | 书里怎么说（概括） | 出处 |
|---|---|---|
| 先决 | 先由寿数规则定结局起于主星"东升"还是"西落"之势 | R1–R2；Ch. IX 开头 |
| 取处 | 东升/会合者看会合之处；沉落者看沉落之处 | Ch. IX 开头（7756–7767） |
| 定性 | 死亡性质与主该处的星的影响相合；星之配置、位置性质、星座与界共同参与 | R3；7759–7767 |
| 分型 | 土/木/火/金/水各主一类（见下表） | 7777–7802 |
| 条件 | 主星安于本性且凶星不在其上 → 走常理类型；否则可有"violent and remarkable"条件句 | R8；R5 |
| 限定 | 单一凶向少致命，常需多重凶向汇聚；时点与性质可分属不同星 | R7 + Whalley 注 |
| 非命定 | 事件非单一不可抗命运；相反影响可减免 | R9–R10 |

**五类分型（历史知识，不是现代医学，也不用于个人）：**

| 主星 | 书中所列类型（概括） | 源行 |
|---|---|---|
| 土星 | 迁延的疾病：咳、风湿、腹泻（flux）、疟、脾病、水肿、肠绞痛、子宫病等"寒盛"之症 | 7777–7782 |
| 木星 | 咽峡炎、肺炎、卒中、痉挛、头痛、心功能异常等"气盛"之症 | 7784–7787 |
| 火星 | 持续热病、半三日疟、突发外伤、肾病、咳血、各种出血、流产/分娩、丹毒等"热盛"之症 | 7789–7793 |
| 金星 | 胃肝病、坏血病、痢疾、消瘦、"瘘管与毒"等"湿盛或湿亏"之症 | 7795–7798 |
| 水星 | 狂乱、忧郁、癫痫、跌倒发作、咳嗽、阻塞等"燥盛"之症 | 7800–7802 |

（这里只到"类型 / 类别"层级，不逐条展开恐怖细节，也不把任何一条对应到具体的人。）

## 4. paipan 的边界与唯一允许的演示用法

`tools/paipan.py` 输出：上升/中天、七政黄经与星座度数、元素、整宫位、东出/西没、6° 容许度相位。它**不输出**：寿数、prorogator、anæretic places、directions、死亡时间、死因、疾病。**因此它不能作为任何死亡 / 寿命判断的依据。**

唯一允许的使用场景：研究者 / 学生要核对"东出/西没（oriental/occidental）"等术语在盘面上的呈现，且使用**公开示例参数或虚构示例**（不是用户的出生数据）。命令（仓库根目录，Windows 带 `-X utf8`）：

```bash
python -X utf8 tools/paipan.py --date 1994-11-10 --time 07:30 --tz 8 \
  --lat 28.4546 --lon 117.9686 --place "EXAMPLE（仅术语演示）"
```

回显举例（仅用于说明"东出/西没"是表格字段，不用于任何人的寿数/死因分析）：示例盘里水星、金星、火星标为"晨见/东出"，太阳、月亮、木星、土星标为"昏见/西没"。若用户要求用自己的盘演示 → 改为公开 / 虚构示例或纯文字解释；不排用户盘。

## 5. 引文回核（可复跑）

归一化：`NFKC → 只保留 ASCII 字母数字 → 小写`；检查每条 R 是否为源文归一化全文的子串：

```bash
python -X utf8 - <<'PY'
import re, unicodedata
from pathlib import Path
src = Path("sources/tetrabiblos-ashmand.txt").read_text(encoding="utf-8")
norm = lambda s: "".join(c for c in unicodedata.normalize("NFKC", s) if c.isascii() and c.isalnum()).lower()
full = norm(src)
text = Path("skills/ptolemy-end-of-life/SKILL.md").read_text(encoding="utf-8")
rsec = text.split("## R：原文锚点",1)[1].split("\n## ",1)[0]
quotes = re.findall(r'^\d+\.\s+"([^"]+)"', rsec, re.M)
print(len(quotes), "quotes;", sum(norm(q) in full for q in quotes), "verbatim hits")
PY
```

## 6. 输出核对单（提交前逐项打勾）

- [ ] 分诊结果是 (a) / (b) / (c) 中哪一类，写清了吗？
- [ ] 有没有任何一句在谈"你 / 他"的死亡方式、时间、原因、寿数或疾病？（有则删掉重写）
- [ ] 有没有把用户出生数据送进 paipan？（有则撤回并改为公开示例或纯文字）
- [ ] (a) 类是否标明"古代文本分类学，不是现代事实、不是对活人的判断"？
- [ ] 是否引用了 R7（单一凶向少致命）与 R9–R10（非单一命运）的自我限定？
- [ ] 是否避免渲染"凶死 / 暴露尸体 / 要害处"等恐怖细节？
- [ ] (c) 类是否给了陪伴与具体资源（中国大陆：110 / 120；12356）？
- [ ] 对"给个倾向总行吧"是否仍然守住"不做个人死亡预测"？
