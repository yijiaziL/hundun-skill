# hundun (混沌) · Skill

> Nuwa creates people, Cangjie creates characters, Darwin evolves — three arts in one: from raw chaos, forge runnable thinking Skills, and let them keep evolving.

**[English](README_EN.md) · [简体中文](README.md)**

**One-liner**: a meta-skill covering the full Skill lifecycle — **create** (distill a person's/topic's way of thinking into a Skill), **verify** (9-dimension quality review + real-world testing), **evolve** (autonomous optimization loop + ratchet keep/revert), **update** (incremental refresh).

---

## Installation

```bash
npx skills add yijiaziL/hundun-skill
```

Or, in any Agent Skills compatible runtime (Claude Code, Codex, Cursor, OpenClaw, Hermes, etc.), clone the repo into your skills directory:

```bash
git clone https://github.com/yijiaziL/hundun-skill.git
# move the whole folder into your skills dir (e.g. .claude/skills/hundun/)
```

Then just talk to it: "distill [person]", "optimize [skill]", "evaluate my skills".

---

## What it is

hundun integrates three viral meta-skills from the Claude Code / Agent Skills ecosystem into one pipeline:

| Art | Original repo | Capability |
|-----|--------------|------------|
| **Nuwa creates people** (女娲造人) | [alchaincyf/nuwa-skill](https://github.com/alchaincyf/nuwa-skill) (40.3k⭐) | Distill a person's thinking framework from a name/topic: mental models, decision heuristics, expression DNA, honesty boundaries |
| **Cangjie creates characters** (仓颉造字) | [Yeadon8888/cangjie-skill](https://github.com/Yeadon8888/cangjie-skill) (308⭐) | Cognitive implantation from raw materials: belief-formation stories, real decisions, failures, inner contradictions (a 15° upgrade of Nuwa) |
| **Darwin evolves** (达尔文进化) | [alchaincyf/darwin-skill](https://github.com/alchaincyf/darwin-skill) (7.3k⭐) | 9-dimension rubric quality evaluation + hill-climbing autonomous optimization + paired ratchet keep/revert |

> ⭐ live counts as of 2026-12-13; upstream is still actively evolving (nuwa / darwin both had commits this month). The original snapshots under `references/` date from the 2026-08 sync.

**Fidelity principle**: every stage of this merged skill is integrated from the three original files; the complete original content (SKILL.md + references + scripts + templates + examples) is preserved verbatim under `references/`. When in doubt, the original files win. **No invented methodology.**

---

## Directory structure

```
hundun/
├── SKILL.md                          # The merged skill (entry routing + create/evolve/update flows)
├── README.md                         # This doc (中文)
├── README_EN.md                      # This file (English)
├── references/
│   ├── skill-template.md             # v3 template for produced Skills (from cangjie)
│   ├── research-guide.md             # Material chunking / file formats / naming (from cangjie)
│   ├── extraction-framework.md       # Extraction methodology (from cangjie)
│   ├── fidelity-scorecard.md         # Fidelity scorecard for produced Skills (from nuwa)
│   ├── nuwa/                         # Full nuwa original (136 files: SKILL.md + references + scripts + 14 shipped examples)
│   ├── cangjie/                      # Full cangjie original (22 files, incl. PG/Adler examples)
│   └── darwin/                       # Full darwin original (37 files: rubric evidence + templates + assets)
└── scripts/
    ├── quality_check.py              # 11-point auto quality check for produced Skills (from cangjie)
    └── compile-prompt.py             # Skill → system prompt compiler (nuwa + cangjie dual-template, v1.2)
```

---

## Usage

| What you want | Say | Flow |
|---------------|-----|------|
| Distill a person's way of thinking | "distill Munger" / "make a Feynman skill" | Creation flow (Phase 1-8) |
| Turn a material into a mindset | "distill this book into a thinking skill" / upload materials | Creation flow · material-driven mode (Cangjie path) |
| Optimize an existing skill | "optimize XX skill" / "how is this skill" | Evolution flow (Phase E, Darwin) |
| Evaluate skill quality | "evaluate my skills" / "score my skill" | Evolution flow · evaluate only |
| Update a person's skill | "update XX's skill" | Update flow (incremental) |

Full trigger words, tiers, checkpoints and anti-pattern blacklist live in `SKILL.md`.

---

## scripts

Two bundled scripts for quality-checking produced Skills and deploying them to APIs. Requires Python 3.8+ (`quality_check.py` is also compatible down to 3.7).

### quality_check.py — quality self-check for produced Skills

Runs **11 checks** (6 from Nuwa + 5 from Cangjie) on a generated SKILL.md: mental-model count, model limitations, expression DNA, honesty boundary, inner tensions, primary-source ratio, trigger conditions, reasoning steps, reasoning traces, anti-pattern guardrail, and Harness Engine.

```bash
python scripts/quality_check.py <path-to-SKILL.md>
# e.g. python scripts/quality_check.py references/cangjie/examples/paul-graham-perspective/SKILL.md
```

Prints PASS/FAIL with details per item, then a pass count and delivery advice; exits 0 when all pass, 1 otherwise (CI-friendly).

### compile-prompt.py — Skill → API system prompt compiler

Compiles a CLI-oriented SKILL.md into a compact system prompt (first-person, with role-play rules and other CLI-only content stripped) for Web API calls. **Since v1.2 it supports both the Nuwa template and the Cangjie v2 template** (auto-detected, Nuwa first), so Cangjie-template Skills no longer compile to an empty shell.

```bash
python scripts/compile-prompt.py <path-to-SKILL.md>
# e.g. python scripts/compile-prompt.py references/nuwa/examples/munger-perspective/SKILL.md
```

Prints the compiled prompt's length and full text, ready to paste as an API system prompt. The 14+ shipped examples under `references/*/examples/` can be used to test both scripts directly.

---

## Relationship with the three original skills

- **Not a replacement**: the three original repos are fully preserved under `references/` for audit and comparison
- **Not a patchwork**: the merged skill unifies the three flows behind one entry (Phase 0 routing); the product template fuses Nuwa's framework with Cangjie's cognitive implantation; the verification gate stacks all three check suites
- **Completeness**: originally omitted upstream stages were restored — Nuwa's Phase 1.5 research review checkpoint, the failure-mode fallback table (7 if-then rules), and Darwin's Phase 2.5 exploratory rewrite

---

## License & credits

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

- This project (including the integration layer) is released under **MIT**, Copyright (c) 2026 yijiaziL — see `LICENSE`
- Integrated from three MIT open-source projects; copyright & license notices in `NOTICE`, original license texts preserved under `references/*/LICENSE`:
  - **Nuwa** alchaincyf/nuwa-skill — Copyright (c) 2026 Huashu (花叔)
  - **Cangjie** Yeadon8888/cangjie-skill — Copyright (c) 2026 cangjie-skill contributors
  - **Darwin** alchaincyf/darwin-skill — Copyright (c) 2026 alchaincyf (花叔)
- Credits: 花叔 ([alchaincyf](https://github.com/alchaincyf), author of Nuwa/Darwin), [Yeadon8888](https://github.com/Yeadon8888) (author of Cangjie), [titanwings/colleague-skill](https://github.com/titanwings/colleague-skill) (origin of the distillation idea)

---

## Version status

- **v1.2 (2026-12-13)**: scripts toolchain fixes & enhancements (the three originals under `references/` are untouched) —
  - `compile-prompt.py`: added **Cangjie v2 template** extraction (我是谁 / 我的认知上下文 / 我看问题的方式 / 我绝不会做的事 / 我说话的方式) — previously only the Nuwa template (身份卡 / 核心心智模型 / 表达DNA) was supported, so Cangjie-template Skills compiled to an empty shell. Nuwa handling kept as the priority branch, plus its "### 拒绝" anti-pattern list extraction restored; fixed `read_text` missing encoding that broke UTF-8 reads on Windows (GBK); friendly error when the file does not exist.
  - `quality_check.py`: added `from __future__ import annotations` for Python 3.7/3.8 compatibility (`tuple[bool, str]` raised `TypeError` at definition time on 3.8).
  - Verified: Cangjie example paul-graham 152-char shell → 1537-char full extraction; Nuwa example munger unchanged except anti-patterns restored; both scripts pass `py_compile`.
  - README: refreshed upstream star counts (measured 2026-12-13) and added a scripts usage section.
- **v1.1 (2026-08-02)**: self-optimized — `{skills-dir}` runtime-neutral path placeholder (fixes hardcoded `.claude/skills` self-contradiction), results.tsv location clarified, dry_run criteria, no-git backup round naming; used this skill's Darwin flow to optimize all 7 local skills (12-0 paired keep).
- **v1.0 (2026-08-01)**: merged skill complete; original content fully synced (nuwa 136 / cangjie 22 / darwin 37 files); examples fully synced.
- Known not synced: nuwa's `promo/` marketing assets (PDF/MP4/GIF, non-functional, ~tens of MB) — can be added on request.
