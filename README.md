# hundun（混沌）· Skill

> 女娲造人、仓颉造字、达尔文进化——三术合一：从混沌素材中开天辟地，造出可运行的思维 Skill，并让它持续进化。

**[简体中文](README.md) · [English](README_EN.md)**

**一句话**：一个覆盖 Skill 全生命周期的元技能——**造**（没给素材走女娲网搜路线，给了素材走仓颉路线）、**验**（质量自检 + 对裸模型的两臂盲评实测）、**进**（实跑裁决的优化循环 + 棘轮保留/回滚）、**更**（增量更新与旧版升级）。

---

## 安装

```bash
npx skills add yijiaziL/hundun-skill
```

或在 Claude Code / 任意 Agent Skills 兼容环境（Claude Code、Codex、Cursor、OpenClaw、Hermes 等）中，将本仓库复制到你的 skills 目录：

```bash
git clone https://github.com/yijiaziL/hundun-skill.git
# 把整个目录放进你的 skills 目录（如 .claude/skills/hundun/）
```

安装后直接对话触发：「蒸馏XX」「优化XX skill」「评估我的skills」。

---

## 是什么

hundun 整合了 GitHub 上爆火的三款 Claude Code / Agent Skills 生态的元技能（meta-skill），用一条流水线串起它们的全部能力：

| 术 | 原版仓库 | 能力 |
|---|---------|------|
| **女娲造人** v2 | [alchaincyf/nuwa-skill](https://github.com/alchaincyf/nuwa-skill)（40.3k⭐） | 网搜驱动：先验快照 → 六路采集与封存 → 招式 / 心智模型 / 启发式 / 案例卡 → 两臂盲评验证。衡量标准是「比裸模型多出什么」 |
| **仓颉造字** | [Yeadon8888/cangjie-skill](https://github.com/Yeadon8888/cangjie-skill)（308⭐） | 素材驱动：读用户给的素材，植入认知上下文——信念形成故事、真实决策、失败教训、内在矛盾 |
| **达尔文进化** 3.0 | [alchaincyf/darwin-skill](https://github.com/alchaincyf/darwin-skill)（7.3k⭐） | E0 体检 → E1 读评 → E2 实跑盲评，keep / revert 由实跑计票决定；9 维 rubric 只用于诊断 |

> ⭐ 为 2026-12-13 实时数据；上游仍在活跃演进（nuwa / darwin 本月均有提交）。本仓库 `references/` 下的原版快照已于 2026-12-13 同步至上游最新：nuwa `f6bd92f` / cangjie `3cc1e69` / darwin `92669bd`。

**忠实原则**：合并版的每个环节均整合自原版三份文件；三份原版的完整内容（SKILL.md + references + scripts + templates + examples）原样保留在本 skill 的 `references/` 下，执行中遇到细节分歧以原版为准。**无任何自编的方法论内容。**

---

## 目录结构

```
.reasonix/skills/hundun/
├── SKILL.md                          # 合并版（入口分流 + 创世双路线 / 进化 / 更新升级流程）
├── README.md                         # 本文档
├── references/
│   ├── skill-template.md             # 产物 Skill 的 v3 模板（仓颉原版）
│   ├── research-guide.md             # 素材分块/文件格式/命名规范（仓颉原版）
│   ├── extraction-framework.md       # 提取方法论（仓颉原版）
│   ├── fidelity-scorecard.md         # 产物保真度评分卡（女娲原版）
│   ├── nuwa/                         # 女娲原版（177 文件：SKILL.md + references + scripts + 15 个成品示例；不含宣传素材）
│   ├── cangjie/                      # 仓颉原版（23 文件，含 PG/阿德勒示例与 tests）
│   └── darwin/                       # 达尔文原版（35 文件：rubric 依据 + templates + assets）
├── scripts/                          # 仓颉原版工具，与上游 2026-09-18 版逐字节一致
│   ├── quality_check.py              # 产物 12 项质量自检（仓颉 v3 模板）
│   └── compile-prompt.py             # Skill → API system prompt 编译器（仓颉 v3 模板）
└── tests/
    └── test_tools.py                 # 两个工具的单元测试（仓颉原版，仅调整示例路径）
```

---

## 使用方式

在对话中触发（已安装为 project skill）：

| 你想做什么 | 说 | 走哪条流程 | 产物骨架 |
|-----------|----|-----------|---------|
| 只有一个名字，想蒸馏他的思维 | 「蒸馏芒格」「做一个费曼skill」 | 创世流程·路线 A（女娲 v2，网搜驱动） | 女娲骨架：`SKILL.md` + `references/casebook.md` + `references/voice.md` |
| 手里有素材：书、访谈、PDF、字幕 | 「把这本书蒸馏成思维」「上传素材提取」 | 创世流程·路线 B（仓颉，素材驱动，网搜只补缺口） | 仓颉骨架：单份 `SKILL.md` |
| 只有困惑，没有人名 | 「我想要个思维顾问」 | 最多两轮追问，推荐 2–3 个候选，选定后进路线 A | — |
| 看看哪些 skill 有问题 | 「给所有 skill 体检」 | 进化流程·只跑 E0 体检（零 token） | — |
| 评估 / 打分，不改文件 | 「评估这个 skill」「给它打分」 | 进化流程 Phase 0–2（读评 + 基线实跑） | — |
| 优化已有 skill | 「优化XX skill」「让它进化」 | 进化流程 Phase 0–5，每轮由实跑盲评决定保留或回滚 | — |
| 模型升级或 skill 久未动 | 「复测XX skill」 | 用已存测试集重跑基线，与 `results.tsv` 对比 | — |
| 更新某人的 skill | 「更新XX的skill」「XX最近有新动态」 | 更新流程（只增量，不重做） | 沿用原骨架 |
| 把旧格式 skill 升到女娲 v2 | 「把XX的skill升级到新版」 | 升级流程（复用旧底稿，盲写先验后重提炼） | 女娲骨架 |

两条创世路线**并存，不合并产物**：女娲骨架产出多文件（正文 ≤350 行 + 案例库 + 原话库），仓颉骨架产出单文件；验证门各用各的（路线 A：任务 / 封存题 / 边界三项测试；路线 B：12 项脚本自检 + 3 项人工检查）。

完整的触发词、档位选择、检查点、证据阶梯、反模式黑名单见 `SKILL.md`。

---

## 工具与脚本

三条流程各用各的原版脚本，本仓库没有自编脚本。

### 路线 A 的工具（在 `references/nuwa/scripts/` 下，女娲原版）

```bash
python3 references/nuwa/scripts/merge_research.py <产物目录>       # 采集完，把六路底稿合成调研摘要表
python3 references/nuwa/scripts/quality_check.py <产物目录>        # 成形后，机检女娲骨架的结构与必备件
bash references/nuwa/scripts/download_subtitles.sh <视频网址> [输出目录]   # 取视频字幕作一手材料
python3 references/nuwa/scripts/srt_to_transcript.py <srt> [txt]
```

### 进化流程的工具（`references/darwin/scripts/darwin.py`，达尔文原版）

```bash
python3 references/darwin/scripts/darwin.py check <skill 目录>   # E0 体检，不花 token
python3 references/darwin/scripts/darwin.py pair --a <目录A> --b <目录B> --out <盲评目录> --key <密钥文件> --judges 3 --redact <工作目录>
python3 references/darwin/scripts/darwin.py tally --key <密钥文件> --votes <投票目录>
```

`pair` 随机 A/B 顺序、抹掉路径后交评委盲评；`tally` 按密钥计票并给出 keep / revert 建议。

### 路线 B 的工具（`scripts/` 下，与仓颉上游逐字节一致）

`scripts/` 下是仓颉原版的两个工具，与上游 [Yeadon8888/cangjie-skill](https://github.com/Yeadon8888/cangjie-skill) 2026-09-18 版（commit `51ebd55`）**逐字节一致**，针对仓颉 v3 模板（路线 B 的产物模板）。纯标准库，无第三方依赖（本仓库在 Python 3.13 上验证）。

#### quality_check.py —— 产物质量自检

对生成的 SKILL.md 跑 **12 项检查**：核心结构、信念形成故事、关键决策反思、本人失败、内在矛盾、认知边界、思维习惯、禁止显式步骤、第一人称、红线、表达信号、素材来源。

```bash
python scripts/quality_check.py <SKILL.md路径>
# 例：python scripts/quality_check.py references/cangjie/examples/paul-graham-perspective/SKILL.md
```

逐项打印 PASS/FAIL 与细节，末尾给出通过计数；全部通过退出码 0，否则 1。

#### compile-prompt.py —— Skill → API system prompt 编译器

把为 CLI 设计的 SKILL.md 编译成 API 用的 system prompt：保留认知上下文（信念及形成故事、决策与反思、失败、矛盾、边界）和思维习惯，去掉模板说明等 CLI 专用内容。**只接受完整的仓颉 v3 Skill**，缺少必需 section 会直接报错，不会输出空壳。

```bash
python scripts/compile-prompt.py <SKILL.md路径>               # 打印到标准输出
python scripts/compile-prompt.py <SKILL.md路径> -o prompt.txt  # 写入文件（UTF-8）
```

#### 测试

```bash
python -m unittest tests.test_tools
```

对 `references/cangjie/examples/` 下的成品跑质量门，并验证编译器保留关键内容、拒绝不完整的 Skill。

---

## 与原版三个 skill 的关系

- **不是替代**：三个原版仓库完整保留在 `references/` 下，可直接查阅、对照、回归
- **不是拼接，也不是融合**：合并版只做入口分流和取舍。创世按输入形态分成两条路线——没给素材走女娲 v2，给了素材走仓颉——两套产物骨架并存，各用各的模板和验证门，不产「混合模板」；进化按达尔文 3.0，keep / revert 由实跑盲评计票决定
- **不自编方法论**：每个环节取自原版，原版没覆盖的场景先回原版对应流程推理。上游「关于作者」「版本检查」两节不搬（版本检查改用 `darwin.py check`）

---

## 许可证与致谢

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

- 本项目（含整合层）以 **MIT** 许可发布，版权人：yijiaziL（2026），详见 `LICENSE`
- 整合自三个 MIT 开源项目，版权与许可声明见 `NOTICE`，原版许可文本随 `references/*/LICENSE` 保留：
  - **女娲** alchaincyf/nuwa-skill — Copyright (c) 2026 Huashu (花叔)
  - **仓颉** Yeadon8888/cangjie-skill — Copyright (c) 2026 cangjie-skill contributors
  - **达尔文** alchaincyf/darwin-skill — Copyright (c) 2026 alchaincyf (花叔)
- 致谢：花叔（[alchaincyf](https://github.com/alchaincyf)，女娲/达尔文作者）、[Yeadon8888](https://github.com/Yeadon8888)（仓颉作者）、[titanwings/colleague-skill](https://github.com/titanwings/colleague-skill)（蒸馏思路源头）

---

## 版本状态

- **v2.0.0（2026-12-13）**：按上游新版重写合并版 `SKILL.md`（女娲 2.0.2 / 仓颉 2026-09-18 / 达尔文 3.0.3）。创世拆成两条并存路线——没给素材走女娲 v2，给了素材走仓颉，两套骨架与验证门各自独立；进化换达尔文 3.0，保留或回滚由实跑盲评决定；更新流程补入旧格式升级。反模式黑名单 15 → 23 条。
- **v1.2 / v1.3（2026-12-13）**：`scripts/` 与 `references/` 下三份原版快照对齐上游最新（逐字节一致，增收 `tests/`）。
- **v1.1（2026-08-02）**：runtime 中立化——路径改用 `{skills-dir}` 占位，不再写死单一 runtime。
- **v1.0（2026-08-01）**：三术合一合并版完成。
- 已知未同步（非功能的宣传素材）：nuwa 的 `promo/`、`assets/`（PDF/MP4/GIF）；darwin 的发布视频（4.7MB）与新版 `hero.gif`（8.1MB），快照保留旧版 `hero.gif`。需要时再补。
