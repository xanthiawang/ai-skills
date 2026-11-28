# Source

- Upstream: https://github.com/Boom5426/Nature-Paper-Skills
- Commit: c5cfe029b0453f687e5d81a92c4c36fe720118d0
- Path: `skills/core/claim-source-verification/` (SKILL.md and 2 references), plus the repo root `LICENSE`
- License: MIT, copyright Boom5426
- Imported: 2026-11-28
- Audit: `skill-security-auditor --strict` returned PASS with no findings. A second scan found no zero-width or control characters, no URLs, no command, no credential pattern and no agent-directed instruction outside citation checking. `SKILL.md` was read in full. The two references, `adversarial-protocol.md` and `rejection-taxonomy.md`, were machine-scanned and not read line by line. The skill has no scripts.

## Why this one

`citation-management` checks that a reference exists and that its metadata is right. This skill checks the step after that: whether the cited source says what the sentence claims. Its standing rule "never write a citation from memory" matches the authoring pipeline in global preferences.

## Local changes

1. `SKILL.md`: a "Local notes" section was added at the end. It maps the uninstalled siblings `citation-verifier`, `reference-audit-guide`, `academic-researcher` and `manuscript-optimizer` to local skills, asks for the skeptic role to run in a fresh subagent, and adds the Zotero back-fill.

## Dependencies

None. The two-role protocol works best with a subagent for the skeptic.
