# tarot-hub 参考工作页

- 主来源：[everyday-tarot.txt](../../../sources/everyday-tarot.txt)（Gail Fairfield, *Everyday Tarot: Using the Cards to Make Better Life Decisions*, Weiser Books 2002）；[pictorial-key-to-the-tarot.txt](../../../sources/pictorial-key-to-the-tarot.txt)（A. E. Waite, *The Pictorial Key to the Tarot*, 1910）
- 配套 skill：[../SKILL.md](../SKILL.md)｜测试题：[../test-prompts.json](../test-prompts.json)｜抽牌工具：[../../../tools/tarot.py](../../../tools/tarot.py)
- 用法：先做“预测→反思”的问题改写，再从路由表选 1 个主路由；只有用户明确要抽牌时才用工具，工具输出只占位置/牌面/正逆位三列。

## 1. 来源地图（R1–R11）

| R | 原句定位（节选） | 书 / 章 | 在 hub 的用途 |
|---:|---|---|---|
| 1 | “insight into the adjustments you can make in the present” | *Everyday Tarot*, Introduction | 把目标定为当下调整 |
| 2 | “There is a difference between insight and prediction.” | *Everyday Tarot*, Introduction | 总边界：反思不是预言 |
| 3 | “The choices are then up to you.” | *Everyday Tarot*, Introduction | 决定权归用户 |
| 4 | “The present is the whole that contains our past and our future.” | *Everyday Tarot*, Ch. 3 | 过去/未来在当下被重新组织 |
| 5 | “their role was to make the final decision” | *Everyday Tarot*, Ch. 9 | 列利弊，不代替决定 |
| 6 | “few readings can reveal a rigid, fixed interpretation of when” | *Everyday Tarot*, Ch. 9 | 不做固定时间预测 |
| 7 | “no card is good or bad in and of itself” | *Everyday Tarot*, Ch. 2 | 牌是中性符号 |
| 8 | “The true Tarot is symbolism” | *The Pictorial Key*, Part 1, Ch. 1 | 塔罗是象征语言 |
| 9 | “symbolical presentations of universal ideas” | *The Pictorial Key*, Part 2, Ch. 1 | 象征承载普遍主题 |
| 10 | “The modes of operation are rather numerous” | *The Pictorial Key*, Part 3, Ch. 6 | 方法多，先选一套 |
| 11 | “the way of simplicity is the way of truth” | *The Pictorial Key*, Part 3, Ch. 6 | 先简单透明，不堆技术 |

## 2. 11 个 skill 路由表

| skill | 什么时候去 | 去了以后第一件事 |
|---|---|---|
| `tarot-hub`（本页） | 总问题、入门、只要抽牌、不知道从哪开始 | 改写问题 + 选主路由 |
| `tarot-choosing-deck` | 选牌、买牌、比较牌面/价值观/手感 | 做候选牌审核表 |
| `tarot-deck-structure` | 78 张结构、大小阿卡纳、四花色、宫廷牌、正逆位约定 | 清点 + 写结构坐标 |
| `tarot-numbers` | 数字 1–10、Ace→King、重复数字、宫廷等级 | 找数字阶段与循环 |
| `tarot-four-suits` | 四花色的领域、数字+花色合读 | 花色领域 + 数字阶段 |
| `tarot-minor-arcana` | 某张小阿卡纳/宫廷牌 | 读单张牌义与边界 |
| `tarot-major-arcana` | 某张大阿卡纳 | 读主题、正逆位与当下问题 |
| `tarot-layouts` | 问题没拆清、要牌阵/设计位置 | 问题清单 → 编号位置图 |
| `tarot-reading-process` | 牌已抽好，要整盘阅读 | 逐牌 → 关联 → 综合 |
| `tarot-ways-to-use` | 日常单牌、梦境、关系对话、决策对话、复盘 | 一种用法 + 记录方式 |
| `tarot-expanding-skills` | 长期练习、笔记、读牌进阶 | 练习计划 |

**路由规则**：主路由 1 个；需要时最多加 1 个辅助；只要抽牌就不路由原子 skill。基础入门默认顺序：结构（`tarot-deck-structure`）→ 选牌（`tarot-choosing-deck`）→ 练习（`tarot-expanding-skills`）。

## 3. `tools/tarot.py` 实参速查

| 参数 | 取值 / 行为 |
|---|---|
| `--seed` | 整数；同 seed 同参数可复现；省略即随机 |
| `--count` | 抽几张，1–78；给了 `--positions` 时以位置数为准，两者数量要一致 |
| `--positions` | 逗号分隔的位置名（位置名内部不要带逗号） |
| `--allow-repeats` | 允许放回；默认不放回 |
| `--upright-only` | 只抽正位；默认支持正逆位，没有 `--reversed` 开关 |
| `--json` | 输出结构化 JSON，便于记录 |

```powershell
# 只要抽牌：固定 seed，三个明确位置，保留正/逆位
python -X utf8 tools/tarot.py --seed 7 --positions "现状,阻力,下一步" --json

# 只抽正位
python -X utf8 tools/tarot.py --seed 7 --positions "现状,阻力,下一步" --upright-only

# 一张
python -X utf8 tools/tarot.py --seed 7 --count 1
```

`--seed 7 --positions "现状,阻力,下一步"` 的文本输出（只作参数核对）：

| position | card | orientation |
|---|---|---|
| 现状 | Six of Cups | upright |
| 阻力 | The Sun (Major Arcana) | reversed |
| 下一步 | Ace of Swords | upright |

**交付规则**：抽牌层只交 `position / card / orientation`；不附牌义、吉凶、未来预测。共抽 78 张时用满牌组，不再多抽；需要放回时必须显式 `--allow-repeats`。

## 4. 工作表 A：问题改写单

| 字段 | 填写 |
|---|---|
| 用户原话（2 句内） |  |
| 具体事实（人/时间/事件/原话） |  |
| 原问题属于（预测 / 读心 / 固定日期 / 选择 / 学习 / 只要抽牌） |  |
| 改写的当下问题（禁止日期与确定结果） |  |
| 我是否在偷偷替用户预言？删掉哪一句 |  |
| 现实安全/专业边界（医疗/法律/财务/暴力/自伤） | 无 / 有 → 转现实支持 |

## 5. 工作表 B：路由与交付单

| 字段 | 填写 |
|---|---|
| 主路由（1 个；只要抽牌则留空） |  |
| 辅助路由（至多 1 个） |  |
| 选它的理由（贴用户事实） |  |
| 本次是否抽牌 | 否 / 是 |
| 抽牌：位置数、位置名、seed、是否只正位 |  |
| 实际命令 |  |
| 抽牌三列（position / card / orientation） | 1. 2. 3. |
| 交接句（走哪个 skill、先做什么） |  |
| 今天/本周可打勾的一件事 |  |
| 需要用户补的信息（最多 2 个问题） |  |

## 6. 回退单

- 触发不清 → 不进入本维度：__________
- 预测/读心 → 改问当下选择：__________
- 工具报错（写明 stderr）→ 修正 count/positions 后重跑：__________
- 主路由不合身 → 改路由到：__________
- 出现高风险 → 现实/专业支持：__________

## 7. 口径备注

- Fairfield 的读法以“选择为中心”，Waite 的文本以象征传统与占卜操作史为主；本包用二者作反思与学习框架，不做未来预测。
- “牌是中性符号”与“逆位不直接等于反义/坏牌”来自 Fairfield；不同流派对逆位有不同约定，遇到分歧时先问用户/牌书采用哪套，再读牌。
- 原书中的牌义、牌阵与计时玩法各有语境；本 hub 不把它们改写成“准确率”或“命定结论”。
