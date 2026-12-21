"""Builds the blueprint-theme animated SVG cards for the @Majortarif profile README.
Run: python tools/blueprint.py <anek-latin-800.woff2> <assets dir>
The font is Anek Bangla Latin 800 (SIL Open Font License), embedded as base64.
"""
import base64
import sys
from pathlib import Path
from xml.sax.saxutils import escape

FONT64 = base64.b64encode(Path(sys.argv[1]).read_bytes()).decode()
OUT = Path(sys.argv[2] if len(sys.argv) > 2 else 'assets')
OUT.mkdir(parents=True, exist_ok=True)

PAPER = '#0d2847'
PAPER_D = '#0a2140'
GRID = '#3d6a9e'
LINE = '#e6f0ff'
DIM = '#9cc0ea'
RED = '#ff6b5b'
MONO = "'Consolas','DejaVu Sans Mono','Menlo','Liberation Mono','Courier New',monospace"

CSS = f"""
@font-face{{font-family:'Bp';src:url(data:font/woff2;base64,{FONT64}) format('woff2');font-weight:800}}
.h{{font-family:'Bp','Arial Black',sans-serif;font-weight:800}}
.m{{font-family:{MONO};font-weight:700}}
.fin{{opacity:0;animation:on .4s ease forwards}}
@keyframes on{{to{{opacity:1}}}}
@keyframes blink{{0%,49%{{opacity:1}}50%,100%{{opacity:.2}}}}
@keyframes draw{{to{{stroke-dashoffset:0}}}}
@keyframes fillin{{to{{fill-opacity:1}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.fin{{opacity:1}}.dr{{stroke-dashoffset:0!important;fill-opacity:1!important}}}}
"""


def svg(w, h, body, css='', title=''):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(title)}">'
            f'<title>{escape(title)}</title><style>{CSS}{css}</style>{body}</svg>')


def t(text, x, y, size, color=LINE, cls='m', anchor='start', extra=''):
    return f'<text class="{cls}" x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}" {extra}>{escape(text)}</text>'


def sheet(w, h, pid):
    """Blueprint paper: minor and major grid, a double border and zone letters."""
    out = [f'<defs><pattern id="{pid}s" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20,0 H0 V20" fill="none" stroke="{GRID}" stroke-opacity=".22" stroke-width="1"/></pattern>'
           f'<pattern id="{pid}b" width="100" height="100" patternUnits="userSpaceOnUse"><path d="M100,0 H0 V100" fill="none" stroke="{GRID}" stroke-opacity=".45" stroke-width="1"/></pattern></defs>',
           f'<rect width="{w}" height="{h}" rx="14" fill="{PAPER}"/><rect x="16" y="16" width="{w-32}" height="{h-32}" fill="url(#{pid}s)"/>'
           f'<rect x="16" y="16" width="{w-32}" height="{h-32}" fill="url(#{pid}b)"/>'
           f'<rect x="16" y="16" width="{w-32}" height="{h-32}" fill="none" stroke="{LINE}" stroke-width="2"/>'
           f'<rect x="8" y="8" width="{w-16}" height="{h-16}" rx="10" fill="none" stroke="{DIM}" stroke-opacity=".6"/>']
    for i in range(1, w // 200 + 1):
        x = i * 200 - 100
        if x < w - 30:
            out.append(t('ABCDEFGH'[i - 1], x, 13, 9, DIM, anchor='middle'))
    return ''.join(out)


def arrow_dim(x1, x2, y, label, begin=0):
    return (f'<g class="fin" style="animation-delay:{begin}s">'
            f'<line x1="{x1}" y1="{y-14}" x2="{x1}" y2="{y+6}" stroke="{DIM}"/><line x1="{x2}" y1="{y-14}" x2="{x2}" y2="{y+6}" stroke="{DIM}"/>'
            f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{DIM}"/>'
            f'<path d="M{x1},{y} l10,-4 v8z M{x2},{y} l-10,-4 v8z" fill="{DIM}"/>'
            f'<rect x="{(x1+x2)/2 - len(label)*4.3 - 8:.0f}" y="{y-9}" width="{len(label)*8.6 + 16:.0f}" height="18" fill="{PAPER}"/>'
            + t(label, (x1 + x2) / 2, y + 5, 13, DIM, anchor='middle') + '</g>')


# ------------------------------------------------------------------ hero
def hero():
    W, H = 1200, 540
    b = [sheet(W, H, 'hg')]
    # name drawn as an outline, then filled
    for i, (word, y) in enumerate([('TARIFUL', 150), ('HOQUE', 262)]):
        b.append(f'<text class="h dr" x="44" y="{y}" font-size="118" letter-spacing="4" fill="{LINE}" fill-opacity="0" stroke="{LINE}" stroke-width="1.6" '
                 f'stroke-dasharray="900" stroke-dashoffset="900" style="animation:draw 2.4s ease {0.2 + i*0.5}s forwards, fillin .8s ease {2.4 + i*0.5}s forwards">{word}</text>')
    b.append(arrow_dim(44, 520, 296, 'CSE GRADUATE · EAST WEST UNIVERSITY', 2.6))
    roles = [('AI & ML', 'Gemini, RAG, scikit-learn'), ('FULL-STACK', 'Next.js, Supabase, serverless'), ('SQA & SECURITY', 'Playwright, k6, OWASP')]
    for i, (k, v) in enumerate(roles):
        y = 344 + i * 30
        b.append(f'<g class="fin" style="animation-delay:{3.0 + i*0.3:.1f}s"><rect x="44" y="{y-13}" width="10" height="10" fill="none" stroke="{RED}" stroke-width="2"/>'
                 + t(k, 66, y - 3, 16, LINE) + t(v, 230, y - 3, 15, DIM) + '</g>')
    # system elevation: how I ship
    ox, oy = 652, 60
    b.append(t('SYSTEM ELEVATION · HOW I SHIP', ox, oy, 13, DIM))
    boxes = [('BROWSER', 'Bangla-first UI', ox, oy + 30), ('EDGE API', 'keys stay here', ox + 180, oy + 30),
             ('LLM / RAG', 'Gemini · embeddings', ox + 360, oy + 30), ('DATABASE', 'Supabase · Postgres', ox + 180, oy + 150),
             ('TESTS', 'Vitest · Playwright', ox, oy + 150), ('DEPLOY', 'Vercel · Netlify', ox + 360, oy + 150)]
    for i, (name, sub, x, y) in enumerate(boxes):
        b.append(f'<g class="fin" style="animation-delay:{0.6 + i*0.25:.2f}s"><rect x="{x}" y="{y}" width="140" height="70" fill="{PAPER_D}" stroke="{LINE}" stroke-width="1.6"/>'
                 f'<path d="M{x},{y+8} h-6 M{x+140},{y+8} h6" stroke="{DIM}"/>'
                 + t(name, x + 70, y + 30, 16, LINE, anchor='middle') + t(sub, x + 70, y + 52, 11, DIM, anchor='middle') + '</g>')
    wires = [f'M{ox+140},{oy+65} H{ox+180}', f'M{ox+320},{oy+65} H{ox+360}', f'M{ox+250},{oy+100} V{oy+150}',
             f'M{ox+70},{oy+150} V{oy+100}', f'M{ox+140},{oy+185} H{ox+180}', f'M{ox+320},{oy+185} H{ox+360}']
    for i, d in enumerate(wires):
        b.append(f'<path d="{d}" fill="none" stroke="{DIM}" stroke-width="1.6" stroke-dasharray="5 4" class="fin" style="animation-delay:{2.0 + i*0.1:.1f}s"/>')
    # packets travelling along the main flow
    for k, (d, dur, beg) in enumerate([(f'M{ox+140},{oy+65} H{ox+180}', 1.2, 2.4), (f'M{ox+320},{oy+65} H{ox+360}', 1.2, 2.8),
                                       (f'M{ox+250},{oy+100} V{oy+150}', 1.4, 3.1), (f'M{ox+70},{oy+150} V{oy+100}', 1.6, 3.4),
                                       (f'M{ox+320},{oy+185} H{ox+360}', 1.2, 3.7)]):
        b.append(f'<circle r="4" fill="{RED}" opacity="0"><set attributeName="opacity" to="1" begin="{beg}s"/>'
                 f'<animateMotion dur="{dur}s" begin="{beg}s" repeatCount="indefinite" path="{d}"/></circle>')
    b.append(t('FIG. 1  UI → server API → AI or data. Tested, then shipped live.', ox, oy + 250, 12, DIM))
    # redline callout
    b.append(f'<g class="fin" style="animation-delay:4.0s"><ellipse cx="700" cy="420" rx="118" ry="34" fill="none" stroke="{RED}" stroke-width="2.2" transform="rotate(-3 700 420)"/>'
             + t('OPEN TO AI/ML ROLES', 700, 426, 16, RED, anchor='middle')
             + f'<path d="M590,410 C560,395 540,372 512,356" fill="none" stroke="{RED}" stroke-width="1.6"/><path d="M506,352 l13,1 l-6,9z" fill="{RED}"/></g>')
    # title block
    tx, ty, tw, th = W - 336, H - 122, 320, 106
    cells = [('DRAWN BY', 'T. HOQUE', 0, 0, 160), ('SHEET', '1 OF 1', 160, 0, 160),
             ('CHECKED', '353 AUTOMATED TESTS', 0, 35, 320), ('REV', '2026.12', 0, 70, 106), ('SCALE', '1:1', 106, 70, 107), ('SITE', 'DHAKA BD', 213, 70, 107)]
    b.append(f'<g class="fin" style="animation-delay:1.0s"><rect x="{tx}" y="{ty}" width="{tw}" height="{th}" fill="{PAPER_D}" stroke="{LINE}" stroke-width="1.6"/>')
    for k, v, dx, dy, cw in cells:
        b.append(f'<rect x="{tx+dx}" y="{ty+dy}" width="{cw}" height="35" fill="none" stroke="{LINE}" stroke-width=".8"/>'
                 + t(k, tx + dx + 6, ty + dy + 11, 8.5, DIM) + t(v, tx + dx + 6, ty + dy + 28, 13.5, LINE))
    b.append('</g>')
    b.append(t('@Majortarif · github.com/Majortarif', 44, H - 30, 12, DIM))
    return svg(W, H, ''.join(b), '', 'Blueprint drawing: the name Tariful Hoque is drawn in outline, CSE graduate from East West University. AI and ML, full-stack, SQA and security. A system diagram shows how every app ships: browser, edge API, LLM or RAG, database, tests and deploy. Red note: open to AI/ML roles.')


# ------------------------------------------------------------------ toolchain schematic
GROUPS = [
    ('AI · LLM', ['Gemini API', 'RAG', 'Embeddings', 'Prompt eng.', 'Claude API'], 60, 70),
    ('ML · DATA', ['scikit-learn', 'LightGBM', 'pandas', 'NumPy', 'FAISS'], 60, 250),
    ('WEB', ['Next.js', 'React', 'TypeScript', 'Tailwind', 'Supabase'], 60, 430),
    ('GAME', ['Three.js', 'WebGL2', 'Rapier', 'Web Audio', 'Vite'], 880, 70),
    ('QA · SECURITY', ['Playwright', 'Vitest', 'Postman', 'k6', 'OWASP ZAP'], 880, 250),
    ('DEVOPS', ['Git', 'GitHub Actions', 'Docker', 'Vercel', 'Netlify'], 880, 430),
]


def toolchain():
    W, H = 1200, 620
    b = [sheet(W, H, 'tc')]
    b.append(t('TOOLCHAIN SCHEMATIC', 44, 50, 22, LINE, 'h') + t('· every pin is a tool I have used in a shipped project', 320, 49, 13, DIM))
    cx, cy, cw, ch = 470, 230, 260, 200
    # chip
    b.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="6" fill="{PAPER_D}" stroke="{LINE}" stroke-width="2.4"/>'
             f'<circle cx="{cx+18}" cy="{cy+18}" r="5" fill="none" stroke="{DIM}"/>'
             + ''.join(f'<rect x="{cx-10}" y="{cy+18+i*18}" width="10" height="6" fill="{DIM}"/><rect x="{cx+cw}" y="{cy+18+i*18}" width="10" height="6" fill="{DIM}"/>' for i in range(10))
             + t('T. HOQUE', cx + cw / 2, cy + 92, 30, LINE, 'h', 'middle') + t('BUILD · TEST · SHIP', cx + cw / 2, cy + 120, 13, DIM, anchor='middle')
             + t('REV 2026.12', cx + cw / 2, cy + 176, 11, DIM, anchor='middle'))
    for gi, (name, tools, gx, gy) in enumerate(GROUPS):
        bw, bh = 260, 150
        right = gx > 600
        b.append(f'<g class="fin" style="animation-delay:{0.3 + gi*0.25:.2f}s"><rect x="{gx}" y="{gy}" width="{bw}" height="{bh}" fill="{PAPER_D}" stroke="{LINE}" stroke-width="1.6"/>'
                 f'<rect x="{gx}" y="{gy}" width="{bw}" height="28" fill="{GRID}" fill-opacity=".35" stroke="{LINE}" stroke-width="1.6"/>'
                 + t(f'U{gi+1}  {name}', gx + 12, gy + 19, 14, LINE))
        for k, tool in enumerate(tools):
            y = gy + 50 + k * 20
            px = gx if right else gx + bw
            b.append(f'<line x1="{px}" y1="{y-4}" x2="{px + (-8 if right else 8)}" y2="{y-4}" stroke="{DIM}" stroke-width="2"/>'
                     + t(f'{k+1:02d}', gx + 12, y, 10, DIM) + t(tool, gx + 40, y, 13.5, LINE))
        b.append('</g>')
        # trace from block to chip
        sx = gx + bw + 8 if not right else gx - 8
        sy = gy + bh / 2
        ex = cx - 10 if not right else cx + cw + 10
        ey = cy + 30 + gi % 3 * 70
        mid = (sx + ex) / 2
        d = f'M{sx},{sy} H{mid} V{ey} H{ex}'
        b.append(f'<path d="{d}" fill="none" stroke="{DIM}" stroke-width="1.8" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" class="dr" '
                 f'style="animation:draw 1s ease {1.4 + gi*0.25:.2f}s forwards"/>'
                 f'<circle r="3.5" fill="{RED}" opacity="0"><set attributeName="opacity" to="1" begin="{3 + gi*0.3:.1f}s"/>'
                 f'<animateMotion dur="2.2s" begin="{3 + gi*0.3:.1f}s" repeatCount="indefinite" path="{d}"/></circle>')
    b.append(t('Full list of 80+ tools in the tables below.', W / 2, H - 34, 12, DIM, anchor='middle'))
    return svg(W, H, ''.join(b), '', 'Toolchain schematic: a chip labelled T. Hoque is wired to six blocks. AI and LLM: Gemini API, RAG, embeddings, prompt engineering, Claude API. ML and data: scikit-learn, LightGBM, pandas, NumPy, FAISS. Web: Next.js, React, TypeScript, Tailwind, Supabase. Game: Three.js, WebGL2, Rapier, Web Audio, Vite. QA and security: Playwright, Vitest, Postman, k6, OWASP ZAP. DevOps: Git, GitHub Actions, Docker, Vercel, Netlify.')


# ------------------------------------------------------------------ footer
def footer():
    W, H = 1200, 150
    b = [sheet(W, H, 'ft')]
    b.append(f'<line x1="60" y1="96" x2="{W-60}" y2="96" stroke="{DIM}"/>')
    for i in range(0, 109):
        x = 60 + i * 10
        hgt = 14 if i % 10 == 0 else (9 if i % 5 == 0 else 5)
        b.append(f'<line x1="{x}" y1="96" x2="{x}" y2="{96 - hgt}" stroke="{DIM}"/>')
        if i % 10 == 0:
            b.append(t(str(i // 10), x, 116, 10, DIM, anchor='middle'))
    b.append(f'<path d="M0,-12 l7,12 h-14z" fill="{RED}" transform="translate(60 80)"><animateTransform attributeName="transform" type="translate" values="60 80;1140 80;60 80" dur="10s" repeatCount="indefinite"/></path>')
    b.append(t('END OF DRAWING · THANKS FOR READING', W / 2, 52, 20, LINE, 'h', 'middle'))
    return svg(W, H, ''.join(b), '', 'A blueprint ruler with a red marker sliding along it. End of drawing, thanks for reading.')


for fname, fn in [('bp-hero', hero), ('bp-toolchain', toolchain), ('bp-footer', footer)]:
    (OUT / f'{fname}.svg').write_text(fn(), encoding='utf-8')
    print(fname, (OUT / f'{fname}.svg').stat().st_size)
