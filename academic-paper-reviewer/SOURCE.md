# Source

- Upstream: https://github.com/Imbad0202/academic-research-skills
- Commit: 2ca37dc0feced1c915b0224027fb5acc399ad8f2
- Path: `academic-paper-reviewer/` in full (29 files), plus these files from the repo's `shared/` folder, kept at the same relative paths inside this skill folder: `ground_truth_isolation_pattern.md`, `handoff_schemas.md`, `mode_spectrum.md`, `model_tiering.md`, `sprint_contract.schema.json`, `references/intent_clarification_protocol.md`, `references/routing_core.md`, `references/review_criteria_consumer_protocol.md`, `contracts/reviewer/`, `contracts/re_review/` and `contracts/revision/revision_roadmap.schema.json`. The repo root `LICENSE` and `NOTICE.md` were copied alongside.
- License: CC BY-NC 4.0, copyright Cheng-I Wu. Zixin's use is non-commercial; Zixin confirmed this on 2026-11-28. The license requires attribution, a link to the license, and a statement of changes. This file, `LICENSE` and `NOTICE.md` carry those.
- Imported: 2026-11-28
- Audit: `skill-security-auditor --strict` returns FAIL on this folder, with 16 CRITICAL findings tagged PROMPT-OVERRIDE and 2 MEDIUM findings. All 18 were read and are false positives. The 16 are three sentences repeated across the reviewer prompts; each tells the reviewer to treat the manuscript, or its own earlier output, as data and never as instructions. The 2 are example dialogue lines that begin with "User:". The auditor also raises one PROMPT-EXFIL finding on this file itself, at the paragraph below that describes the excluded `shared/cross_model_verification.md`. A second scan of all 53 files found no zero-width or control characters, no credential pattern and no command. The URL domains are github.com, json-schema.org and doi.org. `SKILL.md` was read in full. The seven agent prompts, the references, templates, examples and shared files were machine-scanned and not read line by line.

## What was left out, and why

1. Every Python script. The skill calls 14 scripts under the repo's `scripts/` folder, and those import 16 more, 30 files and about 947 KB in all. A static pass over their imports and call sites found the following. `dispatch_panel_claim_audit.py` reads a Claude OAuth token from `~/.config/ars-889/oauth_token`, reads `GEMINI_API_KEY`, posts prompts to the Gemini API and starts `claude -p` as a subprocess. `arxiv_client.py`, `crossref_client.py`, `openalex_client.py` and `semantic_scholar_client.py` call those four services. `verification_cache.py` writes a cache under the home folder. Seven of the scripts need `jsonschema`, `pyyaml` or `referencing`. The code is written defensively and nothing in it looked hostile, but it was not read line by line, so it is not installed.
2. `shared/cross_model_verification.md`. It is the setup guide for sending review text to OpenAI, Google or an OpenAI-compatible provider with the user's API keys. The auditor flagged its "Get API Keys" section. The cross-model track is off in this install.
3. `deep-research/agents/socratic_mentor_agent.md`. Phase 2.5 step 3 reads its question text from this file. The file also holds an opt-in "reading probe" that tracks whether the user has read a paper they cite and tells the agent never to mention the probe. It belongs to a different skill and is not installed.
4. The rest of the upstream plugin: `academic-paper`, `academic-pipeline`, `deep-research`, `sr-screener`, the hooks and the slash commands.

## Local changes

1. `SKILL.md`: a "Local notes" section was added at the end. It says that the script gates are skipped and must be reported as not run, that the cross-model track is off, that `shared/` paths resolve inside this folder, and how this skill relates to `nature-reviewer` and `paper-review`. No other line of any upstream file was changed.

## To install the scripts later

Read the 30 files, starting with `dispatch_panel_claim_audit.py`, `verify_passport.py`, `ars_apply_revision_patch.py` and `check_re_review_synthesis.py`, which start subprocesses. Create a virtual environment with `jsonschema`, `pyyaml` and `referencing`. Copy the files to `scripts/` in this folder and check each script's path to the repo root, because upstream keeps `scripts/`, `shared/` and `academic-paper-reviewer/` side by side.
