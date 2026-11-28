# Source

- Upstream: https://github.com/Boom5426/Nature-Paper-Skills
- Commit: c5cfe029b0453f687e5d81a92c4c36fe720118d0
- Path: `skills/core/data-availability/` (SKILL.md and 5 references), plus the repo root `LICENSE`, `LICENSE-APACHE` and `NOTICE`
- License: MIT for the skill. The upstream NOTICE states that Apache-2.0 fragments from https://github.com/Yuan1z0825/nature-skills `nature-data` were merged in, namely the FAIR and DataCite checklist and the Chinese-author alignment reference. Both license texts and the NOTICE are kept here for that reason.
- Imported: 2026-11-28
- Audit: `skill-security-auditor --strict` returned PASS with no findings. A second scan found no zero-width or control characters, no URLs, no command, no credential pattern and no agent-directed instruction outside data-availability work. `SKILL.md` was read in full. The five references were machine-scanned and not read line by line. The skill has no scripts.

## Local changes

1. `SKILL.md`: a "Local notes" section was added at the end. It says that `scientific-writing` is not installed, that `submission-audit` is, and that repository names, accession IDs and DOIs are checked against the live record.

## Dependencies

None.
