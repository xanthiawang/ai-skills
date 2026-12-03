"""Copy icons with a fixed colour and size, ready to place in a figure. No third-party code.

Lucide, Tabler and Phosphor draw with currentColor; this writes a copy where currentColor is replaced by the given
colour and width and height are set. Duotone icons keep their built-in 20% opacity for the second tone.
Usage:  python3 -I recolor.py <icon path or name> [more ...] --color "#2f4b7c" [--size 48] [--out DIR]
A bare name is looked up in every set under assets/icons (first match wins, in the order lucide, tabler, phosphor,
duotone, cv-gfx). Writes <out>/<set>_<name>.svg; default out is the current directory.
"""
import argparse
import re
from pathlib import Path

ICONS = Path(__file__).resolve().parent.parent / 'assets' / 'icons'
ORDER = ['lucide', 'tabler', 'phosphor', 'duotone', 'cv-gfx']


def find(name):
    p = Path(name)
    if p.suffix == '.svg' and p.exists():
        return p
    for s in ORDER:
        q = ICONS / s / f'{name}.svg'
        if q.exists():
            return q
    raise SystemExit(f'icon not found: {name}')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('icons', nargs='+')
    ap.add_argument('--color', required=True)
    ap.add_argument('--size', type=int, default=None)
    ap.add_argument('--out', default='.')
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    for name in a.icons:
        p = find(name)
        svg = p.read_text().replace('currentColor', a.color)
        if a.size:
            svg = re.sub(r'(<svg\b[^>]*?)\swidth="[^"]*"', r'\1', svg, count=1)
            svg = re.sub(r'(<svg\b[^>]*?)\sheight="[^"]*"', r'\1', svg, count=1)
            svg = svg.replace('<svg', f'<svg width="{a.size}" height="{a.size}"', 1)
        dst = out / f'{p.parent.name}_{p.stem}.svg'
        dst.write_text(svg)
        print(dst)


if __name__ == '__main__':
    main()
