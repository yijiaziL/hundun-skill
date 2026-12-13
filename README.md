# hundun（混沌）· Skill

> 女娲造人、仓颉造字、达尔文进化——三术合一：从混沌素材中开天辟地，造出可运行的思维 Skill，并让它持续进化。

**[简体中文](README.md) · [English](README_EN.md)**

**一句话**：一个覆盖 Skill 全生命周期的元技能——**造**（蒸馏人物/主题的思维成 Skill）、**验**（9 维质量评审 + 效果实测）、**进**（自主优化循环 + 棘轮回滚）、**更**（增量更新）。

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
| **女娲造人** | [alchaincyf/nuwa-skill](https://github.com/alchaincyf/nuwa-skill)（40.3k⭐） | 从人名/主题蒸馏思维框架：心智模型、决策启发式、表达 DNA、诚实边界 |
| **仓颉造字** | [Yeadon8888/cangjie-skill](https://github.com/Yeadon8888/cangjie-skill)（308⭐） | 从素材植入认知：信念形成故事、真实决策、失败教训、内在矛盾（女娲的 15 度升级） |
| **达尔文进化** | [alchaincyf/darwin-skill](https://github.com/alchaincyf/darwin-skill)（7.3k⭐） | 9 维 rubric 质量评估 + hill-climbing 自主优化 + paired 棘轮保留/回滚 |

> ⭐ 为 2026-12-13 实时数据；上游仍在活跃演进（nuwa / darwin 本月均有提交）。本仓库 `references/` 下的原版快照已于 2026-12-13 同步至上游最新：nuwa `f6bd92f` / cangjie `3cc1e69` / darwin `92669bd`。

**忠实原则**：合并版的每个环节均整合自原版三份文件；三份原版的完整内容（SKILL.md + references + scripts + templates + examples）原样保留在本 skill 的 `references/` 下，执行中遇到细节分歧以原版为准。**无任何自编的方法论内容。**

---

## 目录结构

```
.reasonix/skills/hundun/
├── SKILL.md                          # 合并版（入口分流 + 创世/进化/更新流程）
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

| 你想做什么 | 说 | 走哪条流程 |
|-----------|----|-----------|
| 蒸馏一个人的思维方式 | 「蒸馏芒格」「做一个费曼skill」 | 创世流程（Phase 1-8） |
| 把一份素材变成思维 | 「把这本书蒸馏成思维」「上传素材提取」 | 创世流程·素材驱动模式（仓颉路径） |
| 优化已有 skill | 「优化XX skill」「这个skill怎么样」 | 进化流程（Phase E，达尔文） |
| 评估 skill 质量 | 「评估我的skills」「skill评分」 | 进化流程·仅评估 |
| 更新某人的 skill | 「更新XX的skill」 | 更新流程（增量） |

完整的触发词、档位选择、检查点、反模式黑名单见 `SKILL.md`。

---

## scripts 工具

`scripts/` 下是仓颉原版的两个工具，与上游 [Yeadon8888/cangjie-skill](https://github.com/Yeadon8888/cangjie-skill) 2026-09-18 版（commit `51ebd55`）**逐字节一致**，针对仓颉 v3 模板（本项目创世流程的默认产物模板）。纯标准库，无第三方依赖（本仓库在 Python 3.13 上验证）。

### quality_check.py —— 产物质量自检

对生成的 SKILL.md 跑 **12 项检查**：核心结构、信念形成故事、关键决策反思、本人失败、内在矛盾、认知边界、思维习惯、禁止显式步骤、第一人称、红线、表达信号、素材来源。

```bash
python scripts/quality_check.py <SKILL.md路径>
# 例：python scripts/quality_check.py references/cangjie/examples/paul-graham-perspective/SKILL.md
```

逐项打印 PASS/FAIL 与细节，末尾给出通过计数；全部通过退出码 0，否则 1。

### compile-prompt.py —— Skill → API system prompt 编译器

把为 CLI 设计的 SKILL.md 编译成 API 用的 system prompt：保留认知上下文（信念及形成故事、决策与反思、失败、矛盾、边界）和思维习惯，去掉模板说明等 CLI 专用内容。**只接受完整的仓颉 v3 Skill**，缺少必需 section 会直接报错，不会输出空壳。

```bash
python scripts/compile-prompt.py <SKILL.md路径>               # 打印到标准输出
python scripts/compile-prompt.py <SKILL.md路径> -o prompt.txt  # 写入文件（UTF-8）
```

### 测试

```bash
python -m unittest tests.test_tools
```

对 `references/cangjie/examples/` 下的成品跑质量门，并验证编译器保留关键内容、拒绝不完整的 Skill。

---

## 与原版三个 skill 的关系

- **不是替代**：三个原版仓库完整保留在 `references/` 下，可直接查阅、对照、回归
- **不是拼接**：合并版把三条流程整合进统一入口（Phase 0 分流），产物模板融合女娲框架 + 仓颉认知植入，验证门叠加三套检查
- **补全记录**：合并版初稿遗漏的原版环节已全部补回——女娲 Phase 1.5 调研 Review 检查点、失败模式降级表（7 条 if-then）、达尔文 Phase 2.5 探索性重写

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

- **v1.3（2026-12-13）**：`references/` 三份原版快照由 2026-08 版同步至上游最新——女娲 `f6bd92f`（v2.0.x，SKILL.md 重写，快照 136→177 文件）、仓颉 `3cc1e69`（22→23，收入 tests）、达尔文 `92669bd`（3.0.3，37→35）。同步后逐文件核对 git blob 哈希，与上游一致；根目录 `references/fidelity-scorecard.md` 同步为女娲最新版。**合并版 `SKILL.md` 的流程此时仍按女娲 v1 / 达尔文 2.x 写，尚未跟上这两次大版本改动。**
- **v1.2（2026-12-13）**：对齐上游（`references/` 下三份原版快照未改动）——
  - `scripts/` 换为仓颉上游 2026-09-18 官方版（commit `51ebd55`），逐字节一致：`quality_check.py` 改为 12 项 v3 检查（信念形成故事、决策反思、禁止显式步骤等），`compile-prompt.py` 保留认知上下文全文并支持 `-o` 输出。此前的快照版本对应更早的模板结构，对 v3 产物会检查误报、编译出空壳。
  - 新增 `tests/test_tools.py`（仓颉原版，仅把示例路径改为 `references/cangjie/examples/`），3 项测试通过。
  - README：刷新上游 star 数据（2026-12-13 实测）、新增 scripts 用法说明。
  - 勘误：同日较早的 commit `9db131b6` 曾用自改版替换这两个脚本（截断内容、沿用旧检查项），已被本次替换，以本条为准。
- **v1.1（2026-08-02）**：自举优化——`{skills-dir}` runtime-neutral 路径占位（修复写死 `.claude/skills` 的自相矛盾）、results.tsv 路径明确、dry_run 判定口径、无 git 备份 round 命名；已用本 skill 的达尔文流程完成全环境 7 个 skill 的优化（paired 验证 12-0 全 keep）。
- **v1.0（2026-08-01）**：三术合一合并版完成；三份原版内容同步完整（nuwa 136 / cangjie 22 / darwin 37 文件）；examples 全量同步。
- 已知未同步（均为非功能的宣传素材）：nuwa 的 `promo/`、`assets/`（PDF/MP4/GIF，约几十 MB）；darwin 的 `assets/darwin-3.0-launch.mp4`（4.7MB）与新版 `assets/hero.gif`（8.1MB），快照中保留的是旧版 `hero.gif`。需要时再补。
