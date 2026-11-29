# Source

- Upstream: https://github.com/Imbad0202/academic-research-skills
- Commit: 2ca37dc0feced1c915b0224027fb5acc399ad8f2
- License: CC BY-NC 4.0, copyright Cheng-I Wu. Zixin's use is non-commercial; Zixin confirmed this on 2026-11-28. The license requires attribution, a link to the license, and a statement of changes. This file, `LICENSE` and `NOTICE.md` carry those.
- Imported: prompts on 2026-11-28, scripts on 2026-11-29.

## What is installed

Upstream keeps `academic-paper-reviewer/`, `scripts/`, `shared/` and `evals/` side by side at the repo root, and the scripts find their data with `Path(__file__).resolve().parent.parent`. This install puts `scripts/`, `shared/` and `evals/` inside the skill folder, so that path points at the skill folder and every data path resolves.

- `academic-paper-reviewer/` from upstream, all 29 files, at the skill root.
- `shared/`: `ground_truth_isolation_pattern.md`, `handoff_schemas.md`, `mode_spectrum.md`, `model_tiering.md`, `sprint_contract.schema.json`, three files under `references/`, and all of `shared/contracts/` (111 files, JSON schemas plus one README and one YAML file).
- `evals/heldout/panel_claim_factuality/prompts/auditor.md`, which `scripts/audit_panel_claims.py` loads.
- `scripts/`: 29 upstream files, unchanged, plus one local stub. The 29 are `_anchored_open`, `_block_parser`, `_skill_lint`, `_text_similarity`, `_unspaced_scripts`, `ars_apply_revision_patch`, `arxiv_client`, `audit_panel_claims`, `check_acronyms`, `check_author_letter`, `check_panel_synthesis`, `check_phase_conformance`, `check_pipeline_integrity`, `check_re_review_synthesis`, `check_reviewer_sprint_prompt_sync`, `check_sprint_contract`, `citation_verification_summary`, `contamination_signals`, `crossref_client`, `extract_panel_claims`, `openalex_client`, `recompute_receipts`, `review_panel_provenance`, `revision_roadmap`, `semantic_scholar_client`, `verification_cache`, `verify_panel_recommendations`, `verify_passport` and `verification_gate/__init__.py`. That is the import closure of every script `SKILL.md` names.
- `scripts/requirements.lock.txt`: the exact packages in `~/.venvs/academic-paper-reviewer`, built with Homebrew Python 3.12.16. The direct dependencies are `jsonschema[format]` 4.26.0 and PyYAML 6.0.4; `referencing` 0.37.0 comes with jsonschema.

## Audit

- `skill-security-auditor --strict` returns FAIL on this folder, with 16 CRITICAL findings tagged PROMPT-OVERRIDE, 2 MEDIUM findings, and 1 CRITICAL PROMPT-EXFIL finding on this file. All were read and are false positives. The 16 are three sentences repeated across the reviewer prompts; each tells the reviewer to treat the manuscript, or its own earlier output, as data and never as instructions. The 2 are example dialogue lines that begin with "User:". The PROMPT-EXFIL hit is the paragraph below that describes the excluded `shared/cross_model_verification.md`. With the scripts in place the auditor adds 12 more findings, all known behaviour: 8 HIGH NET-EXFIL on the `Request` and `urlopen` lines of the four lookup clients; 1 HIGH DESERIAL on `verify_panel_recommendations.py` line 236, which calls `yaml.load` with `BaseLoader`, a loader that builds only strings, lists and dicts; 1 MEDIUM FS-DESTRUCTIVE on `_block_parser.py` line 156, which removes its own temporary file after a failed write; and 2 MEDIUM OBFUSCATION-HOMOGLYPH on `check_acronyms.py` line 354, the Russian word for "abstract" in a list of section headings.
- A second scan of every installed file found no zero-width, bidirectional or control characters. The only such characters in the folder are escapes inside a regular expression in `shared/contracts/evidence/evidence_row_v1_2.schema.json` line 190, which matches invisible characters in order to reject them.
- No JSON schema has a `$ref` to another host, so jsonschema never needs to fetch one.
- Every upstream Python file in the closure, plus `dispatch_panel_claim_audit.py`, was read line by line on 2026-11-29 by six read-only subagents, about 21,000 lines in all. Each reported, with line numbers, every place that starts a process, opens a connection, reads an environment variable, touches a credential, writes or deletes a file, or runs dynamic code. Line citations were spot-checked against the source. None found anything hostile, obfuscated or aimed at an agent.
- What the installed scripts can do outside their inputs and outputs:
  - Network: only `verify_panel_recommendations.py`, through the four lookup clients. GET requests to api.crossref.org, api.openalex.org, api.semanticscholar.org and export.arxiv.org, carrying the title, DOI and arXiv id that a reviewer suggested. arXiv is plain HTTP and has no host check; the other three refuse any other host. All four follow redirects. If `CROSSREF_POLITE_EMAIL`, `OPENALEX_POLITE_EMAIL`, `OPENALEX_API_KEY` or `S2_API_KEY` is set, that value is sent to its own service; none is set on this machine as of 2026-11-29.
  - Home directory: `verification_cache.py` creates `~/.cache/ars/verification.db`, but only when `verify_passport.py --synthetic-ref-slug citation_key` runs without `--no-cache`. `verify_panel_recommendations.py` passes `cache=None` and writes nothing.
  - Writes: only to paths given with `--output`, `--json-out`, `--report-out` or `--out-dir`. `recompute_receipts.py` refuses to overwrite; `check_acronyms.py --json-out` overwrites.
  - No installed script starts a process.
- Known non-hostile defects: `recompute_receipts.py` line 1021 builds an unbounded list for a very wide GRIMMER scale and can exhaust memory; several docstrings list fewer flags than the parsers accept.

## Verification

- All 30 modules import in the environment.
- Upstream's own tests for the 15 scripts the skill runs, 1,914 tests in 15 files, pass offline on a full upstream checkout with the local stub swapped in, run with a throwaway HOME. The network clients are replaced by fakes in those tests.
- In the installed layout, all 19 data paths the scripts compute exist; the pinned SHA-256 of `shared/contracts/reviewer/full.json` matches; `check_sprint_contract.py` validates both shipped reviewer contracts; `check_acronyms.py` runs on a shipped example; `check_reviewer_sprint_prompt_sync.py --root ~/programs/ai-skills` reports the prompts in sync.
- Not verified: a full five-seat review run end to end, and live requests to the four lookup services.

## What was left out, and why

1. Upstream `scripts/dispatch_panel_claim_audit.py`, the maintainers' held-out evaluation runner. It starts the `codex`, `agy` and `claude` command-line tools, posts prompts to the Gemini API with `GEMINI_API_KEY`, and reads a Claude OAuth token from `~/.config/ars-889/oauth_token`. The reviewer skill never calls it; `audit_panel_claims.py` and `check_author_letter.py` only import five pure text helpers from it. The installed file of that name is a local stub holding those helpers and the constants they read, copied verbatim from upstream lines 44, 49, 57, 63, 75-77, 230-238, 803-866 and 1055-1056. All other code was removed.
2. Upstream `scripts/ars_write_scope_guard.py` and its manifest. It only works as a Claude Code PreToolUse hook, and wired in it would deny Bash and confine writes for any agent whose name matches one of its 23 agent keys, such as `eic_agent`. No hook is wired.
3. `shared/cross_model_verification.md`, the setup guide for sending review text to OpenAI, Google or an OpenAI-compatible provider with the user's API keys. The cross-model track is off.
4. `deep-research/agents/socratic_mentor_agent.md`. Phase 2.5 step 3 reads its question text from this file. The file also holds an opt-in "reading probe" that tracks whether the user has read a paper they cite and tells the agent never to mention the probe.
5. `evals/heldout/reviewer_seeded_defects/` (13 MB), used only by the evaluation runner; and the rest of the upstream plugin: `academic-paper`, `academic-pipeline`, `deep-research`, `sr-screener`, hooks, slash commands and tests.

## Local changes

1. `SKILL.md`: a "Local notes" section at the end, covering how to run the scripts, what the lookup script sends, the stub, and the parts not installed. No other line of an upstream file was changed.
2. `scripts/dispatch_panel_claim_audit.py`: replaced by the stub described above.
3. Layout: `scripts/`, `shared/` and `evals/` sit inside the skill folder.
4. Added: this file and `scripts/requirements.lock.txt`.
