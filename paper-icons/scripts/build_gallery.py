"""Build the two browsing pages of the paper-icons skill. No network, no third-party code.

  gallery/ALL.html        every icon, one section per set, with a name filter
  gallery/CONCEPTS.html   candidates grouped by the concepts our multi-agent papers draw
Icons are shown as <img> from relative paths, so the pages work wherever the skill folder is.
Run from anywhere:  python3 -I <skill>/scripts/build_gallery.py
"""
import html
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ICONS = ROOT / 'assets' / 'icons'
GAL = ROOT / 'gallery'
SETS = [('lucide', 'Lucide', 'ISC'), ('tabler', 'Tabler', 'MIT'), ('phosphor', 'Phosphor', 'MIT'),
        ('duotone', 'Phosphor 双色', 'MIT'), ('cv-gfx', 'cv-gfx-ml-icons', 'CC0')]
CONCEPTS = [   # concept in our figures, file-name keywords
    ('单个智能体', ['bot', 'robot', 'cpu', 'brain']),
    ('团队、多个智能体', ['users', 'user-group', 'users-three', 'users-round', 'group']),
    ('人类被试、单个人', ['user', 'person', 'user-circle']),
    ('讨论、辩论、消息', ['message', 'messages', 'chat', 'chats', 'conversation']),
    ('投票、多数决', ['vote', 'thumb', 'checkbox', 'list-check', 'ballot']),
    ('编排者、层级、汇总', ['network', 'hierarchy', 'sitemap', 'git-fork', 'git-merge', 'tree', 'crown']),
    ('工具调用、查询', ['wrench', 'tool', 'search', 'magnifying', 'terminal', 'code']),
    ('审查、核验', ['check', 'shield', 'badge-check', 'circle-check', 'seal', 'gavel', 'scale']),
    ('记忆、台账', ['notebook', 'clipboard', 'database', 'archive', 'book', 'note']),
    ('对错、结果', ['circle-x', 'x-circle', 'x', 'target', 'trophy', 'award']),
    ('成本、token、时间', ['coin', 'coins', 'currency', 'clock', 'hourglass', 'timer', 'gauge']),
    ('图表、比较', ['chart', 'trending', 'bar']),
    ('τ-bench 零售', ['shopping', 'cart', 'store', 'package', 'receipt']),
    ('GAIA 网页检索', ['globe', 'world', 'browser', 'wikipedia']),
    ('TravelPlanner 旅行', ['plane', 'hotel', 'utensils', 'map', 'car', 'bed', 'route']),
    ('Wason 选卡', ['cards', 'card', 'playing']),
    ('分房间题', ['door', 'room', 'house', 'building', 'layout-grid']),
]
CSS = ('body{font-family:-apple-system,"PingFang SC",sans-serif;margin:0;color:#222}'
       'header{position:sticky;top:0;background:#fff;border-bottom:1px solid #ddd;padding:10px 20px;z-index:1}'
       'header input{font-size:15px;padding:5px 8px;width:260px;margin-right:12px}header a{font-size:12px;margin-right:10px;color:#2f4b7c}'
       'main{padding:0 20px 40px}h2{font-size:16px;margin:26px 0 8px}h2 span{color:#888;font-weight:400;font-size:12px}'
       '.g{display:flex;flex-wrap:wrap;gap:6px}.c{width:96px;border:1px solid #eee;border-radius:5px;padding:6px 3px;text-align:center}'
       '.c img{width:34px;height:34px}.n{font-size:10px;margin-top:3px;word-break:break-all;color:#444}'
       '.p{font-size:9px;color:#999;word-break:break-all;user-select:all}')
FILTER = ('<script>const q=document.getElementById("q");q.addEventListener("input",()=>{const v=q.value.trim().toLowerCase();'
          'document.querySelectorAll("[data-n]").forEach(e=>{e.style.display=!v||e.dataset.n.includes(v)?"":"none"})});</script>')


def cell(p, label):
    rel = p.relative_to(ROOT)
    return (f'<div class="c" data-n="{html.escape(p.stem.lower())}"><img src="../{urllib.parse.quote(str(rel))}" loading="lazy">'
            f'<div class="n">{html.escape(p.stem)}</div><div class="p">{html.escape(str(rel))}</div></div>')


def page(title, header, body):
    return (f'<!doctype html><meta charset="utf-8"><title>{html.escape(title)}</title><style>{CSS}</style>'
            f'<header><input id="q" placeholder="按名称筛选，例如 robot、users、chat" autofocus>{header}</header><main>{body}</main>{FILTER}')


def main():
    GAL.mkdir(exist_ok=True)
    allicons = [(folder, label, lic, p) for folder, label, lic in SETS for p in sorted((ICONS / folder).glob('*.svg'))]
    nav, body = [], []
    for i, (folder, label, lic) in enumerate(SETS):
        files = [x[3] for x in allicons if x[0] == folder]
        nav.append(f'<a href="#s{i}">{html.escape(label)} {len(files)}</a>')
        body.append(f'<h2 id="s{i}">{html.escape(label)} <span>{len(files)} 个 · {lic} · assets/icons/{folder}</span></h2>'
                    f'<div class="g">{"".join(cell(p, label) for p in files)}</div>')
    (GAL / 'ALL.html').write_text(page('全部图标', f'<b style="font-size:13px">{len(allicons)} 个图标</b> '
                                       '<a href="CONCEPTS.html">按概念分组</a><br>' + ' '.join(nav), ''.join(body)))
    body = []
    for concept, kws in CONCEPTS:
        def hit(name):
            s = name.lower()
            return any(s == k or s.startswith(k + '-') or s.endswith('-' + k) or f'-{k}-' in s or (len(k) > 4 and k in s) for k in kws)
        files = [(label, p) for _, label, _, p in allicons if hit(p.stem)]
        body.append(f'<h2>{html.escape(concept)} <span>{len(files)} 个候选</span></h2>'
                    f'<div class="g">{"".join(cell(p, label) for label, p in files)}</div>')
    (GAL / 'CONCEPTS.html').write_text(page('按概念分组的图标', '<a href="ALL.html">全部图标</a>', ''.join(body)))
    print(GAL / 'ALL.html', len(allicons), 'icons;', GAL / 'CONCEPTS.html', len(CONCEPTS), 'concepts')


if __name__ == '__main__':
    main()
