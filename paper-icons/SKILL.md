---
name: paper-icons
description: "Open-source icons for paper schematics, overview figures, slides and posters: 480 SVG icons (Lucide, Tabler, Phosphor, Phosphor duotone, cv-gfx-ml-icons) under ISC, MIT or CC0, no attribution needed, with browsable galleries and a recolour script. Use when a figure needs icons for agents, teams, humans, messages, voting, hierarchy, tools, checking, memory, cost, time or task types (retail, web search, travel, cards, rooms), or when Zixin asks for icons for a paper figure."
---

# Paper icons

Icons for schematic panels in Zixin's papers. Every icon here may be redistributed and used in publications and
commercial work without attribution; the licence texts are in `licenses/`.

## What is here

| Folder | Count | Licence | Style |
|---|---|---|---|
| `assets/icons/lucide` | 177 | ISC | 24 px line icons, stroke `currentColor` |
| `assets/icons/tabler` | 131 | MIT | 24 px line icons, stroke `currentColor` |
| `assets/icons/phosphor` | 114 | MIT | regular weight, fill `currentColor` |
| `assets/icons/duotone` | 51 | MIT | Phosphor duotone, second tone at 20% opacity |
| `assets/icons/cv-gfx` | 7 | CC0 | small graphics and neural-network drawings |

Sources: the curated set Mizar77/ml-paper-icons (commit a6e73a0, which redistributes Lucide, Tabler and Phosphor)
and tovacinni/cv-gfx-ml-icons (commit 75bc108), downloaded 2026-12-03.

Left out on purpose. Company and model logos (ml-paper-icons `brand/`, the Lobe Icons package) are trademarks; papers
name models in text. LLM-visuals figures are CC BY 4.0 and need a credit line. Both are kept locally only, in
`~/programs/paper-figure-icons/`, with their own gallery `ALL.html`.

## How to use

1. Browse. Open `gallery/CONCEPTS.html` for candidates grouped by the concepts our multi-agent papers draw (single
   agent, team, human, discussion, voting, hierarchy, tools, checking, memory, right and wrong, cost and time,
   charts, and the five task types), or `gallery/ALL.html` for everything with a name filter. Each tile shows the
   file path; click it to select and copy.
2. Recolour and size. `python3 -I scripts/recolor.py bot users message-circle --color "#2f4b7c" --size 48 --out <figure dir>`
   writes `<set>_<name>.svg` copies with the colour fixed. A bare name is looked up in lucide, tabler, phosphor,
   duotone, cv-gfx in that order; pass a path to pick a specific set.
3. Place. In matplotlib, rasterise the SVG at the final size or place it in the vector compositing step of the figure
   pipeline; in Inkscape, Illustrator, PowerPoint or Keynote, import the SVG directly.
4. Match the figure's own style. Colours follow the figure ruleset in use; for Zixin's papers that is her own aquarel
   `scientific` theme, not the nature-figure warm palette. Use one icon family per figure (do not mix Lucide line
   icons with Phosphor filled icons in one panel) and one stroke weight.

## Gaps

Retail (τ-bench), card selection (Wason) and room assignment have one candidate icon each. Draw those as simple
vector shapes in the figure script, or look for more icons at bioicons.com, Health Icons or the full upstream Lucide,
Tabler and Phosphor sets, keeping the same licence check.

## Maintenance

After adding icons to `assets/icons/<set>/`, add the set to `SETS` in `scripts/build_gallery.py`, copy its licence
into `licenses/`, and run `python3 -I scripts/build_gallery.py`. Never add an icon whose licence requires
attribution or forbids redistribution, and never inline third-party SVG with a `<script>` element.
