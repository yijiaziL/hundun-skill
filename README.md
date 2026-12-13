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

> ⭐ 为 2026-12-13 实时数据；上游仍在活跃演进（nuwa / darwin 本月均有提交），本仓库 `references/` 下的原版快照以 2026-08 同步为准。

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
│   ├── nuwa/                         # 女娲原版完整（136 文件：SKILL.md + references + scripts + 14 个成品示例）
│   ├── cangjie/                      # 仓颉原版完整（22 文件，含 PG/阿德勒/峰哥示例）
│   └── darwin/                       # 达尔文原版完整（37 文件：rubric 依据 + templates + assets）
└── scripts/
    ├── quality_check.py              # 产物 11 项自动质量自检（仓颉原版）
    └── compile-prompt.py             # Skill → system prompt 编译器（女娲/仓颉双模板，v1.2 增强）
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

两个随附脚本用于产物的质量自检与 API 部署，依赖 Python 3.8+（`quality_check.py` 已向下兼容 3.7）。

### quality_check.py —— 产物质量自检

对生成的 SKILL.md 跑 **11 项检查**（女娲 6 项 + 仓颉 5 项）：心智模型数量、模型局限性、表达 DNA、诚实边界、内在张力、一手来源占比、触发条件、推理步骤、推理示例链、反模式护栏、Harness Engine。

```bash
python scripts/quality_check.py <SKILL.md路径>
# 例：python scripts/quality_check.py references/cangjie/examples/paul-graham-perspective/SKILL.md
```

逐项打印 PASS/FAIL 与细节，末尾给出通过计数与交付建议；全部通过退出码 0，否则 1（可直接接 CI）。

### compile-prompt.py —— Skill → API system prompt 编译器

把为 CLI 设计的 SKILL.md 编译成精简的 system prompt（第一人称、剥离角色扮演规则等 CLI 专用内容），用于 Web API 调用。**v1.2 起同时支持女娲模板与仓颉 v2 模板**（自动识别、女娲优先），仓颉模板产物不再被编译成空壳。

```bash
python scripts/compile-prompt.py <SKILL.md路径>
# 例：python scripts/compile-prompt.py references/nuwa/examples/munger-perspective/SKILL.md
```

输出编译后的 prompt 字符数与全文，可直接复制为 API 的 system prompt。仓库自带 14+ 成品示例（`references/*/examples/`）可直接用于测试这两个脚本。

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

- **v1.2（2026-12-13）**：scripts 工具链修复与增强（`references/` 下三份原版未改动）——
  - `compile-prompt.py`：新增**仓颉 v2 模板**（我是谁 / 我的认知上下文 / 我看问题的方式 / 我绝不会做的事 / 我说话的方式）提取支持——此前仅支持女娲模板（身份卡 / 核心心智模型 / 表达DNA），对仓颉模板产物会编译成空壳；女娲模板保留为优先分支，并补全其「### 拒绝」反模式列表提取；修复 `read_text` 未指定编码导致 Windows（GBK）读取 UTF-8 失败的问题；文件不存在时给出友好报错。
  - `quality_check.py`：添加 `from __future__ import annotations`，兼容 Python 3.7/3.8（`tuple[bool, str]` 注解在 3.8 定义期会抛 `TypeError`）。
  - 验证：仓颉示例 paul-graham 编译结果由 152 字空壳 → 1537 字完整提取；女娲示例 munger 原有内容不变、反模式补全；两脚本 `py_compile` 通过。
  - README：刷新上游 star 数据（2026-12-13 实测）、新增 scripts 用法说明章节。
- **v1.1（2026-08-02）**：自举优化——`{skills-dir}` runtime-neutral 路径占位（修复写死 `.claude/skills` 的自相矛盾）、results.tsv 路径明确、dry_run 判定口径、无 git 备份 round 命名；已用本 skill 的达尔文流程完成全环境 7 个 skill 的优化（paired 验证 12-0 全 keep）。
- **v1.0（2026-08-01）**：三术合一合并版完成；三份原版内容同步完整（nuwa 136 / cangjie 22 / darwin 37 文件）；examples 全量同步。
- 已知未同步：nuwa 的 `promo/` 宣传材料（PDF/MP4/GIF，非功能，约几十 MB）——需要时再补。
