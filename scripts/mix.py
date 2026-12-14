# Variations that merge "Glass card" (1) and "Editorial split" (4).
import sys; sys.argv = ['x']
exec(open('scripts/designs.py', encoding='utf-8').read().split('# A — Glass card')[0])

BLUR = '<filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="60"/></filter>'
def blobs(c1="#8fbf6a", c2="#e6edf3", c3="#2f4a2a"):
    return f'''<g filter="url(#blur)">
 <circle cx="700" cy="70" r="150" fill="{c1}" opacity=".55"><animate attributeName="cx" values="640;900;640" dur="12s" repeatCount="indefinite"/></circle>
 <circle cx="1050" cy="270" r="160" fill="{c2}" opacity=".35"><animate attributeName="cy" values="280;120;280" dur="14s" repeatCount="indefinite"/></circle>
 <circle cx="560" cy="330" r="120" fill="{c3}" opacity=".35"><animate attributeName="cx" values="560;800;560" dur="10s" repeatCount="indefinite"/></circle></g>'''
def info(x, y, gap=190):
    items = [("FOUNDER", "TAF Startup"), ("STUDY", "BSCS · COMSATS"), ("FOCUS", "Web · AI · Mobile")]
    return f'<g {F}>' + ''.join(f'<text x="{x+i*gap}" y="{y}" fill="#8b949e" font-size="12" letter-spacing="2">{a}</text><text x="{x+i*gap}" y="{y+21}" fill="#fff" font-size="16" font-weight="700">{b}</text>' for i, (a, b) in enumerate(items)) + '</g>'
def chips(x, y):
    out, cx = [], x
    for t in ["Founder · TAF", "BSCS · COMSATS", "Pakistan"]:
        w = len(t)*8.2 + 28
        out.append(f'<rect x="{cx}" y="{y}" width="{w}" height="30" rx="15" fill="#ffffff" fill-opacity=".08" stroke="#ffffff" stroke-opacity=".2"/><text x="{cx+w/2}" y="{y+20}" fill="#fff" font-size="13.5" font-weight="600" text-anchor="middle" {F}>{t}</text>')
        cx += w + 10
    return ''.join(out)
def underline(x, y): return f'<rect x="{x}" y="{y}" width="0" height="4" rx="2" fill="url(#ul)"><animate attributeName="width" values="0;130" dur="1.2s" fill="freeze"/></rect>'
UL = '<linearGradient id="ul"><stop offset="0" stop-color="#8fbf6a"/><stop offset="1" stop-color="#e6edf3"/></linearGradient>'
GLASS = 'fill="#ffffff" fill-opacity=".06" stroke="#ffffff" stroke-opacity=".18"'
def edge_glow(d): return f'<path d="{d}" stroke="#8fbf6a" stroke-width="4"/><path d="{d}" stroke="#e6edf3" stroke-width="10" stroke-opacity=".25"><animate attributeName="stroke-opacity" values=".1;.45;.1" dur="3s" repeatCount="indefinite"/></path>'

# V1: diagonal photo on the left (editorial) + glass card with blobs on the right
V1 = svg(f'''<rect width="1200" height="330" fill="#070b18"/>{blobs()}
<clipPath id="cut"><path d="M0 0H440L360 330H0Z"/></clipPath>
<image href="{PHOTO}" x="-40" y="-80" width="490" height="490" clip-path="url(#cut)"/>
{edge_glow("M440 0L360 330")}
<rect x="430" y="40" width="730" height="250" rx="24" {GLASS}/>
<text x="470" y="96" fill="#8b949e" font-size="15" font-weight="700" letter-spacing="6" {F}>I'M</text>
<text x="466" y="160" fill="#fff" font-size="64" font-weight="800" {F}>Asaid Faryad</text>
{underline(470, 176)}
{typing(470, 216, 21, "#e6edf3")}
{info(470, 250)}''', BLUR + UL)

# V2: mirrored — glass text on the left, diagonal photo on the right
V2 = svg(f'''<rect width="1200" height="330" fill="#070b18"/>
<g filter="url(#blur)"><circle cx="200" cy="80" r="150" fill="#8fbf6a" opacity=".55"><animate attributeName="cx" values="150;420;150" dur="12s" repeatCount="indefinite"/></circle>
<circle cx="500" cy="300" r="140" fill="#2f4a2a" opacity=".35"><animate attributeName="cy" values="300;160;300" dur="11s" repeatCount="indefinite"/></circle></g>
<rect x="40" y="40" width="740" height="250" rx="24" {GLASS}/>
<text x="80" y="96" fill="#8b949e" font-size="15" font-weight="700" letter-spacing="6" {F}>I'M</text>
<text x="76" y="160" fill="#fff" font-size="64" font-weight="800" {F}>Asaid Faryad</text>
{underline(80, 176)}
{typing(80, 216, 21, "#e6edf3")}
{chips(80, 240)}
<clipPath id="cut"><path d="M840 0H1200V330H760Z"/></clipPath>
<image href="{PHOTO}" x="755" y="-80" width="490" height="490" clip-path="url(#cut)"/>
{edge_glow("M840 0L760 330")}''', BLUR + UL)

# V3: one big glass card; inside it, a tall rounded photo panel + editorial type
V3 = svg(f'''<rect width="1200" height="330" fill="#070b18"/>{blobs()}
<rect x="30" y="24" width="1140" height="282" rx="26" {GLASS}/>
<clipPath id="tall"><rect x="56" y="46" width="250" height="238" rx="18"/></clipPath>
<image href="{PHOTO}" x="40" y="40" width="285" height="285" clip-path="url(#tall)"/>
<rect x="56" y="46" width="250" height="238" rx="18" fill="none" stroke="url(#ul)" stroke-width="3.5" stroke-linecap="round" pathLength="100" stroke-dasharray="22 28">
 <animate attributeName="stroke-dashoffset" values="0;-100" dur="6s" repeatCount="indefinite"/></rect>
<rect x="56" y="46" width="250" height="238" rx="18" fill="none" stroke="#e6edf3" stroke-opacity=".3" stroke-width="10" stroke-linecap="round" pathLength="100" stroke-dasharray="22 28" filter="url(#soft)">
 <animate attributeName="stroke-dashoffset" values="0;-100" dur="6s" repeatCount="indefinite"/></rect>

<rect x="56" y="46" width="250" height="3" fill="#e6edf3" opacity=".6" clip-path="url(#tall)"><animate attributeName="y" values="46;282;46" dur="5s" repeatCount="indefinite"/></rect>
<text x="350" y="96" fill="#8b949e" font-size="15" font-weight="700" letter-spacing="6" {F}>I'M</text>
<text x="346" y="162" fill="#fff" font-size="68" font-weight="800" {F}>Asaid Faryad</text>
{underline(350, 178)}
{typing(350, 218, 21, "#e6edf3")}
<line x1="350" y1="238" x2="1130" y2="238" stroke="#ffffff" stroke-opacity=".12"/>
{info(350, 260, 210)}''', BLUR + UL + '<filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="4"/></filter>')

# V4: full-height diagonal photo + frosted glass strip across the diagonal, chips + info
V4 = svg(f'''<rect width="1200" height="330" fill="#070b18"/>{blobs("#8fbf6a", "#e6edf3", "#2f4a2a")}
<clipPath id="cut"><path d="M0 0H520L420 330H0Z"/></clipPath>
<image href="{PHOTO}" x="-10" y="-90" width="510" height="510" clip-path="url(#cut)"/>
<path d="M520 0L420 330H1200V0Z" fill="#070b18" fill-opacity=".35"/>
{edge_glow("M520 0L420 330")}
<g opacity=".06" stroke="#fff">{''.join(f'<line x1="{560+i*40}" y1="0" x2="{560+i*40}" y2="330"/>' for i in range(16))}</g>
<text x="520" y="80" fill="#8b949e" font-size="15" font-weight="700" letter-spacing="6" {F}>I'M</text>
<text x="516" y="148" fill="#fff" font-size="70" font-weight="800" {F}>Asaid Faryad</text>
{underline(520, 164)}
{typing(520, 204, 21, "#e6edf3")}
<rect x="500" y="226" width="660" height="78" rx="18" {GLASS}/>
{info(530, 256, 210)}''', BLUR + UL)

import xml.dom.minidom as m
for i, v in enumerate([V1, V2, V3, V4], 1):
    open(f'designs-preview/mix-{i}.svg', 'w', encoding='utf-8').write(v); m.parse(f'designs-preview/mix-{i}.svg')
open('assets/banner.svg','w',encoding='utf-8').write(V3)
print('ok')
