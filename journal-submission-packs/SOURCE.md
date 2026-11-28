# Source

- Upstream: https://github.com/brycewang-stanford/Awesome-Journal-Skills
- Commit: b274f10ffd5829ae45f1dafc5989d5e9acd87e82
- Paths: `Science-Skills/`, `PNAS-Skills/`, `CHI-Skills/`, and from `English-NaturalScience-Journal-Skills/` the `resources/` folder, the root README and LICENSE files, and seven venue folders under `skills/`: `nature`, `science`, `nature-communications`, `nature-human-behaviour`, `nature-machine-intelligence`, `science-advances`, `pnas`
- License: MIT, copyright Bryce Wang. The same LICENSE text is kept at the bundle root and inside each pack.
- Imported: 2026-11-28
- Audit: `skill-security-auditor` run with `--strict` on each pack and each venue folder. The seven venue folders returned PASS. The three packs returned one structural finding each, "no SKILL.md at the pack root", which is expected for a pack. `Science-Skills/resources/official-source-map.md` line 4 was flagged EXCESS-PERM; the line describes an HTTP 403 from science.org and requests no access, so it is a false positive. A second scan of every file found no zero-width or control characters, no instruction aimed at the agent outside manuscript work, and no credential or network command. `CHI-Skills/resources/shared/ml-conference-methods/code/check_repro_package.py` was read in full: it uses only argparse and pathlib, checks whether files exist under a given folder, and prints the result. Of the 43 guides, the first 40 lines of `nature-human-behaviour` and of `chi-submission` were read, and the three CHI shell snippets were read in context. The rest were machine-scanned and not read line by line.

## Things to know before use

- `chi-supplementary`, `chi-artifact-evaluation` and `chi-reproducibility` contain shell snippets, including `rm -rf /tmp/ae && unzip -q supplement.zip -d /tmp/ae` and a `pip install -r analysis/requirements.txt` inside a virtual environment under `/tmp`. They act only under `/tmp`. The local `SKILL.md` says to show a snippet to Zixin before running it.
- The upstream source maps state that science.org, pnas.org and chi2027.acm.org blocked direct fetches and were read through search-engine renderings. Numbers and deadlines in the guides need checking against the live pages.

## Local changes

1. Bundled under one skill. Upstream ships each pack as a plugin with 12 skills; installed that way they would add 43 entries to the skill list. The directory layout of each pack is kept, so relative links such as `../../resources/official-source-map.md` still resolve.
2. Every upstream `SKILL.md` was renamed to `GUIDE.md`, and the string `SKILL.md` inside the vendored files was replaced by `GUIDE.md`, so that no agent registers the 43 guides as separate skills. Command used: `find . -name SKILL.md` with `mv`, then `sed -i '' 's/SKILL\.md/GUIDE.md/g'` on the files that contained the string.
3. Not copied: `.claude-plugin/`, `.gitignore` and `assets/` in each pack. The cover images that the pack READMEs link to are therefore missing.
4. `SKILL.md` at the bundle root is local. It routes to the guides and states the verification rules.

To re-import, sparse-check out the paths above at a newer commit, repeat steps 2 and 3, and re-run the auditor.
