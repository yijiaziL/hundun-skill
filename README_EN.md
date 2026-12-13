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

> ⭐ live counts as of 2026-12-13; upstream is still actively evolving (nuwa / darwin both had commits this month). The original snapshots under `references/` were synced to upstream HEAD on 2026-12-13: nuwa `f6bd92f` / cangjie `3cc1e69` / darwin `92669bd`.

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
│   ├── nuwa/                         # Nuwa original (177 files: SKILL.md + references + scripts + 15 shipped examples; promo assets excluded)
│   ├── cangjie/                      # Cangjie original (23 files, incl. PG/Adler examples and tests)
│   └── darwin/                       # Darwin original (35 files: rubric evidence + templates + assets)
├── scripts/                          # Cangjie's original tools, byte-identical to upstream as of 2026-09-18
│   ├── quality_check.py              # 12-point quality self-check for produced Skills (Cangjie v3 template)
│   └── compile-prompt.py             # Skill → API system prompt compiler (Cangjie v3 template)
└── tests/
    └── test_tools.py                 # Unit tests for both tools (from cangjie; only the examples path changed)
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

The two tools under `scripts/` are Cangjie's originals, **byte-identical** to upstream [Yeadon8888/cangjie-skill](https://github.com/Yeadon8888/cangjie-skill) as of 2026-09-18 (commit `51ebd55`), built for the Cangjie v3 template (the default product template of this project's creation flow). Standard library only, no third-party dependencies (verified here on Python 3.13).

### quality_check.py — quality self-check for produced Skills

Runs **12 checks** on a generated SKILL.md: core structure, belief-formation stories, decision reflection, first-person failures, inner contradictions, cognitive boundaries, thinking habits, no explicit steps, first person, red lines, voice signals, sources.

```bash
python scripts/quality_check.py <path-to-SKILL.md>
# e.g. python scripts/quality_check.py references/cangjie/examples/paul-graham-perspective/SKILL.md
```

Prints PASS/FAIL with details per item, then a pass count; exits 0 when all pass, 1 otherwise.

### compile-prompt.py — Skill → API system prompt compiler

Compiles a CLI-oriented SKILL.md into a system prompt for API use: keeps the cognitive context (beliefs with formation stories, decisions with reflection, failures, contradictions, boundaries) and thinking habits, and drops template notes and other CLI-only content. **Accepts only a complete Cangjie v3 Skill** — a missing required section raises an error instead of producing an empty shell.

```bash
python scripts/compile-prompt.py <path-to-SKILL.md>              # print to stdout
python scripts/compile-prompt.py <path-to-SKILL.md> -o prompt.txt # write to a file (UTF-8)
```

### Tests

```bash
python -m unittest tests.test_tools
```

Runs the quality gate over the shipped examples in `references/cangjie/examples/`, and checks that the compiler keeps key content and rejects an incomplete Skill.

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

- **v1.3 (2026-12-13)**: the three original snapshots under `references/` were synced from their 2026-08 state to upstream HEAD — nuwa `f6bd92f` (v2.0.x, SKILL.md rewritten; snapshot 136→177 files), cangjie `3cc1e69` (22→23, tests included), darwin `92669bd` (3.0.3, 37→35). After syncing, every file's git blob hash was checked against upstream and matches; the top-level `references/fidelity-scorecard.md` was updated to nuwa's latest. **At this point the merged `SKILL.md` flow was still written against nuwa v1 / darwin 2.x and did not yet reflect these two major upstream changes.**
- **v1.2 (2026-12-13)**: aligned with upstream (the three original snapshots under `references/` are untouched) —
  - `scripts/` replaced with cangjie's official upstream version of 2026-09-18 (commit `51ebd55`), byte-identical: `quality_check.py` now runs 12 v3 checks (belief-formation stories, decision reflection, no explicit steps, etc.), and `compile-prompt.py` keeps the full cognitive context and supports `-o`. The previous snapshot matched an older template structure, so it produced false FAILs and empty-shell output on v3 products.
  - Added `tests/test_tools.py` (from cangjie; only the examples path changed to `references/cangjie/examples/`); 3 tests pass.
  - README: refreshed upstream star counts (measured 2026-12-13) and added a scripts usage section.
  - Erratum: earlier the same day, commit `9db131b6` had swapped in a self-made rewrite of these two scripts (truncated content, kept the old checks). That version is superseded by this one.
- **v1.1 (2026-08-02)**: self-optimized — `{skills-dir}` runtime-neutral path placeholder (fixes hardcoded `.claude/skills` self-contradiction), results.tsv location clarified, dry_run criteria, no-git backup round naming; used this skill's Darwin flow to optimize all 7 local skills (12-0 paired keep).
- **v1.0 (2026-08-01)**: merged skill complete; original content fully synced (nuwa 136 / cangjie 22 / darwin 37 files); examples fully synced.
- Known not synced (all non-functional promotional assets): nuwa's `promo/` and `assets/` (PDF/MP4/GIF, ~tens of MB); darwin's `assets/darwin-3.0-launch.mp4` (4.7MB) and the new `assets/hero.gif` (8.1MB) — the snapshot keeps the previous `hero.gif`. Can be added on request.
