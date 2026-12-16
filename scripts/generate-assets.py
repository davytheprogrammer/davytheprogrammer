import pathlib
out = pathlib.Path("assets/hero.svg")
out.parent.mkdir(exist_ok=True)
svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 520" width="1600" height="520" role="img" aria-label="Davis Ogega — Full-stack engineer, web, mobile, AI systems">
  <defs>
    <linearGradient id="name" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#EAF6FF"/>
      <stop offset="55%" stop-color="#38BDF8"/>
      <stop offset="100%" stop-color="#818CF8"/>
    </linearGradient>
    <linearGradient id="sweep" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#38BDF8" stop-opacity="0"/>
      <stop offset="50%" stop-color="#38BDF8" stop-opacity=".14"/>
      <stop offset="100%" stop-color="#818CF8" stop-opacity="0"/>
    </linearGradient>
    <pattern id="grid" width="56" height="56" patternUnits="userSpaceOnUse">
      <path d="M56 0H0V56" fill="none" stroke="#38BDF8" stroke-opacity=".07"/>
    </pattern>
  </defs>
  <rect width="1600" height="520" fill="#05070D"/>
  <rect width="1600" height="520" fill="url(#grid)"/>
  <rect x="-600" y="0" width="600" height="520" fill="url(#sweep)">
    <animateTransform attributeName="transform" type="translate" from="0 0" to="2800 0" dur="9s" repeatCount="indefinite"/>
  </rect>
  <!-- orbit motif -->
  <g transform="translate(1360 252)" fill="none" stroke="#38BDF8">
    <circle r="150" stroke-opacity=".35"/>
    <circle r="105" stroke-opacity=".22" stroke-dasharray="3 8"/>
    <circle r="60" stroke-opacity=".45"/>
    <g>
      <circle cx="150" cy="0" r="5" fill="#38BDF8" stroke="none"/>
      <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="14s" repeatCount="indefinite"/>
    </g>
    <g>
      <circle cx="-105" cy="0" r="4" fill="#818CF8" stroke="none"/>
      <animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="10s" repeatCount="indefinite"/>
    </g>
    <circle r="4" fill="#EAF6FF" stroke="none">
      <animate attributeName="r" values="3;5;3" dur="3s" repeatCount="indefinite"/>
    </circle>
  </g>
  <rect x="72" y="118" width="34" height="3" fill="#38BDF8"/>
  <text x="72" y="106" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="19" letter-spacing="3" fill="#38BDF8">FULL-STACK ENGINEER // WEB · MOBILE · AI SYSTEMS</text>
  <text x="68" y="248" font-family="Arial, Helvetica, sans-serif" font-size="104" font-weight="700" letter-spacing="1" fill="url(#name)">DAVIS OGEGA</text>
  <text x="72" y="306" font-family="Arial, Helvetica, sans-serif" font-size="30" fill="#B9C6E4">Designing resilient software from first commit to production edge.</text>
  <text x="72" y="378" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="22" fill="#7C8DB0">davis@edge:~$ ship --stack="next.js, flutter, fastapi, linux" --env=prod</text>
  <circle cx="80" cy="432" r="6" fill="#34D399">
    <animate attributeName="opacity" values="1;.35;1" dur="2.4s" repeatCount="indefinite"/>
  </circle>
  <text x="98" y="440" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="19" letter-spacing="2" fill="#8B98B8">ONLINE · NAIROBI, KE · GITHUB // DAVYTHEPROGRAMMER</text>
  <line x1="72" y1="478" x2="1528" y2="478" stroke="#38BDF8" stroke-opacity=".25"/>
  <rect x="72" y="476" width="90" height="4" fill="#38BDF8"/>
</svg>
"""
out.write_text(svg)
print(f"wrote {out} ({len(svg)} bytes)")
