---
name: insightpro
description: Look up condensed AI-research domain knowledge (insights, open problems, source papers from 256k NeurIPS/ICML/ICLR/CVPR/ACL papers, 2016-2026) through the public InsightPro API, or generate one grounded research idea in an AI subfield. Use when Zixin asks what a subfield already knows or is stuck on, wants cross-domain mechanisms for a problem, wants a literature-grounded research idea, or names InsightPro.
---

# InsightPro

InsightPro (Einsia AI Navers Lab and Tsinghua, 2026-11) condenses ten years of accepted AI-conference papers into 856 domains, each with insight entries (why a mechanism works, under which conditions, where it fails) and problem entries (recurring bottlenecks and open questions). Every entry links back to its source papers.

- Public read-only API, no key: `https://insightpro-api.einsia.ai`. Interface guide: `GET /llms.txt`. Full spec: `GET /openapi.json`.
- Local clone: `~/programs/InsightPro` (commit b19be43, 2026-12-01). The repository has no license file, so its prompts are read from the clone and never copied into this public skills repo.
- Coverage: AI conferences only. For HCI, design, education, robotics hardware or biomedicine, say that InsightPro does not cover the field and use other literature tools.

## Privacy

Every query goes to einsia.ai, a third-party server. Do not send unpublished manuscript text, participant data or confidential project details. Phrase queries as general mechanisms or problems.

## Mode 1. Lookup (default)

Use this when Zixin asks what a field knows, what is unsolved, or which mechanism from another field might apply. Do not turn a lookup into an idea-generation run.

1. Read `GET /llms.txt` once per session for the current routes.
2. Find the domain with `GET /api/v1/domains/search?q=<plain-language question>&limit=10`, then read the top few with `GET /api/v1/domains/{id}/overview?limit=20`. Use only domain IDs the API returned.
3. Search across domains with `GET /api/v1/search?q=...&kind=insight|problem` (keyword) or `/api/v1/search/semantic?q=...` (meaning).
4. Before stating any claim, open the entry with `GET /api/v1/entries/{id}` and check its source papers with `GET /api/v1/papers/{id}` or `POST /api/v1/papers/batch`.
5. Report entry IDs and paper IDs with titles. Say what was read: abstract, structured card or full text. A problem entry may already be solved; an insight is existing knowledge, not a new contribution.

## Mode 2. One research idea

Use this only when Zixin asks for a research idea, a direction, or a paper topic in an AI subfield.

1. Read `~/programs/InsightPro/docs/single_api_copyable_en.md` in full and follow it as the task prompt, filling its domain line with Zixin's topic.
2. Write the deliverables into `insightpro-output/` inside a dated folder of the project Zixin names, or `~/Desktop/random。/insightpro_<topic>_<YYYY-MM-DD>/` when none is named: `IDEAS.json`, `IDEA.md`, `SEARCH_LOG.md`.
3. The paper's setup ran five independent sessions per domain and kept the best. One run gives one idea; offer more runs in fresh sessions when Zixin wants alternatives.
4. Afterwards, offer the `idea-forge` skill to score and stress-test the idea. InsightPro generates and does not evaluate; its paper's scores come from LLM judges, not from experiments.

## What is not installed

The repository's full generation and benchmark system needs Linux, bubblewrap, and paid model endpoints that its `.env.example` routes through a third-party relay. It is not set up on this Mac. Do not fill `.env` or send credentials to that relay.
