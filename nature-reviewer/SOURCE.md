# Source

- Upstream: https://github.com/Yuan1z0825/nature-skills
- Commit: efcd39d975ef7db817c9513e91ea83f6556739eb
- Path: `skills/nature-reviewer/` in full, plus two files from `skills/nature-shared/`: `core/consistency-sweep.md` and `scripts/check_consistency.py`. The repo root `LICENSE` was copied as `LICENSE`. The upstream repo has no NOTICE file.
- License: Apache-2.0
- Imported: 2026-11-28
- Audit: `skill-security-auditor --strict` returned PASS with no findings. A second scan found no zero-width or control characters, no URLs and no agent-directed instruction outside manuscript review. Read in full: `SKILL.md`, `agents/openai.yaml` and `tests/test_reviewer_instruction_contracts.py`, which only reads this skill's own files and asserts on their text. The first 37 lines of `manifest.yaml` were read. For `scripts/check_consistency.py` the imports and every I/O call were checked: it imports argparse, json, re, dataclasses, decimal, pathlib and typing, reads the files named on the command line and prints findings. Its helper functions between lines 30 and 225 were not read line by line. The ten reference files were machine-scanned and not read line by line. Neither script was executed.

## Why this one

It fills the multi-reviewer gap: three mutually blind reviewer reports, a synthesis written after the reports are frozen, and a forensic consistency audit. `Imbad0202/academic-research-skills` `academic-paper-reviewer`, a five-seat panel, was audited on the same day and not installed. Its 16 CRITICAL findings were false positives, because the flagged lines tell the reviewer to treat the manuscript as data. It was left out for three other reasons: it is licensed CC BY-NC 4.0; it depends on files outside its own folder, namely six files under `shared/`, eight validator scripts under `scripts/` and the sibling skills `deep-research` and `academic-pipeline`; and its `SKILL.md` alone is 56 KB.

## Local changes

Notice required by Apache-2.0 section 4(b). These files differ from upstream.

1. `SKILL.md`: the link to `../nature-shared/core/consistency-sweep.md` now points to `references/consistency-sweep.md`. A "Local notes" section was added at the end.
2. `manifest.yaml`: the same path change.
3. `references/consistency-sweep.md`: copied in from `nature-shared/core/`. The sentence that locates the checker and the example command now point to `~/.claude/skills/nature-reviewer/scripts/check_consistency.py`. The file still mentions `nature-response/references/package-consistency-audit.md`, which is not installed; use `manuscript-revision` for revision packages.
4. `scripts/check_consistency.py`: copied in from `nature-shared/scripts/`, unchanged.

## Dependencies

- The workflow needs each reviewer to run in a separate context. In Claude Code that means one subagent per reviewer.
- `scripts/check_consistency.py` needs Python 3.9 or later and no third-party packages.
