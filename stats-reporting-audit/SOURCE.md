# Source

- Upstream: https://github.com/Boom5426/Nature-Paper-Skills
- Commit: c5cfe029b0453f687e5d81a92c4c36fe720118d0
- Path: `skills/core/stats-reporting-audit/` (SKILL.md and 5 references). The upstream `LICENSE-APACHE` was copied as `LICENSE`, and the upstream `NOTICE` as `NOTICE`.
- License: Apache-2.0. Boom5426 vendored this skill from https://github.com/Yuan1z0825/nature-skills, where it is named `nature-statistics`; the upstream NOTICE and the SKILL.md frontmatter both say so.
- Imported: 2026-11-28
- Audit: `skill-security-auditor --strict` returned FAIL on five HIGH findings, all the same: a byte-order mark at the start of each of the five reference files. A byte-order mark is what some Windows editors write at the top of a file. A second scan confirmed that each file has exactly one, at position 0, and no other zero-width or control character. The five were stripped on import. The same scan found no command, no credential pattern and no agent-directed instruction outside manuscript statistics; the only URL domain is www.nature.com. `SKILL.md` was read in full. The five references were machine-scanned and not read line by line. The skill has no scripts.

## Local changes

Notice required by Apache-2.0 section 4(b). These files differ from upstream.

1. `references/common-failure-modes.md`, `figure-statistics.md`, `reviewer-checklist.md`, `source-basis.md`, `statistical-reporting.md`: the leading byte-order mark was removed. No other byte changed.
2. `SKILL.md`: a "Local notes" section was added at the end. It maps the uninstalled `anti-defensive-writing` to `writing-voice` and ties ready-to-paste numbers to the Data Integrity rule.

## Dependencies

None. The skill reports and audits; it computes new analyses only when the user supplies data and asks.
