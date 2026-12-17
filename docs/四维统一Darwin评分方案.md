# 四维统一 Darwin 评分方案（全量基线）

> 适用：西方秘学 30、卜卦占星 16、大六壬 16、奇门遁甲 15，共 **77 个 skill**。四维全部产出并通过门禁后，跑一次全量基线；在此之前不磨单个 skill。
> 口径：`docs/Darwin95分验收细则-v3.md`（权重合计 99，归一 100 制 `Score_100 = Σ(dim×w)/9.9`；九维全 9.5 = 95.00）。

## 一、评分样本（已备全量）

| 维度 | skill 数 | `eval/prompts.json` 题数 | 覆盖 |
|---|---:|---:|---|
| 西方秘学 | 30 | 60（30×2） | 全部 skill，含 `occult-hub` |
| 卜卦占星 | 16 | 32（16×2） | 全部 skill，含 `horary-hub` |
| 大六壬 | 16 | 32（16×2） | 全部 skill，含 `liuren-hub` |
| 奇门遁甲 | 15 | 30（15×2） | 全部 skill，含 `qimen-hub` |
| **合计** | **77** | **154** | 每 skill 2 道独立题 |

题目字段为 `{id, skill, prompt, expected}`；与 skill 目录的 `test-prompts.json` 三类触发用例分开，不得覆盖。每个 skill 的 2 题用于 dim8 全量实测；升级前后用同一批题复测。

## 二、评分前置门（全部满足才开评）

1. 四维全部 skill 与 4 个 hub 已落盘；注册表维度行/计数、hub 概览表、H 节、硬闸门三处、STEP 4 互译表、README/AGENTS 同步。
2. `python tools/dim_check.py` 0 错、`STRICT_SKELETON=1` 0 错、`python tools/verify_citations.py` 三项全 0（含新族 `family()` 映射与 `opencc`）。
3. 四维 154 条 eval prompts 已对照最终 skill 列表核过：每个 skill 恰好 2 条，无缺失/重复；题面不得照抄 skill 自带示例。
4. 记录基线 commit SHA 与 `backups/...sha256` 哈希清单；四维各自的评测目录可写：`distill/<family>/eval/{answers,judges,darwin_scores.tsv,results.tsv}`。

## 三、全量评分方法

1. **静态分（d1–d7、d9）**：对 77 个 skill 逐个打 1–10 分并写理由，禁止 20 个 skill 共用同一组静态分。主评打分；随机抽 ≥20% 由第二位评审复核；同一 skill 若两评相差 ≥1 分，复核并记录终值。保存 `darwin_scores.tsv`（每行一个 skill，d1–d9、raw_99、score_100、eval_mode、notes）。
2. **d8 实测（全 77 个 skill）**：
   - 每个 skill 的 2 道题各自在独立上下文执行「带 skill」与「不带 skill baseline」两组回答；不得用 skill 自带示例或未经验证的 dry_run。
   - 由 **2 位独立子评审**逐 skill 对同一批输出打 d8 1–10 分（看是否完成意图、相对 baseline 是否提升、有无冗余/跑偏）；两位相差 ≥1 分时加第 3 位评审取中位。不得由主评自评。
   - 全部 154 题均为 `full_test`，`dry_run = 0`；答案存 `eval/<family>/answers/`，评审记录存 `eval/<family>/judges/`。
3. **计算**：
   - 单 skill：`score_100 = Σ(dim_i×w_i)/9.9`（原 99 制分可括注）。
   - 维度均分：该维全部 skill（含 hub）的 `score_100` 简单平均。
   - 四维总均分：77 个 skill 的 `score_100` 简单平均；同时列出各维均分与最低 5 个 skill。
   - **不要把紫微 87.51 的 6-skill 抽样分与四维全量均分混成「五维总分」**；如需五维总分，先补紫微 20 个 skill 的全量 d8。
4. **成对比较**：全量基线阶段先完成静态分 + d8 全量；正式改动前后另做 3 位独立评委的同题匿名 A/B 成对比较（至少每维 6 个 skill 含 hub；全量更佳），记录 `answers/`、`judges/`、`results.tsv`；成对比较未过不收口。

## 四、基线后的统一升级决策

1. 按加权提升空间 `w_i×(10−当前分)` 排序各维及 skill 前 10 高收益项；优先 d8（23）、d5（17）、d3/d7（12）、d2（12）。
2. 四维统一跑完基线后再定目标（维持 95 / 降 92 / 降 90）与升级批次，不在紫微单 skill 上反复磨。
3. 每轮只改一个维度、严格涨分才 keep（持平/退步 `git revert`）；≤150% 体积、不改核心用途、不新增未验证依赖；每轮按 v3 模板报前后总分与九项分项变化、评委要点、距目标差距。
4. 提交纪律：每个维度独立 commit；全量基线报告与升级轮次均带 SHA、门禁输出与证据路径。

## 五、交付物清单（操作员完成后）

- `distill/<family>/eval/darwin_scores.tsv`（该维全量 77 行汇总到总表；每个 skill 一行）
- `distill/<family>/eval/baseline_summary.md`（该维均分、分项均值、最低 skill、d8 明细）
- `distill/<family>/eval/answers/`、`judges/`（全量 154 题的回答与评审）
- `docs/四维统一Darwin基线报告.md`（四维均分、总均分、加权短板排序、下一步升级批次）
- `results.tsv` 追加基线行；每个改进轮次附 commit SHA。
