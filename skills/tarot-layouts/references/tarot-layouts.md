# tarot-layouts 参考工作页

- 主来源：[`../../../sources/everyday-tarot.txt`](../../../sources/everyday-tarot.txt)（*Everyday Tarot*，Gail Fairfield，Weiser Books 2002，Ch. 7 “Designing a Layout”、Ch. 9 “Ways to Use the Cards”）；[`../../../sources/pictorial-key-to-the-tarot.txt`](../../../sources/pictorial-key-to-the-tarot.txt)（*The Pictorial Key to the Tarot*，A. E. Waite，1910，Part 3, Ch. 7–8）
- 配套 skill：[`../SKILL.md`](../SKILL.md) ｜ 测试题：[`../test-prompts.json`](../test-prompts.json) ｜ 抽牌工具：[`../../../tools/tarot.py`](../../../tools/tarot.py)
- 用法：先做“一、来源地图”确认每条依据，再用“三、牌阵设计工作纸”从问题走到编号牌阵，最后用“五、抽牌记录”运行脚本。空白写“未知”。本页是反思与选择工具，不做预测。

## 一、来源地图（R1–R12）

| R | 原文（与 SKILL.md 一致） | 书 / 章 | 在本 skill 里的用途 |
|---:|---|---|---|
| 1 | "When using the Tarot, you will define your questions through the card layout pattern that you use: this is the map of the reading you've decided to do." | *Everyday Tarot*, Ch. 7 "Designing a Layout" | 牌阵 = 问题的地图 |
| 2 | "Each card answers one of the questions you are asking." | *Everyday Tarot*, Ch. 7 "Designing a Layout" | 每个位置对应一个问题 |
| 3 | "The plan can be as simple as one card if your question is brief and well-defined." | *Everyday Tarot*, Ch. 7 "Designing a Layout" | 最少可以只抽 1 张 |
| 4 | "Since your layout is a map of your questions, you begin the layout design process by identifying and exploring what you want to know." | *Everyday Tarot*, Ch. 7 "Designing a Layout" | 从“想知道什么”开始脑暴 |
| 5 | "Once you are clear on what you want to find out, put the questions in some kind of order." | *Everyday Tarot*, Ch. 7 "Designing a Layout" | 给问题排序、增删 |
| 6 | "The last step in the design process is to number the layout positions." | *Everyday Tarot*, Ch. 7 "Designing a Layout" | 最后一步：编号 |
| 7 | "Follow the order in which you plan to lay out and read the cards." | *Everyday Tarot*, Ch. 7 "Designing a Layout" | 编号 = 摆牌与读牌顺序 |
| 8 | "The future is always a probability." | *Everyday Tarot*, Ch. 7 "Designing a Layout" | 未来位置是概率 |
| 9 | "It is based on the current present and the choices and decisions the person makes." | *Everyday Tarot*, Ch. 7 "Designing a Layout" | 走向取决于当下与选择 |
| 10 | "So, you are not telling your readee what WILL happen, you are telling her what is LIKELY to happen given the present situation." | *Everyday Tarot*, Ch. 7 "Designing a Layout" | 只能说“可能”，不说“一定” |
| 11 | "This mode of divination is the most suitable for obtaining an answer to a definite question." | *The Pictorial Key to the Tarot*, Part 3, Ch. 7 "An Ancient Celtic Method of Divination" | Waite：先有明确问题 |
| 12 | "Before beginning the operation, formulate your question definitely, and repeat it aloud." | *The Pictorial Key to the Tarot*, Part 3, Ch. 8 "An Alternative Method of Reading the Tarot Cards" | 开始前把问题说清 |

> 引文按“只留 ASCII 拉丁字母与数字、忽略大小写、空白与标点”的规则回核两个源文本，逐条命中。

## 二、两本书在本 skill 的分工

| 书 | 关键贡献 | 用到的章节 |
|---|---|---|
| *Everyday Tarot*（Fairfield） | 牌阵设计五步（脑暴→排序→画图→配牌数→编号）；开放问句；Significator / Another Person / Key Factor / Future 四个特别位置；Ch. 9 的 What's Happening Now?、Past-Present-Future、Six-Card Focus、Clarifying Options 等现成牌阵 | Ch. 7、Ch. 9 |
| *The Pictorial Key to the Tarot*（Waite） | 先确定一个明确问题；凯尔特十字法的 Significator 与位置结构；把问题明确说出后再操作 | Part 3, Ch. 7–8 |

> 说明：Waite 的凯尔特十字法按性别、年龄、发色、眼色选 Significator，是其 1910 年文本中的历史做法；本工作页仅借用“先明确问题、设置焦点”，不采用外貌/性别定型。Fairfield 在 Ch. 7 将 Significator 改写为“今天的我/此刻的态度”。

## 三、牌阵设计工作纸

### A. 从处境到主问题

| 项目 | 填写 |
|---|---|
| 具体处境（时间/人物/事件，1–2 句） |  |
| 我原先想问的问题（原话） |  |
| 这是预测式还是选择式？ | 预测式 / 选择式 / 混合 |
| 改写后的主问题（开放、选择中心） |  |
| 我真正能控制的部分 |  |
| 我需要核实的事实（不是猜对方心思） |  |
| 风险边界（是否涉及医疗/法律/投资/危机？） | 否 / 是 → 转现实专业意见 |
| seed（默认当天日期或用户指定） |  |

**改写示例**

| 原问法 | 改写后 |
|---|---|
| 他会不会回来？ | 这段关系里我有哪些事实、我在等待什么、我可以选择怎样回应？ |
| 这次会不会上岸？ | 我目前准备到哪一步、哪些资源可用、接下来两周能补什么？ |
| 哪个 offer 一定成功？ | 两个选项各自的代价与资源是什么、我愿意承担哪一类代价？ |
| 他是不是在骗我？ | 我观察到哪些不一致、我需要直接核实哪一句、如何表达我的界限？ |

### B. 问题清单（脑暴 6–10 条）

| 类别 | 候选问题 | 保留/合并/删除 |
|---|---|---|
| 事实/处境 |  |  |
| 内在（担心/看重/回避） |  |  |
| 资源 |  |  |
| 阻碍 |  |  |
| 可控一步 |  |  |
| 对方/关系（只限用户愿意核对，不读心） |  |  |
| 走向（如保留，必须写“按现状的概率”） |  |  |

### C. 最终位置表（1–6 张；超过 6 张写明理由）

| 编号 | 位置名 | 这个位置要回答的问题 | 牌数 | 为什么保留它 |
|---:|---|---|---:|---|
| 1 |  |  |  |  |
| 2 |  |  |  |  |
| 3 |  |  |  |  |
| 4 |  |  |  |  |
| 5 |  |  |  |  |
| 6 |  |  |  |  |

**检查**：每格只问一件事；没有“他爱不爱我/他是不是坏人”这类读心或贴标签；未来/走向位置标了“概率/按现状”；编号连续；已与用户核对确认。

### D. 编号牌阵图（选一种画法）

- 线性：`1 → 2 → 3 → 4 → 5`
- 三角/菱形（示例）：
  ```text
        1
     2     3
        4
        5
  ```
- 三张快照（What's Happening Now? 的简化）：
  ```text
  [1 现状性质]   [2 我的态度]   [3 要记住的事]
  ```
- 形状自由；编号必须与摆放、读牌顺序一致。

### E. 位置库（从 Ch. 7 改写为中文问句）

- 我/当下：此刻的我；我面对这件事的状态；我意识到的；我尚未意识到的；我的想法；我的感受；我的视角；我真正想要的。
- 他人/关系：对方在这件事里的影响；对方可能的需要（仅作用户愿意核对的假设）；我在对方生活里扮演的角色；对方在我生活里扮演的角色；我们关系的基本样貌。
- 选项/处境：维持现状的好处/代价；选择这条路的好处/代价；什么导致现在；这件事的根基；什么支持我；什么阻挡我；下一步可试什么；短期可能走向；长期可能走向。
- 聚焦：关键提醒（Key Factor）；我需要记住的事；我真正担心的是什么；我已有的资源；我可以核实的事实。
- 现成牌阵（Ch. 9）：What's Happening Now?（3）；Past-Present-Future（3，第 3 位为可能走向）；Six-Card Focus（6）；Clarifying Options（每选项 9）。要了解原位置全文，查 Ch. 9。

## 四、抽牌与记录（只出牌面）

从包根目录运行。`--positions` 内用英文逗号分隔，数量必须与位置数一致；默认不放回、可正可逆。

```bash
python -X utf8 tools/tarot.py --seed 20261220 --positions "我真正担心的是什么,我已有的资源,可选做法A的代价,可选做法B的代价,下周可试的一步"
```

实跑输出（seed 20261220）：

```text
seed: 20261220
cards: 5

1. [我真正担心的是什么] King of Pentacles — upright
2. [我已有的资源] Justice (Major Arcana) — upright
3. [可选做法A的代价] Five of Pentacles — reversed
4. [可选做法B的代价] The Hanged Man (Major Arcana) — reversed
5. [下周可试的一步] Two of Cups — upright

说明：这里只列出牌面与位置，不作预测，也不替用户做决定。
```

**记录表（只填这三列 + seed）**

| 编号 | 位置 | 牌 | 正逆位 |
|---:|---|---|---|
| 1 | 我真正担心的是什么 | King of Pentacles | upright |
| 2 | 我已有的资源 | Justice (Major Arcana) | upright |
| 3 | 可选做法A的代价 | Five of Pentacles | reversed |
| 4 | 可选做法B的代价 | The Hanged Man (Major Arcana) | reversed |
| 5 | 下周可试的一步 | Two of Cups | upright |

- 抽牌步骤到这里为止：**只列牌面、位置、正逆位**。需要解读时，把上表交给 [`../../tarot-reading-process/SKILL.md`](../../tarot-reading-process/SKILL.md) 或按该流程处理。
- 如果用户已抽实体牌：照抄牌名/位置/正逆位，不用脚本重抽。
- 如果行数或位置对不上：检查逗号数量，去掉多余的 `--count`，重跑；不手改牌面。

## 五、常见问题快速处理

| 情况 | 处理 |
|---|---|
| “他会不会回来/什么时候结婚？” | 改写成“我观察到什么/我还能选择怎样回应/下一步可核实什么”；坚持要预言 → 停 |
| 用户只有模糊焦虑 | 先用 3 张 `What's Happening Now?`（现状性质/我的态度/要记住的事） |
| 问题超过 6 个 | 留 3–4 个最相关的，其余列入“下次另开一局”清单 |
| 位置出现双管问题 | 拆开；拆完超 6 张就删次要项或分两局 |
| 现成牌阵不贴合 | 改名 1–2 个位置并说明理由；不用硬凑 10 张 |
| 抽出的牌不满意 | 不重抽换好运；首次 seed 记录保留，重抽另开新局并写明原因 |
| 用到他人/不在场的人 | 不读心、不贴人格标签；只写用户观察、核实与表达 |
| 涉及疾病、官司、投资、胎儿性别 | 停；转现实专业意见，不拿牌阵断结果 |

## 六、自检清单

- [ ] 我复述了具体处境，并得到用户对主问题的确认？
- [ ] 问题已从预测式改成开放/选择式？
- [ ] 位置 1–6 个、编号连续、每格只问一件事？
- [ ] 未来/走向位置标了“按现状的概率，不是定数”？
- [ ] 抽牌表只有位置/牌/正逆位，seed 可复现？
- [ ] 没有按性别/年龄/外貌选 Significator，也没有替人做决定？
- [ ] 遇到预测执念或高风险问题，停在 STOP 并给出替代路径？
