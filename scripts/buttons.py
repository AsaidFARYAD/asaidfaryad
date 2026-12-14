# Generates the neon pill buttons in assets/. Run: python scripts/buttons.py
def btn(label, sub, icon, c1, c2, w=270):
    """Pill button in the banner's style: dark base, frosted glass, thin light edge.
    c1/c2 only colour the small icon circle (brand colour)."""
    h = 64; r = (h - 4) // 2
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<defs><linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>
<linearGradient id="rn" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8fbf6a"/><stop offset="1" stop-color="#e6edf3"/></linearGradient>
<clipPath id="c"><rect x="2" y="2" width="{w-4}" height="{h-4}" rx="{r}"/></clipPath></defs>
<rect x="2" y="2" width="{w-4}" height="{h-4}" rx="{r}" fill="#070b18"/>
<rect x="2" y="2" width="{w-4}" height="{h-4}" rx="{r}" fill="#ffffff" fill-opacity=".06" stroke="#ffffff" stroke-opacity=".18"/>
<g clip-path="url(#c)"><rect x="-80" y="0" width="50" height="{h}" fill="#ffffff" opacity=".07" transform="skewX(-20)"><animate attributeName="x" values="-80;{w+80}" dur="4s" repeatCount="indefinite"/></rect></g>
<rect x="2" y="2" width="{w-4}" height="{h-4}" rx="{r}" fill="none" stroke="url(#rn)" stroke-width="1.6" stroke-linecap="round" pathLength="100" stroke-dasharray="12 88"><animate attributeName="stroke-dashoffset" values="0;-100" dur="5s" repeatCount="indefinite"/></rect>
<circle cx="34" cy="32" r="20" fill="url(#b)"/>
{icon}
<g font-family="'Segoe UI',Helvetica,Arial,sans-serif">
<text x="66" y="28" fill="#ffffff" font-size="16" font-weight="700">{label}</text>
<text x="66" y="46" fill="#8b949e" font-size="12.5">{sub}</text>
</g>
<text x="{w-26}" y="38" fill="#e6edf3" font-family="'Segoe UI',Arial" font-size="18" font-weight="700" text-anchor="middle">→<animate attributeName="x" values="{w-28};{w-23};{w-28}" dur="1.8s" repeatCount="indefinite"/></text>
</svg>'''

ICONS = {
    "in": '<text x="34" y="40" fill="#fff" font-family="Arial Black,Arial,sans-serif" font-size="20" font-weight="900" text-anchor="middle">in</text>',
    "taf": '<text x="34" y="38.5" fill="#fff" font-family="Segoe UI,Arial,sans-serif" font-size="15" font-weight="900" text-anchor="middle" letter-spacing="1">TAF</text>',
    "gh": '<path transform="translate(22 20)" fill="#fff" d="M12 .5A12 12 0 0 0 8.2 23.9c.6.1.8-.3.8-.6v-2c-3.3.7-4-1.6-4-1.6-.6-1.4-1.4-1.8-1.4-1.8-1.1-.7.1-.7.1-.7 1.2.1 1.8 1.2 1.8 1.2 1.1 1.8 2.8 1.3 3.5 1 .1-.8.4-1.3.8-1.6-2.7-.3-5.5-1.3-5.5-5.9 0-1.3.5-2.4 1.2-3.2-.1-.3-.5-1.5.1-3.2 0 0 1-.3 3.3 1.2a11.5 11.5 0 0 1 6 0C17.3 4.7 18.3 5 18.3 5c.7 1.7.3 2.9.1 3.2.8.8 1.2 1.9 1.2 3.2 0 4.6-2.8 5.6-5.5 5.9.4.4.8 1.1.8 2.2v3.3c0 .3.2.7.8.6A12 12 0 0 0 12 .5Z"/>',
    "mail": '<g fill="none" stroke="#fff" stroke-width="2.2" stroke-linejoin="round"><rect x="23" y="24" width="22" height="16" rx="3"/><path d="M24 26l10 7 10-7"/></g>',
    "web": '<g fill="none" stroke="#fff" stroke-width="2"><circle cx="34" cy="32" r="10"/><path d="M24 32h20M34 22c3.5 3 3.5 17 0 20M34 22c-3.5 3-3.5 17 0 20"/></g>',
}
BUTTONS = {
    "btn-linkedin": ("LinkedIn", "Connect with me", "in", "#0A66C2", "#3b82f6"),
    "btn-taf-site": ("TAF Website", "Startup", "web", "#f0f3f6", "#c9d1d9"),
    "btn-taf": ("TAF Live Demos", "See client projects", "taf", "#8fbf6a", "#e6edf3"),
    "btn-email": ("Email me", "asadfaryad6@gmail.com", "mail", "#ea4335", "#fbbc05"),
    "btn-github": ("Follow on GitHub", "@AsaidFARYAD", "gh", "#f0f3f6", "#c9d1d9"),
}
if __name__ == "__main__":
    import xml.dom.minidom as m
    for name, (label, sub, ic, c1, c2) in BUTTONS.items():
        icon = ICONS[ic]
        if name in ("btn-github", "btn-taf-site"):   # white circle, dark logo (GitHub's own style)
            icon = icon.replace('fill="#fff"', 'fill="#0d1117"').replace('stroke="#fff"', 'stroke="#0d1117"')
        open(f"assets/{name}.svg", "w", encoding="utf-8").write(btn(label, sub, icon, c1, c2))
        m.parse(f"assets/{name}.svg")
    print("buttons ok")
