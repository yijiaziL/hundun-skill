# hundun (混沌) · Skill

> Nuwa creates people, Cangjie creates characters, Darwin evolves — three arts in one: from raw chaos, forge runnable thinking Skills, and let them keep evolving.

**[English](README_EN.md) · [简体中文](README.md)**

**One-liner**: a meta-skill covering the full Skill lifecycle — **create** (route A via Nuwa when you only have a name, route B via Cangjie when you have source material), **verify** (quality self-check + two-arm blind evaluation against a bare model), **evolve** (optimization loop decided by real-run voting + ratchet keep/revert), **update** (incremental refresh and format upgrade).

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
| **Nuwa creates people** v2 | [alchaincyf/nuwa-skill](https://github.com/alchaincyf/nuwa-skill) (40.3k⭐) | Search-driven: prior snapshot → six-track research with held-out items → moves / mental models / heuristics / case cards → two-arm blind evaluation. The yardstick is "what does this add over the bare model" |
| **Cangjie creates characters** (仓颉造字) | [Yeadon8888/cangjie-skill](https://github.com/Yeadon8888/cangjie-skill) (308⭐) | Material-driven: read the user's sources and implant cognitive context — belief-formation stories, real decisions, failures, inner contradictions |
| **Darwin evolves** (达尔文进化) 3.0 | [alchaincyf/darwin-skill](https://github.com/alchaincyf/darwin-skill) (7.3k⭐) | E0 check → E1 read-review → E2 real-run blind evaluation; keep / revert is decided by tallied votes, the 9-dimension rubric is diagnostic only |

> ⭐ live counts as of 2026-12-13; upstream is still actively evolving (nuwa / darwin both had commits this month). The original snapshots under `references/` were synced to upstream HEAD on 2026-12-13: nuwa `f6bd92f` / cangjie `3cc1e69` / darwin `92669bd`.

**Fidelity principle**: every stage of this merged skill is integrated from the three original files; the complete original content (SKILL.md + references + scripts + templates + examples) is preserved verbatim under `references/`. When in doubt, the original files win. **No invented methodology.**

---

## Directory structure

```
hundun/
├── SKILL.md                          # The merged skill (entry routing + dual-route creation / evolution / update-upgrade flows)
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

| What you want | Say | Flow | Product skeleton |
|---------------|-----|------|-----------------|
| Distill someone's thinking, you only have a name | "distill Munger" / "make a Feynman skill" | Creation flow · route A (Nuwa v2, search-driven) | Nuwa skeleton: `SKILL.md` + `references/casebook.md` + `references/voice.md` |
| You have source material: a book, interviews, PDFs, subtitles | "distill this book into a thinking skill" / upload materials | Creation flow · route B (Cangjie, material-driven; search only fills gaps) | Cangjie skeleton: a single `SKILL.md` |
| Only a problem, no name | "I want a thinking advisor" | Up to two rounds of questions, recommend 2–3 candidates, then route A | — |
| See which skills have problems | "check all my skills" | Evolution flow · E0 check only (zero tokens) | — |
| Evaluate / score without changing files | "evaluate this skill" / "score it" | Evolution flow Phases 0–2 (read-review + baseline real run) | — |
| Optimize an existing skill | "optimize XX skill" / "evolve it" | Evolution flow Phases 0–5; every round is kept or reverted by blind evaluation of real runs | — |
| Model upgraded, or a skill untouched for a while | "re-test XX skill" | Re-run the baseline with the stored test set, compare against `results.tsv` | — |
| Update someone's skill | "update XX's skill" / "XX has news" | Update flow (incremental only) | Keeps its skeleton |
| Upgrade an old-format skill to the Nuwa v2 skeleton | "upgrade XX's skill" | Upgrade flow (reuse old research notes, write the prior blind, re-extract) | Nuwa skeleton |

The two creation routes **coexist and do not merge products**: the Nuwa skeleton is multi-file (main file ≤350 lines + casebook + voice file), the Cangjie skeleton is a single file; each route has its own verification gate (route A: task / held-out / boundary tests; route B: 12 script checks + 3 manual checks).

Full trigger words, tiers, checkpoints, the evidence ladder and the anti-pattern blacklist live in `SKILL.md`.

---

## Tools and scripts

Each flow uses its own original scripts; this repository adds no scripts of its own.

### Route A tools (under `references/nuwa/scripts/`, from nuwa)

```bash
python3 references/nuwa/scripts/merge_research.py <skill dir>          # after research: merge the six tracks into a summary table
python3 references/nuwa/scripts/quality_check.py <skill dir>           # after assembly: check the Nuwa skeleton's structure and required parts
bash references/nuwa/scripts/download_subtitles.sh <video URL> [out dir]   # fetch video subtitles as first-hand material
python3 references/nuwa/scripts/srt_to_transcript.py <srt> [txt]
```

### Evolution-flow tools (`references/darwin/scripts/darwin.py`, from darwin)

```bash
python3 references/darwin/scripts/darwin.py check <skill dir>   # E0 check, zero tokens
python3 references/darwin/scripts/darwin.py pair --a <dirA> --b <dirB> --out <blind dir> --key <key file> --judges 3 --redact <work dir>
python3 references/darwin/scripts/darwin.py tally --key <key file> --votes <votes dir>
```

`pair` randomizes A/B order and redacts paths before handing the outputs to judges; `tally` counts votes against the key and suggests keep / revert.

### Route B tools (under `scripts/`, byte-identical to cangjie upstream)

The two tools under `scripts/` are Cangjie's originals, **byte-identical** to upstream [Yeadon8888/cangjie-skill](https://github.com/Yeadon8888/cangjie-skill) as of 2026-09-18 (commit `51ebd55`), built for the Cangjie v3 template (route B's product template). Standard library only, no third-party dependencies (verified here on Python 3.13).

#### quality_check.py — quality self-check for produced Skills

Runs **12 checks** on a generated SKILL.md: core structure, belief-formation stories, decision reflection, first-person failures, inner contradictions, cognitive boundaries, thinking habits, no explicit steps, first person, red lines, voice signals, sources.

```bash
python scripts/quality_check.py <path-to-SKILL.md>
# e.g. python scripts/quality_check.py references/cangjie/examples/paul-graham-perspective/SKILL.md
```

Prints PASS/FAIL with details per item, then a pass count; exits 0 when all pass, 1 otherwise.

#### compile-prompt.py — Skill → API system prompt compiler

Compiles a CLI-oriented SKILL.md into a system prompt for API use: keeps the cognitive context (beliefs with formation stories, decisions with reflection, failures, contradictions, boundaries) and thinking habits, and drops template notes and other CLI-only content. **Accepts only a complete Cangjie v3 Skill** — a missing required section raises an error instead of producing an empty shell.

```bash
python scripts/compile-prompt.py <path-to-SKILL.md>              # print to stdout
python scripts/compile-prompt.py <path-to-SKILL.md> -o prompt.txt # write to a file (UTF-8)
```

#### Tests

```bash
python -m unittest tests.test_tools
```

Runs the quality gate over the shipped examples in `references/cangjie/examples/`, and checks that the compiler keeps key content and rejects an incomplete Skill.

---

## Relationship with the three original skills

- **Not a replacement**: the three original repos are fully preserved under `references/` for audit and comparison
- **Not a patchwork, and not a fusion**: the merged skill only routes and chooses. Creation splits into two routes by input shape — no source material goes to Nuwa v2, source material goes to Cangjie — with two coexisting product skeletons, each using its own template and verification gate; no "hybrid template" is produced. Evolution follows Darwin 3.0: keep / revert is decided by tallied blind evaluation of real runs
- **No invented methodology**: every stage is taken from the originals; for scenarios the originals don't cover, reason from the closest original flow. Upstream's "About the author" and "version check" sections are deliberately left out (version checking is replaced by the `darwin.py check` health check)
- **Trade-offs (checked item by item against the v1 merged skill)**: v1's "Phase 3.5 research review checkpoint" → route A step 2 CHECKPOINT; v1's "7-row failure-mode fallback table" → Nuwa v2 research playbook §8 and §9 (all 7 rows covered; `SKILL.md` points to the playbook); v1's "Phase 2.5 exploratory rewrite" → end of evolution Phase 3, now requiring user consent first; v1's three verification tests (known / edge / style) → Nuwa v2's task / held-out / boundary two-arm blind tests; v1's dry_run criteria → removed in Darwin 3.0, replaced by "no E2 means mark as untested and don't enter Phase 3"; size red line 150% → 110%. Two items dropped along with upstream: the "Agentic Protocol" section in the product template (the Cangjie v3 template explicitly says "none") and "scan installed information-fetching skills" (removed in Nuwa v2; specific to the author's machine)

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

- **v2.0.0 (2026-12-13)**: the merged `SKILL.md` was rewritten against the three new upstream versions (429 → 427 lines), aligned with nuwa 2.0.2 / cangjie 2026-09-18 / darwin 3.0.3. This resolves the "SKILL.md not yet updated" note left in v1.3.
  - **Creation splits into two coexisting routes**: route A, Nuwa v2 (no source material, search-driven) — prior snapshot, six-track research with held-out items, moves / mental models / heuristics / case cards / common misreadings, task / held-out / boundary two-arm blind tests, multi-file product skeleton; route B, Cangjie (source material given, search only fills gaps) — 7-level checklist, cognitive-context extraction, four iron rules, 12 script checks, single-file product skeleton. Two templates and two verification gates; no more "hybrid template".
  - **Evolution switched to Darwin 3.0**: adds the evidence ladder (E0–E3), three usage modes (check / evaluate / evolve); keep / revert is now decided by `darwin.py pair` + `tally` tallied blind evaluation of real runs; ties go to the shorter version; no sub-agents means no Phase 3. `results.tsv` keeps its 9-column header; `eval_mode` gains the values `e0` / `e1` / `e2-dev` / `e2-holdout` / `e3` / `trigger`, old values `paired` / `full_test` / `dry_run` are read-only; the existing 10 rows are unaffected.
  - **Update flow gains an "upgrade" path**: upgrading an old-format skill to the Nuwa v2 skeleton (reuse old research notes, write the prior blind, re-extract).
  - **Anti-pattern blacklist** grew from 15 to 23 entries; the resource table now lists the original scripts of all three flows.
  - **Verification done**: `darwin.py check` reports 0 errors (the 4 remaining warnings all sit in upstream Nuwa example research notes — original content); 427 lines ≤ 500; every command in the file was run successfully (nuwa `quality_check.py` / `merge_research.py`, cangjie `quality_check.py` / `compile-prompt.py`, `darwin.py check`, `tests.test_tools` — 3 tests); `darwin.py pair` / `tally` need real run directories, so only their arguments were checked, not run. All 25 in-repo paths referenced exist; the remaining references are product paths, work-dir placeholders, or short names of manuals whose full paths are listed in the resource table.
  - **Verification NOT done**: by Darwin 3.0's own standard this release only reaches **E0** — no sub-agents were available, so neither the E1 read-review nor the E2 real run was performed. Whether the rewritten skill actually works better is **untested**.
- **v1.3 (2026-12-13)**: the three original snapshots under `references/` were synced from their 2026-08 state to upstream HEAD — nuwa `f6bd92f` (v2.0.x, SKILL.md rewritten; snapshot 136→177 files), cangjie `3cc1e69` (22→23, tests included), darwin `92669bd` (3.0.3, 37→35). After syncing, every file's git blob hash was checked against upstream and matches; the top-level `references/fidelity-scorecard.md` was updated to nuwa's latest. **At this point the merged `SKILL.md` flow was still written against nuwa v1 / darwin 2.x and did not yet reflect these two major upstream changes** (resolved in v2.0.0).
- **v1.2 (2026-12-13)**: aligned with upstream (the three original snapshots under `references/` are untouched) —
  - `scripts/` replaced with cangjie's official upstream version of 2026-09-18 (commit `51ebd55`), byte-identical: `quality_check.py` now runs 12 v3 checks (belief-formation stories, decision reflection, no explicit steps, etc.), and `compile-prompt.py` keeps the full cognitive context and supports `-o`. The previous snapshot matched an older template structure, so it produced false FAILs and empty-shell output on v3 products.
  - Added `tests/test_tools.py` (from cangjie; only the examples path changed to `references/cangjie/examples/`); 3 tests pass.
  - README: refreshed upstream star counts (measured 2026-12-13) and added a scripts usage section.
  - Erratum: earlier the same day, commit `9db131b6` had swapped in a self-made rewrite of these two scripts (truncated content, kept the old checks). That version is superseded by this one.
- **v1.1 (2026-08-02)**: self-optimized — `{skills-dir}` runtime-neutral path placeholder (fixes hardcoded `.claude/skills` self-contradiction), results.tsv location clarified, dry_run criteria, no-git backup round naming; used this skill's Darwin flow to optimize all 7 local skills (12-0 paired keep).
- **v1.0 (2026-08-01)**: merged skill complete; original content fully synced (nuwa 136 / cangjie 22 / darwin 37 files); examples fully synced.
- Known not synced (all non-functional promotional assets): nuwa's `promo/` and `assets/` (PDF/MP4/GIF, ~tens of MB); darwin's `assets/darwin-3.0-launch.mp4` (4.7MB) and the new `assets/hero.gif` (8.1MB) — the snapshot keeps the previous `hero.gif`. Can be added on request.
