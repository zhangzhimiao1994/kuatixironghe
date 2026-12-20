# 校准命题（forecast-calibrate-claim）速查与工作纸

**原书出处**：Philip E. Tetlock & Dan Gardner, *Superforecasting: The Art and Science of Prediction*（`sources/superforecasting.txt`），Ch.3「Keeping Score」（pp.52~59）。

## §1 Sherman Kent 概率词表（速查对照）

用于把日常弹性词拉到台面、消除「同一句话两头理解」（Ch.3, p.56）：

| 英文原词 | 中文常见对应 | 中心值 | 波动范围 | 常见误解风险 |
|---|---|---|---|---|
| Certain | 确定 / 必然 | 100% | —— | 把高把握误说成 100%，不留意外余地 |
| Almost certain | 几乎确定 / 稳了 | 93% | ±6%（87%~99%） | 事后未发生时易遭「错边谬误」追责 |
| Probable | 可能 / 大概率 | 75% | ±12%（63%~87%） | 不同人理解跨度可达 20%~80%（见 Kent 案例） |
| Chances about even | 差不多 / 五五开 | 50% | ±10%（40%~60%） | 常被当成「不知道」的挡箭牌 |
| Probably not | 大概不会 / 希望不大 | 30% | ±10%（20%~40%） | 容易与「几乎不会」混淆 |
| Almost certainly not | 几乎不会 / 基本没戏 | 7% | ±5%（2%~12%） | 忽略小概率长尾事件 |
| Impossible | 不可能 | 0% | —— | 现实世界极少存在真正 0% |

> **使用规则**：词表只是沟通参照，不是标准答案。数字和文字一样只表达主观估计（Ch.3, p.57），最终数值由预测者本人认定。

## §2 原书核心条目索引

| 主题 | 原书位置 | 核心要点 |
|---|---|---|
| 无时间线荒谬性 | Ch.3, p.52 | 没有截止日的预测会随记忆淡化引发无休止扯皮，无法检验 |
| 关键术语隐含定义 | Ch.3, p.53 | 如 Steve Ballmer「significant market share」，术语不明即不可证伪 |
| 估计的本质 | Ch.3, p.54 | Sherman Kent：「estimating is what you do when you do not know」 |
| Serious possibility 分歧 | Ch.3, p.55 | 同团队对同一词理解从 80:20 到 20:80，方向完全相反 |
| Bay of Pigs「fair chance」 | Ch.3, pp.55~56 | 军方写「fair chance」意指 3:1 失败，总统却误读为偏乐观 |
| 数字只是主观意见 | Ch.3, p.57 | 用数字不是假装客观事实，而是逼出元认知（metacognition） |
| 错边谬误（wrong-side-of-maybe） | Ch.3, pp.57~58 | 70% 没发生不等于「错了」；弹性语言正是用来逃避问责的 |
| 「May」空心词 | Ch.3, p.59 | Niall Ferguson「希腊几天内可能违约」：每个 may 背后都藏着 or may not |
| 有效预测三要素 | Ch.3, p.59 | 明确定义（defined terms）+ 明确时间线（timelines）+ 数字（numbers） |

## §3 实操判断工作纸（命题校准记录卡）

每次将含糊判断转为可检验命题时，逐栏填写并存档：

```text
【校准命题记录卡】
1. 原始说法（raw_claim）：____________________________
2. 命题来源（source_of_claim）：[ ] 自有直觉  [ ] 领导/同事  [ ] 专家/媒体  [ ] 星盘/卦象（仅作来源，不作证据）
3. 揪出的弹性词/空心词：____________________________
4. 改写后的可观察事件（testable_statement）：
   在 【YYYY-MM-DD】 之前，【具体主体】 会 / 不会 发生 【可观察结果】。
5. 事前判定规则（resolution_rule）：
   到期时以 【公开/可查信源】 为准；出现 【具体标志】 判为「发生」，否则判为「未发生」。
6. 用户自填概率（numeric_confidence）：_____% （参考 Kent 词表档位：________）
7. 到期复盘日（review_date）：YYYY-MM-DD
8. 复盘去向：到期前更新或到期后复盘 → 转 forecast-update-postmortem（禁止事后修改第 5 项）
```

## §4 四问速检（过关才存档）

1. **事件清晰吗？** 换一个不认识你的人读，能否看懂「发生」与「没发生」的界线？
2. **日期写死了吗？** 是具体日期/唯一节点，而不是「近期/下半年/迟早」？
3. **口径写死了吗？** 事后是否还有「其实我当初不是这个意思」的逃生口？
4. **数字是你自己填的吗？** 确认不是工具代填，且你接受它只是当下主观估计。
