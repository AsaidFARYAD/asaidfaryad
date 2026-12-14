# Static parts of the profile in the banner's style: dark base, frosted glass, fine lines.
# Run: python scripts/ui.py   (section titles, footer, code-window frame)
import re
BASE, SAGE, CREAM, LABEL, SOFT = "#070b18", "#8fbf6a", "#e6edf3", "#8b949e", "#8b949e"
F = "font-family=\"'Segoe UI',Helvetica,Arial,sans-serif\""
UL = f'<linearGradient id="ul"><stop offset="0" stop-color="{SAGE}"/><stop offset="1" stop-color="{CREAM}"/></linearGradient>'

def title(num, text, kicker):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="78" viewBox="0 0 900 78"><defs>{UL}</defs>
<text x="2" y="22" fill="{SOFT}" font-size="12.5" font-weight="700" letter-spacing="5" {F}>{num} — {kicker}</text>
<text x="0" y="56" fill="#ffffff" font-size="30" font-weight="800" {F}>{text}</text>
<rect x="2" y="68" width="0" height="3.5" rx="2" fill="url(#ul)"><animate attributeName="width" values="0;70" dur="1s" fill="freeze"/></rect>
<line x1="90" y1="70" x2="900" y2="70" stroke="#ffffff" stroke-opacity=".10"/>
</svg>'''

TITLES = {
    "about": ("01", "About me", "ABOUT"),
    "stack": ("02", "Tech stack", "SKILLS"),
    "projects": ("03", "Featured projects", "WORK"),
    "stats": ("04", "GitHub at a glance", "ACTIVITY"),
    "contact": ("05", "Contact", "CONTACT"),
}

FOOTER = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="110" viewBox="0 0 1200 110"><defs>{UL}<linearGradient id="rn" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8fbf6a"/><stop offset="1" stop-color="#e6edf3"/></linearGradient>
<clipPath id="fr"><rect width="1200" height="110" rx="18"/></clipPath></defs>
<g clip-path="url(#fr)"><rect width="1200" height="110" fill="{BASE}"/>
<rect x="30" y="18" width="1140" height="74" rx="22" fill="#ffffff" fill-opacity=".06" stroke="#ffffff" stroke-opacity=".18"/>
<rect x="30" y="18" width="1140" height="74" rx="22" fill="none" stroke="url(#rn)" stroke-width="2" stroke-linecap="round" pathLength="100" stroke-dasharray="10 90"><animate attributeName="stroke-dashoffset" values="0;-100" dur="14s" repeatCount="indefinite"/></rect>
<rect x="-200" y="18" width="120" height="74" fill="#ffffff" opacity=".04" transform="skewX(-20)"><animate attributeName="x" values="-200;1400" dur="8s" repeatCount="indefinite"/></rect>
<text x="600" y="62" fill="{CREAM}" font-size="17" font-weight="700" letter-spacing="6" text-anchor="middle" {F}>IT'S A JOKE UNTIL IT WORKS</text>
<rect x="540" y="76" width="0" height="3" rx="1.5" fill="url(#ul)"><animate attributeName="width" values="0;120" dur="1.2s" fill="freeze"/></rect>
<text x="1140" y="62" fill="{LABEL}" font-size="12" letter-spacing="3" text-anchor="end" {F}>— ASAID</text>
</g></svg>'''

def restyle_code_window():
    p = "assets/code-window.svg"; s = open(p, encoding="utf-8").read()
    # frame: dark base + glass, no moving border
    s = re.sub(r'<rect x="1" y="1" width="478" height="344" rx="16"[^>]*/>\s*<rect x="1" y="1" width="478" height="344" rx="16" fill="none"[^>]*>\s*<animate[^>]*/></rect>',
               f'<rect x="1" y="1" width="478" height="344" rx="20" fill="{BASE}"/><rect x="1" y="1" width="478" height="344" rx="20" fill="#ffffff" fill-opacity=".06" stroke="#ffffff" stroke-opacity=".18"/>', s)
    s = s.replace('<path d="M1 46 H479" stroke="#2d3a2b"/>', '<path d="M1 46 H479" stroke="#ffffff" stroke-opacity=".10"/>')
    # quiet window dots and theme syntax colours
    s = s.replace('fill="#ff5f57"', f'fill="{LABEL}" fill-opacity=".5"').replace('fill="#febc2e"', f'fill="{LABEL}" fill-opacity=".35"').replace('fill="#28c840"', f'fill="{SAGE}"')
    s = s.replace('#ff7ab6', SAGE).replace('#ffb86c', CREAM).replace('#a5e3a1', "#c9d1d9").replace('#aed3a6', SOFT)
    open(p, "w", encoding="utf-8").write(s)

if __name__ == "__main__":
    import os; os.makedirs("assets", exist_ok=True)
    for k, v in TITLES.items(): open(f"assets/title-{k}.svg", "w", encoding="utf-8").write(title(*v))
    open("assets/footer.svg", "w", encoding="utf-8").write(FOOTER)
    import xml.dom.minidom as m
    for f in os.listdir("assets"):
        if f.endswith(".svg"): m.parse("assets/" + f)
    print("ui ok")
