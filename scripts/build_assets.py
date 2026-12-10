"""Genera los SVG del perfil (cabecera, títulos, terminal, tarjetas de proyecto,
pipeline DevOps y pie). Sin dependencias: `python scripts/build_assets.py`.

Todo el diseño sale de los tokens de abajo; cambia un color aquí y se
regenera el perfil completo con la misma estética.
"""
from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"

# ─── Tokens de diseño ──────────────────────────────────────────────────────
BG = "#060912"
PANEL = "#0B1120"
LINE = "#1B2742"
TEXT = "#E6EDF3"
MUTED = "#8B9BB4"
DIM = "#4B5B78"
CYAN = "#22D3EE"
VIOLET = "#8B5CF6"
EMERALD = "#34D399"
AMBER = "#F59E0B"
PINK = "#F472B6"
MONO = "'JetBrains Mono','Fira Code','SFMono-Regular',Consolas,'Liberation Mono',monospace"
SANS = "'Segoe UI','Inter',Ubuntu,'Helvetica Neue',Arial,sans-serif"


def e(s: str) -> str:
    return escape(s, {'"': "&quot;"})


def defs(accent: str = CYAN, accent2: str = VIOLET) -> str:
    """Bloque <defs> común: cuadrículas, ruido, brillos y degradados."""
    return f"""
  <defs>
    <pattern id="gs" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M24 0H0V24" fill="none" stroke="{LINE}" stroke-width=".6"/>
    </pattern>
    <pattern id="gl" width="120" height="120" patternUnits="userSpaceOnUse">
      <rect width="120" height="120" fill="url(#gs)"/>
      <path d="M120 0H0V120" fill="none" stroke="#24345A" stroke-width="1"/>
      <circle cx="0" cy="0" r="1.6" fill="{accent}" opacity=".55"/>
    </pattern>
    <pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r=".9" fill="#2A3A5E"/>
    </pattern>
    <radialGradient id="fade" cx="50%" cy="45%" r="70%">
      <stop offset="0" stop-color="#fff" stop-opacity="1"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </radialGradient>
    <mask id="fadeMask"><rect width="100%" height="100%" fill="url(#fade)"/></mask>
    <radialGradient id="orbA"><stop offset="0" stop-color="{accent}" stop-opacity=".38"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/></radialGradient>
    <radialGradient id="orbB"><stop offset="0" stop-color="{accent2}" stop-opacity=".34"/><stop offset="1" stop-color="{accent2}" stop-opacity="0"/></radialGradient>
    <linearGradient id="brand" x1="0" x2="1" y1="0" y2="0" gradientUnits="objectBoundingBox" spreadMethod="reflect">
      <stop offset="0" stop-color="{CYAN}"/>
      <stop offset=".5" stop-color="{VIOLET}"/>
      <stop offset="1" stop-color="{EMERALD}"/>
      <animateTransform attributeName="gradientTransform" type="translate" values="0 0;1 0;0 0" dur="8s" repeatCount="indefinite"/>
    </linearGradient>
    <linearGradient id="acc" x1="0" x2="1"><stop offset="0" stop-color="{accent}"/><stop offset="1" stop-color="{accent2}"/></linearGradient>
    <linearGradient id="rule" x1="0" x2="1"><stop offset="0" stop-color="{accent}" stop-opacity=".9"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/></linearGradient>
    <filter id="glow" x="-20%" y="-50%" width="140%" height="200%">
      <feGaussianBlur stdDeviation="5" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.2"/></filter>
    <filter id="noise">
      <feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" stitchTiles="stitch"/>
      <feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .055 0"/>
    </filter>
  </defs>"""


def backdrop(w: int, h: int, rx: int = 16, orbs: bool = True) -> str:
    """Fondo: panel oscuro + cuadrícula con desvanecido + ruido + brillos + marco."""
    o = ""
    if orbs:
        o = (f'<circle cx="{w*0.12:.0f}" cy="{h*0.1:.0f}" r="{max(w, h)*0.32:.0f}" fill="url(#orbA)"/>'
             f'<circle cx="{w*0.9:.0f}" cy="{h*0.35:.0f}" r="{max(w, h)*0.28:.0f}" fill="url(#orbB)"/>')
    return f"""
  <clipPath id="frame"><rect width="{w}" height="{h}" rx="{rx}"/></clipPath>
  <g clip-path="url(#frame)">
    <rect width="{w}" height="{h}" fill="{BG}"/>
    {o}
    <rect width="{w}" height="{h}" fill="url(#gl)" mask="url(#fadeMask)"/>
    <rect width="{w}" height="{h}" filter="url(#noise)"/>
  </g>
  <rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="{rx}" fill="none" stroke="{LINE}"/>"""


def brackets(w: int, h: int, c: str = CYAN, inset: int = 14, s: int = 18) -> str:
    i, j = inset, s
    d = (f"M{i} {i+j}V{i}H{i+j} M{w-i-j} {i}H{w-i}V{i+j} "
         f"M{w-i} {h-i-j}V{h-i}H{w-i-j} M{i+j} {h-i}H{i}V{h-i-j}")
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="2" opacity=".85"/>'


def shuar_band(x: int, y: int, w: int, h: int = 18, stroke: str = "url(#brand)") -> str:
    """Franja geométrica inspirada en los rombos y zigzags del arte Shuar."""
    step = h * 2
    d, z = [], []
    n = int(w // step) + 1
    for k in range(n):
        cx = x + k * step + h
        d.append(f"M{cx-h} {y+h/2}L{cx} {y}L{cx+h} {y+h/2}L{cx} {y+h}Z")
        d.append(f"M{cx-h/2.2} {y+h/2}L{cx} {y+h/4.4}L{cx+h/2.2} {y+h/2}L{cx} {y+h-h/4.4}Z")
    for k in range(n * 2):
        px = x + k * h
        z.append(f"{'M' if k == 0 else 'L'}{px} {y + (h + 6 if k % 2 == 0 else h + 12)}")
    return (f'<g opacity=".75"><path d="{" ".join(d)}" fill="none" stroke="{stroke}" stroke-width="1.4"/>'
            f'<path d="{" ".join(z)}" fill="none" stroke="{stroke}" stroke-width="1" opacity=".6"/></g>')


def svg(w: int, h: int, body: str, accent=CYAN, accent2=VIOLET, title="") -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{e(title)}"><title>{e(title)}</title>{defs(accent, accent2)}{body}\n</svg>\n')


def t(x, y, s, size=14, fill=TEXT, font=MONO, weight=400, anchor="start", extra="") -> str:
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" {extra}>{e(s)}</text>')


# ─── Cabecera ──────────────────────────────────────────────────────────────
def header() -> str:
    W, H = 1200, 440
    vx, hz = 600, 318
    floor = []
    for i in range(-14, 15):
        floor.append(f'<line x1="{vx + i*26}" y1="{hz}" x2="{vx + i*150}" y2="{H}" />')
    for k, yy in enumerate([322, 328, 337, 349, 365, 386, 412, 440]):
        floor.append(f'<line x1="0" y1="{yy}" x2="{W}" y2="{yy}" opacity="{0.35 + k*0.08:.2f}"/>')
    cmd = "$ deploy --stack next,nest,flutter --cloud digitalocean,vercel,render"
    cw = len(cmd) * 8.45
    box_w = cw + 70
    bx = (W - box_w) / 2
    body = f"""
  {backdrop(W, H)}
  <g clip-path="url(#frame)">
    <g stroke="{CYAN}" stroke-width=".8" opacity=".35">{''.join(floor)}</g>
    <rect x="0" y="{hz-60}" width="{W}" height="60" fill="{BG}" opacity=".0"/>
    <rect x="0" y="{hz-1}" width="{W}" height="2" fill="url(#brand)" filter="url(#glow)"/>
    <rect width="{W}" height="2" fill="{CYAN}" opacity=".10">
      <animate attributeName="y" values="-2;{H};-2" dur="9s" repeatCount="indefinite"/>
    </rect>
  </g>
  {brackets(W, H)}
  <g>
    <circle cx="44" cy="50" r="5" fill="{EMERALD}"><animate attributeName="opacity" values="1;.2;1" dur="1.6s" repeatCount="indefinite"/></circle>
    <circle cx="44" cy="50" r="10" fill="none" stroke="{EMERALD}" opacity=".5"><animate attributeName="r" values="5;14;5" dur="1.6s" repeatCount="indefinite"/><animate attributeName="opacity" values=".6;0;.6" dur="1.6s" repeatCount="indefinite"/></circle>
    {t(60, 55, "SYSTEM ONLINE", 13, EMERALD, weight=700, extra='letter-spacing="3"')}
    {t(1160, 55, "1.83°S · 78.18°W · ECUADOR", 13, MUTED, anchor="end", extra='letter-spacing="2"')}
    {t(60, 76, "build 2026.12 · uptime ∞", 11, DIM, extra='letter-spacing="2"')}
    {t(1160, 76, "node: shuar-dev-01", 11, DIM, anchor="end", extra='letter-spacing="2"')}
  </g>
  {t(600, 132, "‹/› FULL-STACK · CLOUD · AI ENGINEER", 15, CYAN, anchor="middle", weight=600, extra='letter-spacing="5"')}
  <text x="600" y="214" font-family="{SANS}" font-size="88" font-weight="800" text-anchor="middle" letter-spacing="8" fill="{CYAN}" opacity=".35" filter="url(#soft)">KAAR JOSEPH</text>
  <text x="600" y="214" font-family="{SANS}" font-size="88" font-weight="800" text-anchor="middle" letter-spacing="8" fill="url(#brand)">KAAR JOSEPH</text>
  {t(600, 254, "Ingeniero en Ciencias Computacionales  ·  Raíces Shuar  ·  Ecuador", 19, MUTED, SANS, anchor="middle", extra='letter-spacing=".5"')}
  <rect x="{bx:.0f}" y="272" width="{box_w:.0f}" height="38" rx="10" fill="{PANEL}" stroke="#24345A"/>
  <circle cx="{bx+18:.0f}" cy="291" r="4" fill="{PINK}"/><circle cx="{bx+32:.0f}" cy="291" r="4" fill="{AMBER}"/><circle cx="{bx+46:.0f}" cy="291" r="4" fill="{EMERALD}"/>
  <clipPath id="typing"><rect x="{bx+60:.0f}" y="276" height="30" width="0">
    <animate attributeName="width" values="0;{cw:.0f};{cw:.0f};0" keyTimes="0;.55;.92;1" dur="7s" repeatCount="indefinite"/>
  </rect></clipPath>
  <g clip-path="url(#typing)">{t(round(bx+62), 296, cmd, 14, TEXT)}</g>
  <rect x="{bx+62:.0f}" y="281" width="8" height="18" fill="{CYAN}">
    <animate attributeName="x" values="{bx+62:.0f};{bx+64+cw:.0f};{bx+64+cw:.0f};{bx+62:.0f}" keyTimes="0;.55;.92;1" dur="7s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="1;0;1" dur=".8s" repeatCount="indefinite"/>
  </rect>
  {shuar_band(30, H-34, W-60, 14)}
"""
    return svg(W, H, body, title="Kaar Joseph — Full-Stack · Cloud · AI Engineer")


# ─── Título de sección ─────────────────────────────────────────────────────
def section(num: str, title: str, tag: str, accent: str = CYAN) -> str:
    W, H = 1200, 76
    tx = 112
    end = tx + len(title) * 20.5 + 24
    tag_w = len(tag) * 7.3 + 26
    line_end = W - 40 - tag_w - 16
    body = f"""
  {backdrop(W, H, rx=12, orbs=False)}
  <rect x="0" y="0" width="5" height="{H}" fill="{accent}"/>
  {t(30, 47, num, 18, accent, weight=700, extra='letter-spacing="1"')}
  {t(tx, 48, title.upper(), 26, TEXT, SANS, 800, extra='letter-spacing="3"')}
  <rect x="{end:.0f}" y="38" width="{line_end-end:.0f}" height="2" fill="url(#rule)"/>
  <circle cy="39" r="3" fill="{accent}" filter="url(#glow)">
    <animate attributeName="cx" values="{end:.0f};{line_end:.0f};{end:.0f}" dur="5s" repeatCount="indefinite"/>
  </circle>
  <rect x="{W-40-tag_w:.0f}" y="25" width="{tag_w:.0f}" height="28" rx="6" fill="{PANEL}" stroke="{accent}" stroke-opacity=".45"/>
  {t(W-40-tag_w/2, 44, tag, 12, accent, anchor="middle", extra='letter-spacing="1"')}
"""
    return svg(W, H, body, accent=accent, title=title)


# ─── Terminal tipo neofetch ────────────────────────────────────────────────
def neofetch() -> str:
    W, H = 1200, 470
    art = [
        "            ◆            ",
        "          ◆   ◆          ",
        "        ◆   ◇   ◆        ",
        "      ◆   ◇ ◆ ◇   ◆      ",
        "    ◆   ◇ ◆ ▲ ◆ ◇   ◆    ",
        "  ◆   ◇ ◆ ▲ ■ ▲ ◆ ◇   ◆  ",
        "    ◆   ◇ ◆ ▲ ◆ ◇   ◆    ",
        "      ◆   ◇ ◆ ◇   ◆      ",
        "        ◆   ◇   ◆        ",
        "          ◆   ◆          ",
        "            ◆            ",
    ]
    rows = [
        ("Rol", "Full-Stack · Cloud · AI Engineer"),
        ("Formación", "Ing. Ciencias Computacionales — UPS"),
        ("Origen", "Ecuador · Pueblo Shuar · tradición × tecnología"),
        ("Arquitectura", "Monolitos modulares · Multi-tenant · Offline-first"),
        ("Frontend", "Next.js · React · Angular · Tailwind · Flutter"),
        ("Backend", "NestJS · Node.js · Django · Flask · Spring · Go"),
        ("Datos", "PostgreSQL + PostGIS · Prisma · Redis/BullMQ"),
        ("Cloud", "DigitalOcean · Vercel · Render · Docker"),
        ("DevOps", "GitHub Actions · Turborepo · pnpm · Sentry"),
        ("IA", "Visión por computador · NLP · PyCUDA (GPU)"),
        ("Ahora", "Construyendo SaaS para Latinoamérica"),
    ]
    art_svg = "".join(
        f'<text x="70" y="{150 + i*24}" font-family="{MONO}" font-size="15" fill="url(#acc)" xml:space="preserve">{e(a)}</text>'
        for i, a in enumerate(art))
    info = [t(470, 118, "kaar", 16, CYAN, weight=700) +
            t(470 + 4*9.6, 118, "@", 16, MUTED) + t(470 + 5*9.6, 118, "shuar-dev", 16, VIOLET, weight=700),
            f'<line x1="470" y1="130" x2="{470 + 14*9.6:.0f}" y2="130" stroke="{DIM}" stroke-dasharray="4 3"/>']
    for i, (k, v) in enumerate(rows):
        y = 158 + i * 24
        info.append(t(470, y, k, 15, CYAN, weight=700) + t(612, y, v, 15, TEXT))
    swatch = "".join(f'<rect x="{470 + i*34}" y="{430 - 18}" width="30" height="14" rx="3" fill="{c}"/>'
                     for i, c in enumerate([BG, PINK, AMBER, EMERALD, CYAN, VIOLET, "#60A5FA", TEXT]))
    body = f"""
  {backdrop(W, H)}
  <rect x="1" y="1" width="{W-2}" height="40" rx="15" fill="{PANEL}"/>
  <rect x="1" y="26" width="{W-2}" height="15" fill="{PANEL}"/>
  <line x1="0" y1="41" x2="{W}" y2="41" stroke="{LINE}"/>
  <circle cx="26" cy="21" r="6" fill="{PINK}"/><circle cx="46" cy="21" r="6" fill="{AMBER}"/><circle cx="66" cy="21" r="6" fill="{EMERALD}"/>
  {t(600, 26, "kaar@shuar-dev: ~ — zsh — 120×32", 13, MUTED, anchor="middle")}
  {t(40, 84, "➜", 15, EMERALD, weight=700)}{t(64, 84, "~", 15, CYAN, weight=700)}{t(86, 84, "neofetch --about", 15, TEXT)}
  {art_svg}
  {''.join(info)}
  {swatch}
  {t(40, 455, "➜", 15, EMERALD, weight=700)}{t(64, 455, "~", 15, CYAN, weight=700)}
  <rect x="86" y="442" width="9" height="17" fill="{CYAN}"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>
"""
    return svg(W, H, body, title="Sobre mí — Kaar Joseph")


# ─── Primitivas de diagrama ────────────────────────────────────────────────
def node(x, y, w, h, label, lines, c=CYAN, big=False) -> str:
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{PANEL}" fill-opacity=".92" stroke="{c}" stroke-opacity=".55"/>',
           f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="url(#dots)" opacity=".5"/>',
           f'<rect x="{x}" y="{y+10}" width="3" height="{h-20}" rx="1.5" fill="{c}"/>',
           t(x + 16, y + 24, label, 13 if not big else 14, c, weight=700, extra='letter-spacing="1.5"')]
    for i, ln in enumerate(lines):
        out.append(t(x + 16, y + 46 + i * 19, ln, 12.5, TEXT if i == 0 else MUTED))
    return "".join(out)


def flow(d, c=CYAN, dur=2.4, dash=False, delay=0.0) -> str:
    sd = ' stroke-dasharray="5 5"' if dash else ""
    return (f'<path d="{d}" fill="none" stroke="{c}" stroke-opacity=".45" stroke-width="1.5"{sd}/>'
            f'<circle r="3.5" fill="{c}" filter="url(#glow)"><animateMotion dur="{dur}s" begin="{delay}s" repeatCount="indefinite" path="{d}"/></circle>')


def chip(x, y, txt, c) -> tuple[str, float]:
    w = len(txt) * 7.4 + 30
    return (f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="30" rx="15" fill="{c}" fill-opacity=".12" stroke="{c}" stroke-opacity=".6"/>'
            f'<circle cx="{x+15:.0f}" cy="{y+15}" r="3.5" fill="{c}"/>'
            + t(round(x + 25), y + 20, txt, 12, TEXT)), w


def chips(x, y, items) -> str:
    out = []
    for txt, c in items:
        s, w = chip(x, y, txt, c)
        out.append(s)
        x += w + 12
    return "".join(out)


def card_head(W, tag, status, title, subtitle, c1, c2) -> str:
    tw = len(tag) * 9.3 + 30
    return f"""
  <rect x="40" y="34" width="{tw:.0f}" height="28" rx="14" fill="{c1}" fill-opacity=".14" stroke="{c1}" stroke-opacity=".6"/>
  {t(40 + tw/2, 53, tag, 12, c1, weight=700, anchor="middle", extra='letter-spacing="2"')}
  <circle cx="{W-48}" cy="48" r="5" fill="{c1}"><animate attributeName="opacity" values="1;.25;1" dur="1.4s" repeatCount="indefinite"/></circle>
  {t(W-62, 53, status, 12, MUTED, anchor="end", extra='letter-spacing="2"')}
  <text x="40" y="122" font-family="{SANS}" font-size="56" font-weight="800" letter-spacing="4" fill="url(#acc)">{e(title)}</text>
  {t(40, 156, subtitle, 17, MUTED, SANS)}"""


# ─── Proyecto: TRAZZA ──────────────────────────────────────────────────────
def trazza() -> str:
    W, H = 1200, 640
    c1, c2 = EMERALD, CYAN
    body = f"""
  {backdrop(W, H)}
  {brackets(W, H, c1)}
  {card_head(W, "NANTAR TECH · AGRITECH SaaS", "MONOREPO · TURBOREPO + PNPM", "TRAZZA",
             "Trazabilidad agrícola de origen — cacao, café y guayusa — lista para EUDR, con o sin señal.", c1, c2)}
  {flow("M210 266 C210 306 480 296 520 338", c1, 2.6)}
  {flow("M600 266 L600 338", c1, 2.0, delay=.4)}
  {flow("M990 266 C990 306 720 296 680 338", c1, 2.8, delay=.8)}
  {flow("M600 418 L600 468", CYAN, 1.6)}
  {flow("M300 378 L270 378", VIOLET, 2.2, dash=True)}
  {flow("M900 378 L930 378", AMBER, 2.2, dash=True)}
  {node(60, 186, 300, 80, "PANEL WEB", ["Next.js · React · Tailwind · Radix", "oficina · comprador · páginas públicas"], c1)}
  {node(450, 186, 300, 80, "CAMPO · PWA", ["Next.js · Dexie · Workbox · Leaflet", "offline-first · mapas · GSAP/Motion"], c1)}
  {node(840, 186, 300, 80, "APP MÓVIL", ["Flutter · Riverpod · Drift · Dio", "sync offline · GPS · cifrado"], c1)}
  {node(300, 338, 600, 80, "API · NESTJS — MONOLITO MODULAR + WORKER", ["JWT (jose) · Argon2 · Helmet · Throttler · Swagger · Pino", "cola de trabajos · contratos Zod compartidos · Vitest"], CYAN, big=True)}
  {node(40, 338, 230, 80, "PAQUETES", ["contratos · dominio", "i18n: español + shuar"], VIOLET)}
  {node(930, 338, 230, 80, "INTEGRACIONES", ["correo transaccional", "Brevo · plantillas"], AMBER)}
  {node(300, 468, 600, 80, "POSTGRESQL 16 + POSTGIS 3.4", ["roles NOINHERIT · contexto por transacción · dbmate + Prisma", "250+ pruebas SQL · prueba de concurrencia · semillas demo"], "#60A5FA", big=True)}
  {chips(40, 580, [("DigitalOcean NYC3 · producción + Managed DB", "#0080FF"), ("Render · staging API + worker", PINK), ("Vercel · Panel", TEXT), ("GitHub Actions · CI", AMBER)])}
"""
    return svg(W, H, body, c1, c2, title="TRAZZA — arquitectura")


# ─── Proyecto: PANDORA ─────────────────────────────────────────────────────
def pandora() -> str:
    W, H = 1200, 600
    c1, c2 = VIOLET, PINK
    body = f"""
  {backdrop(W, H)}
  {brackets(W, H, c1)}
  {card_head(W, "FSO · ERP CLOUD SaaS", "MULTI-TENANT · FACTURACIÓN SRI", "PANDORA ERP",
             "ERP en la nube: facturación electrónica, inventario, caja, compras y contabilidad.", c1, c2)}
  {flow("M240 226 C270 226 270 290 300 290", c1, 2.0)}
  {flow("M240 306 L300 306", c1, 1.6, delay=.3)}
  {flow("M240 386 C270 386 270 322 300 322", c1, 2.0, delay=.6)}
  {flow("M540 306 L600 306", c2, 1.4)}
  {flow("M860 306 C890 306 890 226 920 226", "#60A5FA", 2.0)}
  {flow("M860 306 L920 306", "#EF4444", 1.6, delay=.4)}
  {flow("M860 306 C890 306 890 386 920 386", AMBER, 2.0, delay=.8)}
  {node(40, 196, 200, 60, "SUPER ADMIN", ["plataforma · planes"], c1)}
  {node(40, 276, 200, 60, "ADMIN", ["empresa cliente"], c1)}
  {node(40, 356, 200, 60, "OPERATIVOS", ["cajero · bodega · contador"], c1)}
  {node(300, 196, 240, 220, "FRONTEND", ["Next.js 14 · TypeScript", "TanStack Query", "Zustand · NextAuth", "Chart.js · Framer Motion", "jsPDF · XLSX", "cabeceras de seguridad", "Vitest", "arquitectura modular"], c2)}
  {node(600, 196, 260, 220, "API · NESTJS", ["Prisma · adapter-pg", "JWT · Passport · Throttler", "BullMQ · eventos · cron", "PDF/Excel · códigos de barra", "Sentry · Helmet · compresión", "Swagger · Jest", "multi-tenant por empresa"], c1)}
  {node(920, 196, 240, 60, "POSTGRESQL", ["Prisma · migraciones"], "#60A5FA")}
  {node(920, 276, 240, 60, "REDIS · BULLMQ", ["colas y reintentos"], "#EF4444")}
  {node(920, 356, 240, 60, "SRI ECUADOR", ["SOAP · firma XAdES"], AMBER)}
  <rect x="40" y="448" width="1120" height="64" rx="10" fill="{PANEL}" stroke="{LINE}"/>
  {t(60, 474, "CI/CD", 12, c1, weight=700, extra='letter-spacing="2"')}
  {t(60, 498, "migraciones en ensayo  →  backup cifrado (age)  →  aplicar  →  deploy  →  smoke test  →  backups diarios con retención", 13, TEXT)}
  {chips(40, 536, [("Vercel · Frontend", TEXT), ("Render · API", PINK), ("GitHub Actions fijadas por SHA", AMBER), ("Sentry · monitoreo", c1)])}
"""
    return svg(W, H, body, c1, c2, title="PANDORA ERP — arquitectura")


# ─── Pipeline DevOps ───────────────────────────────────────────────────────
def pipeline() -> str:
    W, H = 1200, 300
    stages = [
        ("01", "COMMIT", ["pnpm · Turborepo", "ESLint · Prettier"], CYAN),
        ("02", "CI", ["typecheck · tests", "fronteras de módulos"], "#60A5FA"),
        ("03", "SEGURIDAD", ["actions fijadas (SHA)", "gitleaks · Helmet"], VIOLET),
        ("04", "BASE DE DATOS", ["migraciones en ensayo", "backup cifrado (age)"], PINK),
        ("05", "DEPLOY", ["DigitalOcean · Render", "Vercel"], AMBER),
        ("06", "OBSERVAR", ["smoke tests · /salud", "Sentry · Pino"], EMERALD),
    ]
    xs = [100 + i * 200 for i in range(6)]
    parts = [backdrop(W, H), brackets(W, H),
             t(40, 52, "// PIPELINE DE ENTREGA — ASÍ LLEVO CÓDIGO A PRODUCCIÓN", 13, MUTED, weight=700, extra='letter-spacing="2"'),
             f'<line x1="{xs[0]}" y1="140" x2="{xs[-1]}" y2="140" stroke="{LINE}" stroke-width="4" stroke-linecap="round"/>',
             f'<rect x="{xs[0]}" y="138" height="4" rx="2" width="0" fill="url(#brand)" filter="url(#glow)">'
             f'<animate attributeName="width" values="0;{xs[-1]-xs[0]};{xs[-1]-xs[0]}" keyTimes="0;.7;1" dur="6s" repeatCount="indefinite"/></rect>']
    for i, (n, name, lines, c) in enumerate(stages):
        x = xs[i]
        b = i * 0.7
        parts.append(f'<circle cx="{x}" cy="140" r="30" fill="{PANEL}" stroke="{c}" stroke-width="2"/>'
                     f'<circle cx="{x}" cy="140" r="30" fill="none" stroke="{c}" opacity="0">'
                     f'<animate attributeName="r" values="30;44" dur="6s" begin="{b}s" repeatCount="indefinite" keyTimes="0;1"/>'
                     f'<animate attributeName="opacity" values=".8;0;0" keyTimes="0;.12;1" dur="6s" begin="{b}s" repeatCount="indefinite"/></circle>'
                     + t(x, 146, n, 17, c, weight=800, anchor="middle")
                     + t(x, 204, name, 14, TEXT, weight=700, anchor="middle", extra='letter-spacing="2"')
                     + t(x, 228, lines[0], 12, MUTED, anchor="middle")
                     + t(x, 248, lines[1], 12, MUTED, anchor="middle"))
    parts.append(t(1160, 52, "✓ verde en main", 13, EMERALD, weight=700, anchor="end"))
    return svg(W, H, "".join(parts), title="Pipeline DevOps")


# ─── Pie ───────────────────────────────────────────────────────────────────
def footer() -> str:
    W, H = 1200, 170
    body = f"""
  {backdrop(W, H)}
  {shuar_band(30, 24, W-60, 14)}
  {t(600, 98, "“Explora, aprende y mejora continuamente; siempre hay algo nuevo que descubrir.”", 18, TEXT, SANS, anchor="middle")}
  {t(600, 132, "// END OF TRANSMISSION · nos vemos en el código", 13, CYAN, anchor="middle", extra='letter-spacing="3"')}
  <rect x="{600 + 47*10.8/2 + 4:.0f}" y="121" width="8" height="15" fill="{CYAN}"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>
"""
    return svg(W, H, body, title="Gracias por visitar")


SECTIONS = {
    "about": ("01", "Sobre mí", "whoami", CYAN),
    "projects": ("02", "Proyectos insignia", "production", EMERALD),
    "devops": ("03", "Arquitectura & DevOps", "ci/cd", AMBER),
    "stack": ("04", "Tech stack", "package.json", VIOLET),
    "more": ("05", "Más proyectos", "git log", "#60A5FA"),
    "metrics": ("06", "Métricas", "live · daily", PINK),
    "music": ("07", "Lo que suena", "now playing", EMERALD),
}


def main() -> None:
    OUT.mkdir(exist_ok=True)
    files = {
        "header.svg": header(),
        "about.svg": neofetch(),
        "project-trazza.svg": trazza(),
        "project-pandora.svg": pandora(),
        "pipeline.svg": pipeline(),
        "footer.svg": footer(),
    }
    for key, args in SECTIONS.items():
        files[f"title-{key}.svg"] = section(*args)
    for name, content in files.items():
        (OUT / name).write_text(content, encoding="utf-8", newline="\n")
        print(f"✓ assets/{name}")


if __name__ == "__main__":
    main()
