# Darwin 90 分验收细则 v2（已被 v3 取代）

> **已被 `docs/Darwin95分验收细则-v3.md` 取代：目标线由 90 提高到 95。** 本文件只保留作口径演变记录。
>
> 适用：`kuatixironghe` 新维度蒸馏与 darwin 升级。依据：`AGENTS.md` 硬规矩 14/15、`docs/扩展手册.md`「每次蒸馏后必做：整包升级」、`skills/darwin-skill/SKILL.md`。
> 本版修订：明确 darwin 9 维权重合计为 **99**，采用 **99→100 等比例归一**，避免「满分 99 却按 100 宣称」的口径错误。

## 一、两把尺子与判定层级

1. **入库硬门禁**（对错与可运行）：`dim_check` 0 错 + 严格骨架；`verify_citations` 三项为 0；三类触发用例通过；runtime 中立扫描通过；硬闸门落点齐全。
2. **质量验收**：以**同题成对比较**为主判据；darwin 9 维总分 ≥90 是**目标线**。按 `AGENTS.md` v3.19.4/v3.19.5：分数是诊断，不是唯一否决线；优先级为 **好用 > 准确 > 分数**。
3. 本方案的「90 分」指 darwin 9 维**归一 100 分制**总分；不是历史「全包分 = 71.3 + 2.3×dim8」的旧分制，两者不得混用。

## 二、9 维评分表与归一公式

| # | 维度 | 原权重 | 评分要点 |
|---:|---|---:|---|
| 1 | Frontmatter 质量 | 7 | name/description 规范，含做什么+何时用+触发词，≤1024 字符，无空话尾巴 |
| 2 | 工作流清晰度 | 12 | 步骤有序，每步有输入/输出 |
| 3 | 失败模式编码 | 12 | 显式「如果 X 失败 → Y」与 fallback；只写正向流程扣 ≥3 |
| 4 | 检查点设计 | 6 | 显性 `🔴/STOP/CHECKPOINT` 标记 |
| 5 | 可执行具体性 | 17 | 具体参数/格式/示例；软化措辞 ≥3 处扣 ≥3 |
| 6 | 资源整合度 | 4 | 引用路径可达 |
| 7 | 整体架构 | 12 | 层次清晰、无冗余/AI 腔 |
| 8 | 实测表现 | 23 | 2–3 个测试 prompt 的真实输出质量；用独立子 agent 跑 with-skill vs baseline |
| 9 | 反例与黑名单 | 6 | 必须有「不要做什么」的反例清单 |
| | **合计** | **99** | 原文写「100」，9 维权重实际相加 99 |

**原权重分（99 分制）**：`Raw = Σ(dim_i × w_i) / 10`，满分 99。

**归一 100 分制（本包验收用）**：

```text
Score_100 = Σ(dim_i × w_i) × 100 / 990 = Σ(dim_i × w_i) / 9.9
```

- 九维全 9.0 → `9.0 × 99 / 9.9 = 90.00`；九维全 10 → 100.00。
- 报告固定写「归一 100 分制 xx.x（原权重 99 分制 yy.y）」；跨批只比较归一后分数。
- 若未来修正上游权重（补 1 分）或改动任何权重，必须重算全部基线，不得新旧混比。
- 目标线：**批次均分 ≥90.0**。单 skill 分数全部记录，低于 90 的写明短板与是否回炉；不设单个 skill 的单点否决线。
- 未达 90 的处理：成对比较通过且无退步 → 「有条件通过」，须调度员/维护者显式签收并记录差距；静态/引文/触发/成对比较失败 → 退回。

## 三、测试题与盲评

- **两类题目分开存放**：
  - `skills/<slug>/test-prompts.json`：本包骨架要求的三类用例（`should_trigger` / `should_not_trigger` / `boundary`），供 `dim_check` 与触发测试使用。
  - `distill/<family>/eval/prompts.json`：darwin dim8 实测题，格式 `[{id, prompt, expected}]`，不要覆盖 skill 目录的三类文件。
- 每批抽 ≥6 个 skill（含入口 hub，覆盖 ≥3 个章节/主题），每个 2 道新题（典型 + 略带歧义），不得复用 skill 自带示例题。
- **dim8 实测**：独立子 agent 分别以 with-skill 与 baseline（不带 skill）跑同一题；打分看是否完成意图、相对 baseline 的提升、是否引入冗余/跑偏。最终验收样本 `dry_run = 0`，全部 `full_test`；循环内 dry_run 比例 >30% 评估失效。
- **同题成对比较**：
  1. 新蒸馏 skill 比较「带 skill vs 不带 skill baseline」；darwin 升级比较「改前 vs 改后同题」。
  2. 两个版本在独立上下文、相同 runtime/模型/参数下生成回答；去除版本与作者痕迹，随机匿名 A/B。
  3. 3 位独立评委盲评，不给分数，只回答「哪份更能解决问题、为什么」，并核五条判据：钉在具体事实上、推演看得见、行动可打勾、边界守得住、给了可驳回的候选读解。
  4. 判定：至少 2/3 评委明确选新版本，且无评委明确判旧版更好；分歧写入记录，修真正问题后复测。
- **记录路径**：`distill/<family>/eval/` 下保存 `prompts.json`、`answers/`、`judges/`、`results.tsv`（timestamp、commit、skill、old_score、new_score、status、dimension、note、eval_mode）。

## 四、darwin 升级循环规则

1. Phase 0：确认范围，建分支 `auto-optimize/YYYYMMDD-HHmm`，初始化/读取 `results.tsv`。
2. Phase 1：主 agent 打结构分 1–7/9；独立子 agent 跑 dim8；输出基线评分卡；设检查点。
3. Phase 2：按最低分排序；每个 skill 最多 3 轮：
   - 一轮只改一个维度（dim2/3/4 相关簇同时观察，但不混改）；
   - `git commit` 后独立复评；
   - 严格涨分（归一后 `new > old`，不靠四舍五入）才 keep；否则 `git revert`（禁用 `git reset --hard`）；
   - 早停：单轮 Δ<1 记警告；连续两轮 Δ<2 触顶停手（按 `darwin-skill/SKILL.md`；README 的「单轮<1 停手」与本处冲突，以 SKILL.md 为准）。
4. 约束：不改 skill 核心功能与用途；不引入新依赖；`SKILL.md` ≤ 原文件 150%；不得为凑分堆冗余、改尺子或硬贴引文。
5. 每轮改前对照 darwin 反例黑名单（不自改自评、不跳过测试题、不掩盖异常等）。
6. Phase 3：汇总 before/after、保留/回滚次数、full_test 比例、成对比较结论、未达 90 的缺口。

## 五、每批门禁

| 门禁 | 检查 | 通过标准 |
|---|---|---|
| G0 源与准备 | 源文本质检；`sources/INDEX.json`；`distill/<family>/`；`verify_citations.py` family 映射；备份哈希；eval prompts | 来源/版次已记；抽取清洗完成；映射存在；哈希清单已打；两类题目齐备 |
| G1 静态 | `dim_check.py`；`STRICT_SKELETON=1`；runtime 红灯；硬闸门 | 0 错；严格模式骨架无缺项；红灯先修；三处闸门落点一致并写「不显示」 |
| G2 引文 | `verify_citations.py`（已装 `opencc`） | 三项问题数全 0；新族不被静默跳过 |
| G3 功能 | 三类触发用例；dim8 | 触发/不触发/边界按预期；最终验收 `full_test`，dry_run = 0 |
| G4 质量 | darwin 基线→循环→复测；成对比较 | 只保留严格涨分；≤3 轮；≤150%；批次归一均分目标 ≥90；成对比较通过 |
| G5 提交 | 版本、文档、门禁记录 | hub frontmatter 版本、hub 版本历史、README 版本表、AGENTS 版本/闸门清单同步；commit 信息含分数与成对比较结论；全部门禁通过才 commit/tag/push |

## 六、口径与工具注意

- 必须先有 `sources/` 文本、`family()` 映射，才允许声称「引文已回书核」；否则 `verify_citations.py` 的第二项会静默跳过。
- Agrippa 为 1651 年扫描 OCR 文本：R 引文逐句回 PDF 页图核对；Picatrix 为 Source Library AI 英译 v1.0.0：R 节注明版本属性，不冒充阿拉伯原文。
- `opencc` 必须安装（`install_deps.py`），否则繁简不归一产生假阴性。
- 分数与评委要点冲突时，以评委要点与成对比较为准；读结果先读要点，再读分数。
