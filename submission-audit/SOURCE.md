# Source

- Upstream: https://github.com/Boom5426/Nature-Paper-Skills
- Commit: c5cfe029b0453f687e5d81a92c4c36fe720118d0
- Path: `skills/core/submission-audit/` (SKILL.md and `scripts/check_figure_refs.py`), plus the repo root `LICENSE`
- License: MIT, copyright Boom5426
- Imported: 2026-11-28
- Audit: `skill-security-auditor --strict` returned PASS with no findings. A second scan found no zero-width or control characters, no URLs, no credential pattern and no agent-directed instruction outside manuscript checking. `SKILL.md` and `scripts/check_figure_refs.py` were both read in full. The script imports argparse, re, sys, collections and pathlib. It reads the text files named on the command line, counts figure and panel references, and prints a summary. It makes no network call, writes no file and starts no process. It was not executed here.

## Local changes

1. `SKILL.md`: the helper-script path was changed from `~/.agents/skills/submission-audit/...` to `~/.claude/skills/submission-audit/...`, and `python` to `python3`.
2. `SKILL.md`: a "Local notes" section was added at the end. It maps the uninstalled siblings `manuscript-optimizer`, `scientific-writing`, `anti-defensive-writing`, `paper-workflow` and `conference-paper-writing` to local skills, and states that step 6 does not replace the "Submission format check" rule in global preferences.

## Dependencies

- `scripts/check_figure_refs.py` needs Python 3.9 or later and no third-party packages.
