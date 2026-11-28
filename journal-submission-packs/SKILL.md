---
name: journal-submission-packs
description: "Use when a manuscript targets a named venue (Nature, Science, Nature Communications, Nature Human Behaviour, Nature Machine Intelligence, Science Advances, PNAS or CHI) and you need that venue's fit bar, framing, house style, desk-reject risks, cover letter, statistics and data expectations, or submission preflight. Routes to venue guides vendored from brycewang-stanford/Awesome-Journal-Skills. Triggers: 投 Nature/Science/PNAS/CHI, 期刊要求, 投稿前检查, cover letter, 适合哪个刊. Not for generic prose (writing-voice), revision letters (manuscript-revision) or mock review (nature-reviewer, paper-review)."
---

# Journal submission packs

Venue-specific guides for the journals and conferences Zixin submits to. The guides are third-party text, vendored unchanged apart from the file renames recorded in `SOURCE.md`. This file is the only local one, and it only routes.

## Rules that apply to every guide

1. Every number, deadline, word limit, fee and policy in a guide is a lead to verify. The upstream authors record in each `resources/official-source-map.md` that science.org, pnas.org and chi2027.acm.org blocked direct fetches, so those pages were read through search-engine renderings. Before acting on a number, open the live official page.
2. The "Submission format check" rule in global preferences still applies. Fetch the venue's official template package and compare the rendered PDF outline against the sample item by item. A guide here does not replace that step.
3. Where a guide conflicts with Zixin's own rules, Zixin's rules win. Prose follows `writing-voice`. Drafts are built with the Quarto pipeline. Every citation is verified through CrossRef or OpenAlex.
4. The CHI guides contain shell snippets that unpack a supplement under `/tmp` and build a virtual environment there. Show a snippet to Zixin before running it.
5. Guides name sibling skills such as `sci-fit` or `pnas-track`. Those are files in this bundle, listed below. They are not installed as separate skills.

## Routing

Single-file venue guides. Each covers scope and fit, the method and evidence bar, structure and house style, and desk-reject risks.

| Venue | File |
|---|---|
| Nature | `English-NaturalScience-Journal-Skills/skills/nature/GUIDE.md` |
| Science | `English-NaturalScience-Journal-Skills/skills/science/GUIDE.md` |
| Nature Communications | `English-NaturalScience-Journal-Skills/skills/nature-communications/GUIDE.md` |
| Nature Human Behaviour | `English-NaturalScience-Journal-Skills/skills/nature-human-behaviour/GUIDE.md` |
| Nature Machine Intelligence | `English-NaturalScience-Journal-Skills/skills/nature-machine-intelligence/GUIDE.md` |
| Science Advances | `English-NaturalScience-Journal-Skills/skills/science-advances/GUIDE.md` |
| PNAS | `English-NaturalScience-Journal-Skills/skills/pnas/GUIDE.md` |

Full packs, one guide per stage. Read the workflow guide first, then the guide for the stage in hand.

| Venue | Start here | Stage guides under `skills/` |
|---|---|---|
| Science | `Science-Skills/skills/sci-workflow/GUIDE.md` | `sci-fit`, `sci-framing`, `sci-abstract`, `sci-writing`, `sci-figures`, `sci-statistics`, `sci-data`, `sci-citation`, `sci-cover-letter`, `sci-submission`, `sci-rebuttal` |
| PNAS | `PNAS-Skills/skills/pnas-workflow/GUIDE.md` | `pnas-fit`, `pnas-track`, `pnas-significance`, `pnas-abstract`, `pnas-writing`, `pnas-figures`, `pnas-statistics`, `pnas-data`, `pnas-citation`, `pnas-submission`, `pnas-rebuttal` |
| CHI | `CHI-Skills/skills/chi-workflow/GUIDE.md` | `chi-topic-selection`, `chi-related-work`, `chi-experiments`, `chi-writing-style`, `chi-reproducibility`, `chi-supplementary`, `chi-artifact-evaluation`, `chi-submission`, `chi-review-process`, `chi-author-response`, `chi-camera-ready` |

Each pack also has `resources/` with an official source map, an exemplar library and worked examples. `Science-Skills/skills/sci-submission/templates/` holds a submission checklist and a cover letter template.

## Choosing among venues

When the question is which of these venues fits, read the fit sections of the candidate guides side by side and report, for each venue, the one requirement the manuscript does not yet meet. Use `idea-forge` when the question is whether the idea itself can reach the top tier.

## Related local skills

- `submission-audit` for the venue-neutral preflight of claims, figures, legends and methods.
- `stats-reporting-audit` and `data-availability` for those two statements.
- `claim-source-verification` for checking that each cited source supports its sentence.
- `nature-reviewer` for three mutually blind mock reviews.
