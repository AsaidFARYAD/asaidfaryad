import re
b = open('assets/banner.svg', encoding='utf-8').read()
PHOTO = re.search(r'data:image/jpeg;base64,[A-Za-z0-9+/=]+', b).group(0)
F = "font-family=\"'Segoe UI',Helvetica,Arial,sans-serif\""
M = "font-family=\"Consolas,'Courier New',monospace\""
ROLES = ["Full Stack Developer", "Founder of TAF", "MERN · React · Node.js", "AI &amp; Flutter Apps"]

def typing(x, y, size, color, mono=True, cw=None):
    """4 roles typed and deleted on a 16s loop, using clip widths."""
    cw = cw or size*0.6
    out = []
    for i, r in enumerate(ROLES):
        n = len(r.replace('&amp;', '&')); w = n*cw + 4
        out.append(f'''<clipPath id="tc{i}"><rect x="{x}" y="{y-size}" height="{size*1.4}" width="0">
<animate attributeName="width" values="0;0;{w};{w};0;0" keyTimes="0;{i*.25:.3f};{i*.25+.08:.3f};{i*.25+.2:.3f};{i*.25+.24:.3f};1" dur="16s" repeatCount="indefinite"/></rect></clipPath>
<text x="{x}" y="{y}" fill="{color}" font-size="{size}" {M if mono else F} clip-path="url(#tc{i})">{r}</text>''')
    return '\n'.join(out)

def photo_circle(cx, cy, r, ring1, ring2):
    return f'''<g transform="translate({cx} {cy})">
<circle r="{r+14}" fill="none" stroke="{ring1}" stroke-width="3" stroke-dasharray="{r*1.2} {r*0.5}"><animateTransform attributeName="transform" type="rotate" values="0;360" dur="10s" repeatCount="indefinite"/></circle>
<circle r="{r+6}" fill="none" stroke="{ring2}" stroke-opacity=".5"/>
<clipPath id="pc{cx}"><circle r="{r}"/></clipPath>
<image href="{PHOTO}" x="-{r}" y="-{r}" width="{r*2}" height="{r*2}" clip-path="url(#pc{cx})"/></g>'''

def svg(body, defs=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="330" viewBox="0 0 1200 330"><defs>{defs}<clipPath id="frame"><rect width="1200" height="330" rx="18"/></clipPath></defs><g clip-path="url(#frame)">{body}</g></svg>'

# A — Glass card: blurred colour blobs behind a frosted card, centred layout
A = svg(f'''
<rect width="1200" height="330" fill="#070b18"/>
<g filter="url(#blur)">
 <circle cx="250" cy="90" r="140" fill="#8fbf6a" opacity=".55"><animate attributeName="cx" values="250;420;250" dur="12s" repeatCount="indefinite"/></circle>
 <circle cx="950" cy="250" r="160" fill="#e9dcb5" opacity=".35"><animate attributeName="cy" values="250;110;250" dur="14s" repeatCount="indefinite"/></circle>
 <circle cx="640" cy="320" r="120" fill="#2f4a2a" opacity=".35"><animate attributeName="cx" values="640;520;640" dur="10s" repeatCount="indefinite"/></circle>
</g>
<rect x="60" y="34" width="1080" height="262" rx="26" fill="#ffffff" fill-opacity=".06" stroke="#ffffff" stroke-opacity=".18"/>
{photo_circle(230, 165, 92, "#8fbf6a", "#ffffff")}
<text x="380" y="118" fill="#c2dfbc" font-size="17" font-weight="600" letter-spacing="4" {F}>I'M</text>
<text x="376" y="178" fill="#ffffff" font-size="62" font-weight="800" {F}>Asaid Faryad</text>
{typing(380, 222, 22, "#e9dcb5")}
<g {F} font-size="14" font-weight="600">
 <rect x="380" y="246" width="128" height="30" rx="15" fill="#ffffff" fill-opacity=".08" stroke="#ffffff" stroke-opacity=".2"/><text x="444" y="266" fill="#fff" text-anchor="middle">Founder · TAF</text>
 <rect x="518" y="246" width="128" height="30" rx="15" fill="#ffffff" fill-opacity=".08" stroke="#ffffff" stroke-opacity=".2"/><text x="582" y="266" fill="#fff" text-anchor="middle">BSCS · COMSATS</text>
 <rect x="656" y="246" width="110" height="30" rx="15" fill="#ffffff" fill-opacity=".08" stroke="#ffffff" stroke-opacity=".2"/><text x="711" y="266" fill="#fff" text-anchor="middle">Pakistan</text>
</g>''', '<filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="60"/></filter>')

# B — Terminal: the whole header is a terminal window that types commands
B = svg(f'''
<rect width="1200" height="330" fill="#05080d"/>
<rect x="30" y="24" width="1140" height="282" rx="12" fill="#0b1018" stroke="#1f2a3a"/>
<rect x="30" y="24" width="1140" height="36" rx="12" fill="#121a26"/><rect x="30" y="48" width="1140" height="12" fill="#121a26"/>
<circle cx="56" cy="42" r="6" fill="#ff5f57"/><circle cx="76" cy="42" r="6" fill="#febc2e"/><circle cx="96" cy="42" r="6" fill="#28c840"/>
<text x="600" y="47" fill="#798477" font-size="13" text-anchor="middle" {M}>asaid@taf: ~</text>
<g {M} font-size="21">
 <text x="60" y="102" fill="#e9dcb5">$ <tspan fill="#edf1ec">whoami</tspan></text>
 <text x="60" y="152" fill="#ffffff" font-size="50" font-weight="700" {F}>Asaid Faryad</text>
 <text x="60" y="198" fill="#e9dcb5">$ <tspan fill="#edf1ec">cat role.txt</tspan></text>
 <text x="60" y="236" fill="#8fbf6a">→</text>
 {typing(88, 236, 21, "#a5e3a1")}
 <text x="60" y="280" fill="#e9dcb5">$ <tspan fill="#798477">ls projects/ </tspan><tspan fill="#ffb86c">IMGC  CUP2EAT  FYP</tspan></text>
 <rect x="490" y="264" width="12" height="22" fill="#edf1ec"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>
</g>
<rect x="890" y="80" width="230" height="200" rx="10" fill="#0b1018" stroke="#e9dcb5" stroke-opacity=".5"/>
<clipPath id="sq"><rect x="900" y="90" width="210" height="180" rx="6"/></clipPath>
<image href="{PHOTO}" x="900" y="75" width="210" height="210" clip-path="url(#sq)" preserveAspectRatio="xMidYMid slice"/>
<g clip-path="url(#sq)" opacity=".18">{''.join(f'<rect x="900" y="{90+i*4}" width="210" height="1.5" fill="#000"/>' for i in range(45))}</g>
<rect x="900" y="90" width="210" height="3" fill="#e9dcb5" opacity=".5"><animate attributeName="y" values="90;268;90" dur="4s" repeatCount="indefinite"/></rect>
<text x="1005" y="298" fill="#798477" font-size="12" text-anchor="middle" {M}>profile.jpg</text>''')

# C — Synthwave 3D grid: moving perspective floor, horizon sun, chrome name
grid = ''.join(f'<line x1="600" y1="200" x2="{600+(i-12)*120}" y2="330" stroke="#8fbf6a" stroke-opacity=".55"/>' for i in range(25))
rows = ''.join(f'<line x1="0" x2="1200" y1="0" y2="0" stroke="#8fbf6a" stroke-opacity=".6"><animate attributeName="y1" values="{200};{330}" keyTimes="0;1" keySplines=".6 0 1 1" calcMode="spline" dur="3s" begin="-{i*0.6}s" repeatCount="indefinite"/><animate attributeName="y2" values="{200};{330}" keySplines=".6 0 1 1" calcMode="spline" keyTimes="0;1" dur="3s" begin="-{i*0.6}s" repeatCount="indefinite"/></line>' for i in range(5))
C = svg(f'''
<rect width="1200" height="330" fill="url(#sky)"/>
{''.join(f'<circle cx="{(i*137)%1200}" cy="{(i*53)%180}" r="{1+(i%3)*0.5}" fill="#fff" opacity=".6"><animate attributeName="opacity" values=".2;.9;.2" dur="{2+i%4}s" repeatCount="indefinite"/></circle>' for i in range(40))}
<circle cx="600" cy="200" r="120" fill="url(#sun)" opacity=".4" clip-path="url(#sunclip)"/>
<rect y="200" width="1200" height="130" fill="#050314"/>
{grid}{rows}
<rect y="198" width="1200" height="3" fill="#e9dcb5"/>
<text x="600" y="120" fill="url(#chrome)" font-size="72" font-weight="900" text-anchor="middle" font-style="italic" {F} stroke="#ffffff" stroke-opacity=".3">ASAID FARYAD</text>
<text x="600" y="62" fill="#e9dcb5" font-size="16" letter-spacing="8" text-anchor="middle" font-weight="700" {F}>I'M</text>
<rect x="420" y="140" width="360" height="40" rx="20" fill="#050314" fill-opacity=".7"/>
{typing(442, 168, 22, "#ffffff")}
{photo_circle(1070, 110, 62, "#e9dcb5", "#ec4899")}
<text x="130" y="110" fill="#ec4899" font-size="15" font-weight="700" letter-spacing="3" text-anchor="middle" {F}>FOUNDER</text>
<text x="130" y="140" fill="#fff" font-size="34" font-weight="900" text-anchor="middle" {F}>TAF</text>''',
'''<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05030f"/><stop offset=".6" stop-color="#1b0b3a"/><stop offset="1" stop-color="#3b0d4f"/></linearGradient>
<linearGradient id="sun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9dcb5"/><stop offset="1" stop-color="#8fbf6a" stop-opacity=".2"/></linearGradient>
<clipPath id="sunclip"><rect x="480" y="80" width="240" height="120"/></clipPath>
<linearGradient id="chrome" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".5" stop-color="#c2dfbc"/><stop offset=".52" stop-color="#8fbf6a"/><stop offset="1" stop-color="#e9dcb5"/></linearGradient>''')

# D — Editorial split: big photo panel on the left with a diagonal cut, clean type on the right
D = svg(f'''
<rect width="1200" height="330" fill="#0a0e17"/>
<clipPath id="cut"><path d="M0 0H470L380 330H0Z"/></clipPath>
<image href="{PHOTO}" x="-20" y="-80" width="490" height="490" clip-path="url(#cut)" preserveAspectRatio="xMidYMid slice"/>
<path d="M470 0L380 330" stroke="#8fbf6a" stroke-width="4"/>
<path d="M500 0L410 330" stroke="#e9dcb5" stroke-width="1.5" stroke-opacity=".6"/>
<g opacity=".08" stroke="#ffffff">{''.join(f'<line x1="{560+i*40}" y1="0" x2="{560+i*40}" y2="330"/>' for i in range(16))}</g>
<text x="540" y="96" fill="#8fbf6a" font-size="15" font-weight="700" letter-spacing="6" {F}>I'M</text>
<text x="536" y="168" fill="#ffffff" font-size="74" font-weight="800" letter-spacing="-1" {F}>Asaid Faryad</text>
<rect x="540" y="186" width="0" height="4" fill="#8fbf6a"><animate attributeName="width" values="0;120" dur="1.2s" fill="freeze"/></rect>
{typing(540, 232, 22, "#e1efdf")}
<g {F}>
 <text x="540" y="290" fill="#798477" font-size="13" letter-spacing="2">FOUNDER</text><text x="540" y="310" fill="#fff" font-size="16" font-weight="700">TAF Startup</text>
 <text x="720" y="290" fill="#798477" font-size="13" letter-spacing="2">STUDY</text><text x="720" y="310" fill="#fff" font-size="16" font-weight="700">BSCS · COMSATS</text>
 <text x="920" y="290" fill="#798477" font-size="13" letter-spacing="2">FOCUS</text><text x="920" y="310" fill="#fff" font-size="16" font-weight="700">Web · AI · Mobile</text>
</g>''')

import xml.dom.minidom as m
for k, v in dict(glass=A, terminal=B, synthwave=C, split=D).items():
    open(f'designs-preview/header-{k}.svg', 'w', encoding='utf-8').write(v); m.parse(f'designs-preview/header-{k}.svg')
print('ok')
