"""Generate every README visual asset from tokens + content data.
Run: python3 scripts/generate-assets.py  (idempotent)
"""
import pathlib

A = pathlib.Path("assets")
(A / "headers").mkdir(parents=True, exist_ok=True)
(A / "projects").mkdir(parents=True, exist_ok=True)

VOID, PANEL, CYAN, VIOLET, GREEN, INK, MUTED = "#05070D", "#0B0F1A", "#38BDF8", "#818CF8", "#34D399", "#EAF6FF", "#8B98B8"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
SANS = "Arial, Helvetica, sans-serif"

def save(path, svg):
    pathlib.Path(path).write_text(svg)
    print("wrote", path, len(svg))

# ---------------------------------------------------------------- hero
hero = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 620" width="1600" height="620" role="img" aria-label="Davis Ogega — full-stack engineer">
<defs>
<linearGradient id="name" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="{INK}"/><stop offset="55%" stop-color="{CYAN}"/><stop offset="100%" stop-color="{VIOLET}"/></linearGradient>
<linearGradient id="sweep" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="{CYAN}" stop-opacity="0"/><stop offset="50%" stop-color="{CYAN}" stop-opacity=".13"/><stop offset="100%" stop-color="{VIOLET}" stop-opacity="0"/></linearGradient>
<pattern id="grid" width="52" height="52" patternUnits="userSpaceOnUse"><path d="M52 0H0V52" fill="none" stroke="{CYAN}" stroke-opacity=".07"/></pattern>
</defs>
<rect width="1600" height="620" fill="{VOID}"/><rect width="1600" height="620" fill="url(#grid)"/>
<rect x="-700" y="0" width="700" height="620" fill="url(#sweep)"><animateTransform attributeName="transform" type="translate" from="0 0" to="3000 0" dur="9s" repeatCount="indefinite"/></rect>
<!-- corner brackets -->
<g stroke="{CYAN}" stroke-opacity=".55" stroke-width="3" fill="none">
<path d="M28 64 V28 H64"/><path d="M1536 28 H1572 V64"/><path d="M1572 556 V592 H1536"/><path d="M64 592 H28 V556"/></g>
<!-- orbit -->
<g transform="translate(1348 300)" fill="none" stroke="{CYAN}">
<circle r="168" stroke-opacity=".32"/><circle r="118" stroke-opacity=".2" stroke-dasharray="3 9"/><circle r="66" stroke-opacity=".45"/>
<g><circle cx="168" cy="0" r="6" fill="{CYAN}" stroke="none"/><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="13s" repeatCount="indefinite"/></g>
<g><circle cx="-118" cy="0" r="5" fill="{VIOLET}" stroke="none"/><animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="9s" repeatCount="indefinite"/></g>
<circle r="5" fill="{INK}" stroke="none"><animate attributeName="r" values="4;6;4" dur="3s" repeatCount="indefinite"/></circle></g>
<text x="84" y="122" font-family="{MONO}" font-size="22" letter-spacing="5" fill="{CYAN}">FULL-STACK ENGINEER // SYSTEMS BUILDER</text>
<text x="80" y="272" font-family="{SANS}" font-size="146" font-weight="700" letter-spacing="1" fill="url(#name)">DAVIS OGEGA</text>
<text x="84" y="336" font-family="{SANS}" font-size="33" fill="#B9C6E4">Designing resilient software from first commit to production edge.</text>
<!-- rotating focus lines -->
<g font-family="{MONO}" font-size="25" fill="{GREEN}">
<text x="84" y="412">$ focus --now="next.js 15 · react 19"<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.3;.36;1" dur="9s" repeatCount="indefinite"/></text>
<text x="84" y="412" opacity="0">$ focus --now="flutter · mobile that ships"<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;.3;.36;.63;.69;1" dur="9s" repeatCount="indefinite"/></text>
<text x="84" y="412" opacity="0">$ focus --now="ai systems · linux · edge"<animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;.63;.69;.97;1" dur="9s" repeatCount="indefinite"/></text>
</g>
<rect x="84" y="462" width="620" height="46" fill="none" stroke="{CYAN}" stroke-opacity=".35"/>
<circle cx="112" cy="485" r="7" fill="{GREEN}"><animate attributeName="opacity" values="1;.3;1" dur="2.2s" repeatCount="indefinite"/></circle>
<text x="132" y="494" font-family="{MONO}" font-size="20" letter-spacing="3" fill="{MUTED}">ONLINE · NAIROBI, KE · EST. SHIPPING</text>
<text x="84" y="562" font-family="{MONO}" font-size="18" letter-spacing="4" fill="{MUTED}">WEB · MOBILE · AI · INFRASTRUCTURE</text>
<line x1="84" y1="580" x2="1516" y2="580" stroke="{CYAN}" stroke-opacity=".22"/><rect x="84" y="578" width="110" height="4" fill="{CYAN}"/>
</svg>"""
save(A / "hero-v3.svg", hero)

# ---------------------------------------------------------------- section headers
HEADERS = [("01", "ABOUT"), ("02", "SELECTED BUILDS"), ("03", "STACK"), ("04", "GITHUB PULSE"), ("05", "TRAJECTORY"), ("06", "CONTACT")]
for num, title in HEADERS:
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 86" width="1600" height="86" role="img" aria-label="{title}">
<defs><linearGradient id="l" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="#0284C7"/><stop offset="100%" stop-color="#7C3AED" stop-opacity=".15"/></linearGradient></defs>
<rect x="0" y="18" width="10" height="48" fill="#0284C7"/>
<text x="34" y="58" font-family="{MONO}" font-size="34" font-weight="700" letter-spacing="6" fill="#0284C7">{num} · {title}</text>
<rect x="560" y="40" width="1040" height="3" fill="url(#l)"/><circle cx="1592" cy="41" r="5" fill="#0284C7"/></svg>"""
    save(A / "headers" / f"{num}.svg", svg)

# ---------------------------------------------------------------- project cards
PROJECTS = [
    ("rax-ai", "RAX AI", "AI PLATFORM", ["AI model &amp; API platform —", "inference, training, scale."], "RAX.AI · INFERENCE API", CYAN, VIOLET),
    ("aniwise", "ANIWISE", "AGRITECH AI", ["Animal care &amp; farm mgmt —", "expertise, offline-first."], "AI · OFFLINE-FIRST", GREEN, CYAN),
    ("healthsync", "HEALTHSYNC", "TELEMEDICINE", ["AI diagnostics, video consults,", "records &amp; prescriptions."], "AI · VIDEO · RECORDS", GREEN, VIOLET),
    ("sentisafe", "SENTISAFE", "SAFETY APP", ["SOS alerts, fake-call,", "wearable + AI threat detect."], "MOBILE · WEARABLES · AI", "#F472B6", CYAN),
    ("neuralcommerce", "NEURAL COMMERCE", "AI COMMERCE", ["Recommendations, dynamic", "pricing, fraud detection."], "AI · ANALYTICS", VIOLET, CYAN),
    ("smart-iot-farm", "SMART IOT FARM", "AGRITECH IOT", ["Soil sensors, automated", "irrigation, yield forecasts."], "IOT · SENSORS · FORECAST", GREEN, CYAN),
    ("cyberaudit", "CYBERAUDIT", "SECURITY R&amp;D", ["Vuln scanner, recon engine,", "exploit kill-chain visualizer."], "FASTAPI · TAURI", "#F472B6", VIOLET),
    ("hotspot-manager", "HOTSPOT MANAGER", "LINUX DESKTOP", ["Wi-Fi hotspot control — GTK,", "system tray, CLI, detection."], "LINUX · GTK · CLI", CYAN, GREEN),
    ("flutter-starter", "FLUTTER STARTER", "OPEN SOURCE", ["Material 3 foundation for", "polished cross-platform apps."], "FLUTTER · MATERIAL 3", CYAN, VIOLET),
]
for slug, name, tag, lines, stack, c1, c2 in PROJECTS:
    initials = "".join(w[0] for w in name.split() if w[0].isalpha())[:2].upper()
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 430" width="880" height="430" role="img" aria-label="{name} — {tag}">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="{c1}"/><stop offset="100%" stop-color="{c2}"/></linearGradient>
<radialGradient id="glow" cx="88%" cy="12%" r="75%"><stop offset="0%" stop-color="{c1}" stop-opacity=".28"/><stop offset="100%" stop-color="{c1}" stop-opacity="0"/></radialGradient></defs>
<rect width="880" height="430" rx="18" fill="{PANEL}"/>
<rect width="880" height="430" rx="18" fill="url(#glow)"/>
<rect width="880" height="8" rx="4" fill="url(#g)"/>
<circle cx="768" cy="118" r="72" fill="none" stroke="{c1}" stroke-opacity=".5"/><circle cx="768" cy="118" r="46" fill="none" stroke="{c1}" stroke-opacity=".25"/>
<text x="768" y="136" text-anchor="middle" font-family="{SANS}" font-size="44" font-weight="700" fill="{INK}">{initials}</text>
<text x="48" y="104" font-family="{MONO}" font-size="24" letter-spacing="4" fill="{c1}">{tag}</text>
<text x="46" y="172" font-family="{SANS}" font-size="52" font-weight="700" fill="{INK}">{name}</text>
<text x="48" y="238" font-family="{SANS}" font-size="32" fill="#B9C6E4">{lines[0]}</text>
<text x="48" y="280" font-family="{SANS}" font-size="32" fill="#B9C6E4">{lines[1]}</text>
<line x1="48" y1="332" x2="832" y2="332" stroke="{c1}" stroke-opacity=".35"/>
<text x="48" y="378" font-family="{MONO}" font-size="24" letter-spacing="2" fill="{MUTED}">{stack}</text>
<text x="832" y="382" text-anchor="end" font-family="{MONO}" font-size="26" fill="{c1}">&#8599;</text>
</svg>"""
    save(A / "projects" / f"{slug}.svg", svg)

# ---------------------------------------------------------------- stack panel
GROUPS = [
    ("FRONTEND", CYAN, [("Next.js 15", "App Router · RSC"), ("React 19", "Server Components"), ("TypeScript", "strict, end to end"), ("Tailwind CSS", "token-driven UI")]),
    ("MOBILE", VIOLET, [("Flutter", "cross-platform"), ("Dart", "null-safe"), ("Material 3", "modern design system")]),
    ("BACKEND &amp; SYSTEMS", GREEN, [("Python", "FastAPI services"), ("Linux", "GTK · CLI · servers"), ("AWS", "deployed in prod"), ("Tauri", "desktop, sandboxed")]),
]
cols = ""
for i, (title, color, rows) in enumerate(GROUPS):
    x = 48 + i * 520
    items = "".join(
        f'<circle cx="{x+10}" cy="{212+j*76}" r="6" fill="{color}"/>'
        f'<text x="{x+36}" y="{222+j*76}" font-family="{SANS}" font-size="31" font-weight="700" fill="{INK}">{n}</text>'
        f'<text x="{x+36}" y="{222+j*76+2}" font-size="0" fill="none"></text>'
        f'<text x="{x+10}" y="{252+j*76}" font-family="{MONO}" font-size="18" fill="{MUTED}">{d}</text>'
        for j, (n, d) in enumerate(rows))
    cols += f'<text x="{x}" y="96" font-family="{MONO}" font-size="24" letter-spacing="4" fill="{color}">{title}</text><line x1="{x}" y1="118" x2="{x+440}" y2="118" stroke="{color}" stroke-opacity=".4"/>{items}'
save(A / "stack.svg", f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 560" width="1600" height="560" role="img" aria-label="Tech stack">
<rect width="1600" height="500" rx="18" fill="{PANEL}"/><rect width="1600" height="8" rx="4" fill="{CYAN}"/>
{cols}</svg>""")

# ---------------------------------------------------------------- trajectory
NODES = [("NOW", "Next.js 15 · React 19", "Agentic workflows, edge deployment", CYAN),
         ("BUILDING", "AI platforms &amp; products", "Inference APIs · health, agriculture, commerce", VIOLET),
         ("NEXT", "Autonomous systems", "Distributed apps · ML-backed products", GREEN)]
nodes = ""
for i, (label, head, sub, color) in enumerate(NODES):
    x = 120 + i * 520
    nodes += (f'<circle cx="{x}" cy="150" r="17" fill="{color}"><animate attributeName="r" values="15;19;15" dur="3s" begin="{i*0.7}s" repeatCount="indefinite"/></circle>'
              f'<text x="{x}" y="222" font-family="{MONO}" font-size="23" letter-spacing="4" fill="{color}">{label}</text>'
              f'<text x="{x}" y="282" font-family="{SANS}" font-size="36" font-weight="700" fill="{INK}">{head}</text>'
              f'<text x="{x}" y="330" font-family="{SANS}" font-size="24" fill="#B9C6E4">{sub}</text>')
save(A / "trajectory.svg", f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 400" width="1600" height="400" role="img" aria-label="Trajectory">
<rect width="1600" height="400" rx="18" fill="{PANEL}"/>
<line x1="120" y1="150" x2="1160" y2="150" stroke="{CYAN}" stroke-opacity=".35" stroke-width="3"/>
<rect x="0" y="0" width="1600" height="8" rx="4" fill="{CYAN}"/>{nodes}</svg>""")
print("done")
