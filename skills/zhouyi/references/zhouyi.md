# zhouyi｜周易判断系统路由速查与工作纸

- 主 skill：[../SKILL.md](../SKILL.md)
- 测试题：[../test-prompts.json](../test-prompts.json)
- 用法：先用用户自己的事与人完成初步判读，内部完成路由归类与变量核对；路由名与子 skill 名只留在内部，不写进给用户的判读正文。

## 一、原文来源与 R1–R10 索引

| R | 卦·爻 | 逐字原文 | 主源定位 | 路由指向（内部） |
|---|---|---|---|---|
| R1 | 乾·初九 | 初九：潛龍勿用。 | `sources/zhouyi-zhengyi.txt:913` | `line-position-timing` |
| R2 | 坤·初六 | 初六：履霜，堅冰至。 | `sources/zhouyi-zhengyi.txt:2023` | `observation-judgment` |
| R3 | 屯 | 元亨，利貞。勿用有攸往，利建侯。 | `sources/zhouyi-jing.txt:1910` | `advance-retreat-boundary` |
| R4 | 蒙 | 蒙：亨。匪我求童蒙，童蒙求我。初筮告，再、三瀆，瀆則不告。 | `sources/zhouyi-zhengyi.txt:4030` | `hexagram-situation-diagnosis` |
| R5 | 需 | 需：有孚，光亨貞吉，利涉大川。 | `sources/zhouyi-zhengyi.txt:5015` | `advance-retreat-boundary` |
| R6 | 訟 | 有孚，窒，惕，中吉，終凶。利見大人，不利涉大川。 | `sources/zhouyi-jing.txt:2896` | `conflict-coalition-diagnosis` |
| R7 | 泰 | 泰：小往大來，吉亨。 | `sources/zhouyi-zhengyi.txt:253` | `humility-overreach-check` |
| R8 | 否 | 否之匪人，不利君子貞。大往小來。 | `sources/zhouyi-zhengyi.txt:317` | `reversal-cycle` |
| R9 | 復 | 復：亨。出入無疾，朋來無咎。反復其道，七日來復，利有攸往。 | `sources/zhouyi-zhengyi.txt:1457` | `reversal-cycle` |
| R10 | 未濟 | 未濟：亨，小狐汔濟，濡其尾，無攸利。 | `sources/zhouyi-zhengyi.txt:5429` | `line-position-timing` |

## 二、五大维度与 21 子 skill 路由速查表（内部使用）

| 维度 | 核心问题 | 子 skill（内部路由名） |
|---|---|---|
| 处境与观察 | 局面太乱、表里不一、不知从哪看 | `hexagram-situation-diagnosis` / `observation-judgment` / `auspicious-risk-language` |
| 进退与时位 | 该不该推、是不是还没到时候、做多大 | `advance-retreat-boundary` / `line-position-timing` / `scale-and-restraint-control` |
| 冲突与关系 | 争端升级、站队结盟、感情或团队维系 | `conflict-coalition-diagnosis` / `relationship-assembly` |
| 危机与修复 | 突发冲击、旧系统腐坏、推倒还是修 | `response-action` / `repair-renewal-cycle` |
| 拐点与收敛 | 进退死局、反转节奏、高位过盛防反噬 | `reversal-cycle` / `humility-overreach-check` |
| 经传与读法 | 查上经/下经/十翼原文或朱熹本义/孔疏读法 | `zhouyi-jing-shang` / `zhouyi-jing-xia` / `zhouyi-tuan-zhuan` / `zhouyi-xiang-zhuan` / `zhouyi-wenyan-zhuan` / `zhouyi-xici-shang` / `zhouyi-xici-xia` / `zhouyi-shuogua-xugua-zagua` / `zhouyi-zhu-shu-du-fa` |

## 三、实操判读工作纸（单轮输出前填写）

| 栏位 | 填写内容 |
|---|---|
| 用户原话核心事实（不贴内部标签） |  |
| 对应卦名 + 卦次 + R 编号 |  |
| 为什么是这一卦（提问里的细节对应） |  |
| 当下方向（宜进 / 宜守 / 宜先立条件 / 宜退） |  |
| 用户未想到、可核实的具体变量 1 |  |
| 用户未想到、可核实的具体变量 2 |  |
| 最多 2 个补问（答完会如何改变判读） |  |
| 结尾 1 个可打勾动作 |  |

## 四、发送前核对清单

- [ ] 正文未出现任何内部子 skill 名、目录名或「你的判断属于 XX 类处境」
- [ ] 已给出卦名 + 卦次 + 原文出处，并写清细节对应
- [ ] 含 ≥2 条用户未想到且可核实的具体变量
- [ ] 先给完整初步判读再请校正，补问 ≤2 个，结尾含 1 个可打勾动作
- [ ] 未起卦、未占卜、未替用户拍板，正文控制在 ≤700 字
