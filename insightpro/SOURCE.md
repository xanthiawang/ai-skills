# Source

- Upstream: https://github.com/Einsia/InsightPro
- Commit read: b19be43 (2026-12-01), cloned to `~/programs/InsightPro`
- License: none declared in the repository (GitHub reports no license). This skill is original text written for Zixin; it does not copy the repository's prompts or code, and points to the local clone instead.
- Imported: 2026-12-01
- Audit: README, docs/RUNNING.md, docs/single_api_copyable_en.md, requirements.txt and .env.example read in full; tools/library_client.py and tools/web_search.py scanned. The copyable prompt only issues read-only HTTP requests to the public API and writes into `insightpro-output/` in the working directory. web_search.py calls `pdftotext` through subprocess and otherwise uses public endpoints (arXiv, OpenAlex, Semantic Scholar, Crossref, DataCite). `.env.example` defaults model traffic to a third-party relay (sbtunnel.xiaoaojianghu.fun); not configured here. PASS for the API and prompt route.
- API check 2026-12-01: `/api/v1/stats` returned 105,159 entries (53,301 insights, 51,858 problems), 856 domains, 256,227 papers.

## Deployment

- Claude Code, Codex, Cursor: through `setup.sh` (on demand, model-invoked by the description).
- Gemini / Antigravity (2026-12-01): symlinked by hand into `~/.gemini/skills/insightpro` and `~/.gemini/config/skills/insightpro`, the two folders where Gemini-side skills already live on this Mac. `setup.sh` does not manage these links. No `disable-model-invocation`, so the agent loads it automatically when a request matches the description.
