# Renders a 1200x630 branded cover for each article -> assets/blog/<slug>.png (skips ones that exist). Used by build.py and the engine.
import os, glob, subprocess, json, yaml, re
MOTIFS = ['radar', 'cards', 'cv']
TEMPLATE = '''<!DOCTYPE html><html><head><meta charset="utf-8">{fonts}<style>
body{{margin:0;width:1200px;height:630px;background:{bg};font-family:"Instrument Sans",system-ui,sans-serif;color:{fg};position:relative;overflow:hidden}}
.mark{{position:absolute;left:64px;top:56px;width:72px}}
.kicker{{position:absolute;left:150px;top:72px;font-size:24px;letter-spacing:.02em;color:#D98E32;font-weight:500}}
h1{{position:absolute;left:64px;top:180px;margin:0;font-family:Fraunces,Georgia,serif;font-weight:500;font-size:{size}px;line-height:1.05;letter-spacing:-.025em;width:700px}}
.d{{position:absolute;left:64px;bottom:52px;font-size:24px;color:#D98E32;font-weight:500}}
.art{{position:absolute;right:0;top:0;width:470px;height:630px}}
</style></head><body><img class="mark" src="../assets/mark.svg"><div class="kicker">Job search guide</div><h1>{title}</h1><div class="d">searchjob.io/blog</div>{art}</body></html>'''
ART = {
'radar': '<svg class="art" viewBox="0 0 470 630"><g transform="translate(300 315)"><circle r="60" fill="none" stroke="{fg}" stroke-opacity=".18" stroke-width="2"/><circle r="130" fill="none" stroke="{fg}" stroke-opacity=".18" stroke-width="2"/><circle r="200" fill="none" stroke="{fg}" stroke-opacity=".14" stroke-width="2"/><path d="M0 0 L0 -200 A200 200 0 0 1 141 -141 Z" fill="#D98E32" fill-opacity=".35"/><line x1="0" y1="0" x2="141" y2="-141" stroke="#D98E32" stroke-width="4" stroke-linecap="round"/><circle cx="90" cy="-120" r="9" fill="#D98E32"/><circle cx="-140" cy="40" r="9" fill="#D98E32"/><circle cx="60" cy="150" r="9" fill="#D98E32"/><circle cx="-60" cy="-160" r="7" fill="{fg}"/><circle r="8" fill="{fg}"/></g></svg>',
'cards': '<svg class="art" viewBox="0 0 470 630">{cards}</svg>',
'cv': '<svg class="art" viewBox="0 0 470 630"><g transform="translate(130 110)"><rect width="260" height="400" rx="16" fill="{fg}" fill-opacity=".12"/><rect x="28" y="36" width="120" height="14" rx="7" fill="{fg}" fill-opacity=".55"/><rect x="28" y="64" width="200" height="10" rx="5" fill="{fg}" fill-opacity=".3"/><rect x="28" y="84" width="170" height="10" rx="5" fill="{fg}" fill-opacity=".3"/><rect x="28" y="130" width="90" height="12" rx="6" fill="#D98E32"/><rect x="28" y="156" width="204" height="10" rx="5" fill="{fg}" fill-opacity=".3"/><rect x="28" y="176" width="140" height="10" rx="5" fill="#D98E32" fill-opacity=".8"/><rect x="28" y="196" width="190" height="10" rx="5" fill="{fg}" fill-opacity=".3"/><rect x="28" y="242" width="90" height="12" rx="6" fill="#D98E32"/><rect x="28" y="268" width="204" height="10" rx="5" fill="{fg}" fill-opacity=".3"/><rect x="28" y="288" width="120" height="10" rx="5" fill="#D98E32" fill-opacity=".8"/><rect x="28" y="308" width="180" height="10" rx="5" fill="{fg}" fill-opacity=".3"/><circle cx="232" cy="36" r="22" fill="#D98E32"/><path d="M222 36l7 7 13-14" fill="none" stroke="#17443A" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></g></svg>'}
def cards_svg(fg):
    import random; random.seed(7); out = ''
    for i in range(14):
        x, y, w = random.randint(60, 380), random.randint(40, 560), random.randint(60, 150)
        out += f'<rect x="{x}" y="{y}" width="{w}" height="38" rx="8" fill="{fg}" fill-opacity="{random.choice([".12",".2",".3"])}" transform="rotate({random.randint(-14,14)} {x} {y})"/>'
        if i % 4 == 0: out += f'<circle cx="{x+w+10}" cy="{y+19}" r="7" fill="#D98E32"/>'
    return out
def render(slug, title, idx, fonts=''):
    out = f'assets/blog/{slug}.png'
    if os.path.exists(out): return out
    os.makedirs('assets/blog', exist_ok=True)
    dark = idx % 2 == 0
    bg, fg = ('#17443A', '#FAF8F3') if dark else ('#FAF8F3', '#17443A')
    motif = 'radar' if any(k in slug for k in ('radius','remote','near','local')) else 'cv' if any(k in slug for k in ('cv','ats','resume','keyword')) else 'cards'
    art = ART[motif].format(fg=fg, cards=cards_svg(fg) if motif == 'cards' else '')
    size = 64 if len(title) < 45 else 54 if len(title) < 65 else 46
    html = TEMPLATE.format(fonts=fonts, bg=bg, fg=fg, title=title, size=size, art=art)
    os.makedirs('_tmp', exist_ok=True); open(f'_tmp/{slug}.html', 'w').write(html)
    js = f"""import {{chromium}} from '/opt/npm-tools/node_modules/playwright/index.mjs';
const b=await chromium.launch({{executablePath:process.env.CHROME||'/usr/bin/google-chrome',headless:true,args:['--no-sandbox']}});
const p=await b.newPage({{viewport:{{width:1200,height:630}}}});await p.goto('file://{os.path.abspath("_tmp/"+slug+".html")}');await p.waitForTimeout(600);
await p.screenshot({{path:'{os.path.abspath(out)}'}});await b.close();"""
    open('_tmp/shot.mjs', 'w').write(js)
    subprocess.run(['node', '_tmp/shot.mjs'], check=True)
    return out
def default_fonts():
    nm = os.path.abspath('node_modules')
    return ('<style>@font-face{font-family:Fraunces;src:url(file://'+nm+'/@fontsource-variable/fraunces/files/fraunces-latin-wght-normal.woff2) format("woff2");font-weight:100 900}@font-face{font-family:"Instrument Sans";src:url(file://'+nm+'/@fontsource-variable/instrument-sans/files/instrument-sans-latin-wght-normal.woff2) format("woff2");font-weight:400 700}</style>') if os.path.isdir(nm) else '<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500&family=Instrument+Sans:wght@400;500&display=swap" rel="stylesheet">'
if __name__ == '__main__':
    fonts = default_fonts()
    for i, f in enumerate(sorted(glob.glob('articles/*.md'))):
        meta = yaml.safe_load(open(f).read().split('---', 2)[1]); print(render(meta['slug'], meta['title'], i, fonts))
