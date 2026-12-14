// Builds the dynamic parts of the profile README:
//   generated/stats.svg            live GitHub numbers + top languages
//   generated/project-<id>.svg     one animated card per featured project
//   README.md                      the PROJECTS block between the markers
// Run by .github/workflows/update-profile.yml (daily + on demand). Node 20+, no dependencies.
import { readFileSync, writeFileSync, mkdirSync, existsSync, readdirSync, unlinkSync } from "node:fs";

const cfg = JSON.parse(readFileSync("profile.config.json", "utf8"));
const TOKEN = process.env.GITHUB_TOKEN || process.env.GH_TOKEN || "";
const H = { "User-Agent": "profile-builder", Accept: "application/vnd.github+json", ...(TOKEN ? { Authorization: `Bearer ${TOKEN}` } : {}) };
const gh = async (path) => { const r = await fetch(`https://api.github.com${path}`, { headers: H }); if (!r.ok) throw new Error(`${path} → ${r.status}`); return r.json(); };
const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const FONT = "'Segoe UI',Helvetica,Arial,sans-serif";
// Same look as the banner: dark base, frosted glass, fine lines, sage + cream.
const T = { base: "#070b18", sage: "#8fbf6a", cream: "#e6edf3", soft: "#8b949e", label: "#8b949e", body: "#aab3bc" };
const GLASS = `fill="#ffffff" fill-opacity=".06" stroke="#ffffff" stroke-opacity=".18"`;
// Effects: one light that travels along the panel edge (like the photo border) and a soft shine sweep.
const RUN_GRAD = `<linearGradient id="rn" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8fbf6a"/><stop offset="1" stop-color="#e6edf3"/></linearGradient>`;
const runner = (W, H, rx = 20, dur = 8, delay = 0) => `<rect x="1" y="1" width="${W - 2}" height="${H - 2}" rx="${rx}" fill="none" stroke="url(#rn)" stroke-width="2" stroke-linecap="round" pathLength="100" stroke-dasharray="14 86"><animate attributeName="stroke-dashoffset" values="0;-100" dur="${dur}s" begin="${delay}s" repeatCount="indefinite"/></rect>`;
const shine = (W, H, rx = 20, dur = 6, delay = 0) => `<clipPath id="sh"><rect x="1" y="1" width="${W - 2}" height="${H - 2}" rx="${rx}"/></clipPath><g clip-path="url(#sh)"><rect x="-160" y="0" width="90" height="${H}" fill="#ffffff" opacity=".05" transform="skewX(-20)"><animate attributeName="x" values="-160;${W + 160}" dur="${dur}s" begin="${delay}s" repeatCount="indefinite"/></rect></g>`;
const frame = (W, H, rx = 20) => `<rect x="1" y="1" width="${W - 2}" height="${H - 2}" rx="${rx}" fill="${T.base}"/><rect x="1" y="1" width="${W - 2}" height="${H - 2}" rx="${rx}" ${GLASS}/>`;

/* ---------------- projects ---------------- */
async function loadDemos() {
  const { repo, branch, file, liveBase } = cfg.demos;
  let data;
  if (process.env.LOCAL_DEMOS && existsSync(process.env.LOCAL_DEMOS)) data = JSON.parse(readFileSync(process.env.LOCAL_DEMOS, "utf8"));
  else {
    const r = await fetch(`https://raw.githubusercontent.com/${repo}/${branch}/${file}?t=${Date.now()}`);
    if (!r.ok) { console.warn("demos list not found:", r.status); return []; }
    data = await r.json();
  }
  return (data.projects || []).filter((p) => p.showOnProfile).map((p) => ({ ...p, url: liveBase + (p.path || ""), button: "Live demo", group: "TAF demo" }));
}

function wrap(text, max) {
  const out = [], words = String(text).split(/\s+/); let line = "";
  for (const w of words) { if ((line + " " + w).trim().length > max) { out.push(line.trim()); line = w; } else line += " " + w; }
  if (line.trim()) out.push(line.trim());
  if (out.length > 2) { out.length = 2; out[1] = out[1].replace(/\s*\S*$/, "") + "…"; }
  return out;
}

function projectCard(p, i) {
  const W = 440, Hh = 230, d = (i % 4) * 0.2, dot = p.color || T.sage;
  const lines = wrap(p.tagline || "", 52);
  let cx = 24;
  const chips = (p.tech || []).slice(0, 4).map((t, k) => {
    const w = Math.round(t.length * 7.2 + 22), x = cx; cx += w + 8;
    return `<g opacity="0"><animate attributeName="opacity" values="0;1" dur=".5s" begin="${(d + 0.5 + k * 0.12).toFixed(2)}s" fill="freeze"/><rect x="${x}" y="146" width="${w}" height="26" rx="13" ${GLASS}/><text x="${x + w / 2}" y="163.5" fill="#e8ebe6" font-size="12" text-anchor="middle">${esc(t)}</text></g>`;
  }).join("");
  const num = String(i + 1).padStart(2, "0");
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${Hh}" viewBox="0 0 ${W} ${Hh}">
<defs><linearGradient id="ul"><stop offset="0" stop-color="${T.sage}"/><stop offset="1" stop-color="${T.cream}"/></linearGradient>${RUN_GRAD}</defs>
${frame(W, Hh)}
${shine(W, Hh, 20, 6, d + 1)}
${runner(W, Hh, 20, 7, d)}
<g font-family="${FONT}">
<text x="${W - 24}" y="58" fill="none" stroke="#ffffff" stroke-opacity=".22" font-size="46" font-weight="800" text-anchor="end">${num}</text>
<circle cx="28" cy="34" r="4" fill="${dot}"/>
<text x="40" y="38.5" fill="${T.soft}" font-size="11.5" font-weight="700" letter-spacing="3">${esc((p.type || p.group || "PROJECT").toUpperCase())}</text>
<text x="24" y="70" fill="#ffffff" font-size="22" font-weight="800">${esc(p.title)}</text>
<rect x="24" y="80" width="0" height="3" rx="1.5" fill="url(#ul)"><animate attributeName="width" values="0;56" dur="1s" begin="${d}s" fill="freeze"/></rect>
${lines.map((l, k) => `<text x="24" y="${110 + k * 20}" fill="${T.body}" font-size="13.5">${esc(l)}</text>`).join("")}
${chips}
<line x1="24" y1="188" x2="${W - 24}" y2="188" stroke="#ffffff" stroke-opacity=".10"/>
<text x="24" y="213" fill="${T.cream}" font-size="13.5" font-weight="700">${esc(p.button || "Open")}  →<animate attributeName="opacity" values="1;.6;1" dur="2.4s" repeatCount="indefinite"/></text>
<text x="${W - 24}" y="213" fill="${T.label}" font-size="11" letter-spacing="2" text-anchor="end">${esc((p.group || "Project").toUpperCase())}</text>
</g>
</svg>`;
}

/* ---------------- stats ---------------- */
async function loadStats() {
  const user = await gh(`/users/${cfg.user}`);
  let repos = [], page = 1;
  while (true) { const b = await gh(`/users/${cfg.user}/repos?per_page=100&page=${page}&type=owner`); repos = repos.concat(b); if (b.length < 100) break; page++; }
  repos = repos.filter((r) => !r.fork && !(cfg.statsExcludeRepos || []).includes(r.name));
  const langs = {};
  for (const r of repos) { try { const l = await gh(`/repos/${r.full_name}/languages`); for (const [k, v] of Object.entries(l)) langs[k] = (langs[k] || 0) + v; } catch {} }
  let contrib = null;
  if (TOKEN) {
    try {
      const q = { query: `query($l:String!){user(login:$l){contributionsCollection{totalCommitContributions restrictedContributionsCount contributionCalendar{totalContributions}}}}`, variables: { l: cfg.user } };
      const r = await fetch("https://api.github.com/graphql", { method: "POST", headers: { ...H, "Content-Type": "application/json" }, body: JSON.stringify(q) });
      const j = await r.json(); contrib = j.data?.user?.contributionsCollection || null;
    } catch {}
  }
  return {
    repos: user.public_repos, followers: user.followers,
    stars: repos.reduce((t, r) => t + r.stargazers_count, 0),
    contributions: contrib ? contrib.contributionCalendar.totalContributions : null,
    since: new Date(user.created_at).getFullYear(),
    langs: Object.entries(langs).sort((a, b) => b[1] - a[1]),
  };
}

// Languages drawn in the theme's own tones instead of GitHub's rainbow colours.
const LANG_TONES = ["#8fbf6a", "#e6edf3", "#5f8a4a", "#8b949e", "#8b949e", "#c9d1d9"];

function statsCard(s) {
  const W = 900, Hh = 250;
  const tiles = [["Contributions · 1y", s.contributions ?? "—"], ["Public repos", s.repos], s.stars >= 10 ? ["Stars earned", s.stars] : ["Projects built", s.projects], ["Coding since", s.since]];
  const total = s.langs.reduce((t, [, v]) => t + v, 0) || 1;
  const top = s.langs.slice(0, 6);
  let x = 40;
  const bar = top.map(([n, v], i) => {
    const w = Math.max(4, Math.round((v / total) * 820)), bx = x; x += w;
    return `<rect x="${bx}" y="182" width="0" height="8" fill="${LANG_TONES[i]}"><animate attributeName="width" values="0;${w}" dur=".9s" begin="${(0.3 + i * 0.15).toFixed(2)}s" fill="freeze"/></rect>`;
  }).join("");
  let lx = 40;
  const legend = top.map(([n, v], i) => { const label = `${n} ${((v / total) * 100).toFixed(1)}%`, gx = lx; lx += label.length * 7.4 + 34;
    return `<rect x="${gx}" y="211" width="10" height="10" rx="2" fill="${LANG_TONES[i]}"/><text x="${gx + 16}" y="220" fill="${T.body}" font-size="13">${esc(label)}</text>`; }).join("");
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${Hh}" viewBox="0 0 ${W} ${Hh}">
<defs>${RUN_GRAD}<clipPath id="barclip"><rect x="40" y="182" width="820" height="8" rx="4"/></clipPath></defs>
${frame(W, Hh)}
${runner(W, Hh, 20, 12)}
<g font-family="${FONT}">
${tiles.map(([label, val], i) => { const tx = 40 + i * 212; return `<g opacity="0"><animate attributeName="opacity" values="0;1" dur=".6s" begin="${(i * 0.15).toFixed(2)}s" fill="freeze"/>
<rect x="${tx}" y="30" width="196" height="104" rx="16" fill="#ffffff" fill-opacity=".04" stroke="#ffffff" stroke-opacity=".12"/>
<text x="${tx + 20}" y="56" fill="${T.label}" font-size="11" letter-spacing="2">${esc(label.toUpperCase())}</text>
<text x="${tx + 20}" y="106" fill="#ffffff" font-size="38" font-weight="800">${esc(val)}</text>
<rect x="${tx + 20}" y="116" width="28" height="3" rx="1.5" fill="${i % 2 ? T.cream : T.sage}"/></g>`; }).join("")}
<text x="40" y="168" fill="${T.soft}" font-size="11.5" font-weight="700" letter-spacing="3">MOST USED LANGUAGES</text>
<text x="860" y="168" fill="${T.label}" font-size="11" text-anchor="end">updated ${new Date().toISOString().slice(0, 10)}</text>
<rect x="40" y="182" width="820" height="8" rx="4" fill="#ffffff" fill-opacity=".08"/>
<g clip-path="url(#barclip)">${bar}</g>
${legend}
</g></svg>`;
}


/* ---------------- skills (animated icon strip) ---------------- */
// Logo style for the tech stack: "color" (brand colours), "mono" (white/grey) or "sage" (one theme colour).
const ICON_FILTERS = {
  mono: `<filter id="ic"><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncR type="gamma" exponent=".8"/><feFuncG type="gamma" exponent=".8"/><feFuncB type="gamma" exponent=".8"/></feComponentTransfer></filter>`,
  sage: `<filter id="ic"><feColorMatrix type="saturate" values="0"/><feColorMatrix type="matrix" values=".62 0 0 0 0  0 .80 0 0 0  0 0 .50 0 0  0 0 0 1 0"/></filter>`,
  outline: `<filter id="ic"><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncR type="linear" slope="1.25"/><feFuncG type="linear" slope="1.25"/><feFuncB type="linear" slope="1.25"/></feComponentTransfer></filter>`,
};
async function skillsCard() {
  const style = process.env.ICON_STYLE || cfg.iconStyle || "color";
  const rows = cfg.skills || [];
  const W = 900, top = 24, rowH = 74, S = 48, gap = 14, labelW = 170;
  let n = 0, body = "";
  for (const [ri, [label, icons]] of rows.entries()) {
    const y = top + ri * rowH;
    body += `<text x="32" y="${y + 31}" fill="${T.soft}" font-size="12" font-weight="700" letter-spacing="3" font-family="${FONT}" opacity="0"><animate attributeName="opacity" values="0;1" dur=".5s" begin="${(ri * 0.25).toFixed(2)}s" fill="freeze"/>${esc(label.toUpperCase())}</text>`;
    for (const [ii, id] of icons.entries()) {
      const r = await fetch(`https://skillicons.dev/icons?i=${id}&theme=dark`);
      if (!r.ok) { console.warn("icon missing", id); continue; }
      let svg = await r.text();
      const k = `s${n++}_`;
      svg = svg.replace(/^[\s\S]*?<svg[^>]*>/, "").replace(/<\/svg>\s*$/, "")
        .replace(/id="([^"]+)"/g, `id="${k}$1"`).replace(/url\(#([^)]+)\)/g, `url(#${k}$1)`).replace(/href="#([^"]+)"/g, `href="#${k}$1"`);
      const x = labelW + ii * (S + gap), b = (ri * 0.25 + ii * 0.09).toFixed(2);
      body += `<g transform="translate(${x} ${y})"><g opacity="0"><animate attributeName="opacity" values="0;1" dur=".45s" begin="${b}s" fill="freeze"/>
<animateTransform attributeName="transform" type="translate" values="0 16;0 0" dur=".55s" begin="${b}s" fill="freeze"/>
<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -4;0 0" dur="3.2s" begin="${(+b + 1 + (ii % 3) * 0.4).toFixed(2)}s" repeatCount="indefinite"/>
<g transform="scale(${S / 256})"${ICON_FILTERS[style] ? ' filter="url(#ic)"' : ""}>${svg}</g></g></g></g>`;
    }
  }
  const Hh = top * 2 + rows.length * rowH - 22;
  return `<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="${W}" height="${Hh}" viewBox="0 0 ${W} ${Hh}">
<defs>${ICON_FILTERS[style] || ""}${RUN_GRAD}</defs>
${frame(W, Hh)}
${runner(W, Hh, 20, 12, 2)}
${body}</svg>`;
}

/* ---------------- main ---------------- */
mkdirSync("generated", { recursive: true });
const projects = [...(await loadDemos()), ...cfg.extraProjects.map((p) => ({ ...p, group: p.group || "Project" }))];
for (const f of readdirSync("generated")) if (f.startsWith("project-")) unlinkSync(`generated/${f}`);
projects.forEach((p, i) => writeFileSync(`generated/project-${p.id}.svg`, projectCard(p, i)));

try { writeFileSync(process.env.SKILLS_OUT || "generated/skills.svg", await skillsCard()); if (process.env.SKILLS_ONLY) process.exit(0); } catch (e) { console.warn("skills skipped:", e.message); }
try { writeFileSync("generated/stats.svg", statsCard({ ...(await loadStats()), projects: projects.length })); }
catch (e) { console.warn("stats skipped:", e.message); }

const cells = projects.map((p) => `<a href="${esc(p.url)}"><img src="generated/project-${p.id}.svg" width="49%" alt="${esc(p.title)} – ${esc(p.tagline || "")}"/></a>`);
const block = `<!-- PROJECTS:START (auto-generated – edit profile.config.json or TAF-demos/projects.json, not this block) -->\n<p align="center">\n${cells.join("\n")}\n</p>\n<!-- PROJECTS:END -->`;
const readme = readFileSync("README.md", "utf8");
writeFileSync("README.md", readme.replace(/<!-- PROJECTS:START[\s\S]*?<!-- PROJECTS:END -->/, block));
console.log(`built ${projects.length} project cards`);
