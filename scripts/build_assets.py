"""Genera los SVG del perfil: cabecera, tarjeta "sobre mí", títulos de sección y pie.

    python scripts/build_assets.py

Paleta «Amazonía»: tinta verde oscura, jade como color principal y oro como
acento puntual. Cambia los tokens de abajo y todo el perfil se regenera igual.
"""
from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"

# ─── Tokens ────────────────────────────────────────────────────────────────
INK = "#0E1512"      # fondo
PANEL = "#131C18"    # superficies
LINE = "#22302A"     # bordes
TEXT = "#E6EDE9"
MUTED = "#93A69D"
DIM = "#55675E"
JADE = "#3DDC97"     # principal
MINT = "#9FEFCB"     # degradado del jade
GOLD = "#E9B949"     # acento (usar poco)
MONO = "'JetBrains Mono','Fira Code','SFMono-Regular',Consolas,'Liberation Mono',monospace"
SANS = "'Segoe UI','Inter',Ubuntu,'Helvetica Neue',Arial,sans-serif"
W = 1200


def e(s: str) -> str:
    return escape(s, {'"': "&quot;"})


def t(x, y, s, size=14, fill=TEXT, font=MONO, weight=400, anchor="start", extra="") -> str:
    return (f'<text x="{x:.0f}" y="{y:.0f}" font-family="{font}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" {extra}>{e(s)}</text>')


DEFS = f"""
  <defs>
    <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse">
      <circle cx="1.5" cy="1.5" r="1" fill="{LINE}"/>
    </pattern>
    <radialGradient id="glowA"><stop offset="0" stop-color="{JADE}" stop-opacity=".22"/><stop offset="1" stop-color="{JADE}" stop-opacity="0"/></radialGradient>
    <radialGradient id="glowB"><stop offset="0" stop-color="{GOLD}" stop-opacity=".12"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient>
    <linearGradient id="name" x1="0" x2="1" spreadMethod="reflect">
      <stop offset="0" stop-color="{JADE}"/><stop offset=".55" stop-color="{MINT}"/><stop offset="1" stop-color="{GOLD}"/>
      <animateTransform attributeName="gradientTransform" type="translate" values="-.5 0;.5 0;-.5 0" dur="10s" repeatCount="indefinite"/>
    </linearGradient>
    <linearGradient id="rule" x1="0" x2="1"><stop offset="0" stop-color="{JADE}" stop-opacity=".8"/><stop offset="1" stop-color="{JADE}" stop-opacity="0"/></linearGradient>
    <filter id="blur" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>
  </defs>"""


def frame(h: int, rx: int = 14, glow: bool = True, dots: bool = False) -> str:
    g = ""
    if glow:
        g = (f'<circle cx="{W*0.15:.0f}" cy="0" r="{max(h, 300)*0.9:.0f}" fill="url(#glowA)"/>'
             f'<circle cx="{W*0.92:.0f}" cy="{h:.0f}" r="{max(h, 300)*0.8:.0f}" fill="url(#glowB)"/>')
    d = f'<rect width="{W}" height="{h}" fill="url(#dots)" opacity=".7"/>' if dots else ""
    return (f'<clipPath id="clip"><rect width="{W}" height="{h}" rx="{rx}"/></clipPath>'
            f'<g clip-path="url(#clip)"><rect width="{W}" height="{h}" fill="{INK}"/>{g}{d}</g>'
            f'<rect x=".5" y=".5" width="{W-1}" height="{h-1}" rx="{rx}" fill="none" stroke="{LINE}"/>')


def band(x: float, y: float, w: float, s: float = 7, color: str = JADE, opacity: float = .55) -> str:
    """Franja de rombos escalonados, inspirada en los diseños geométricos Shuar."""
    parts = []
    step = s * 4
    k = 0
    while x + k * step + step <= x + w + 0.1:
        cx = x + k * step + step / 2
        parts.append(f"M{cx-s*2} {y}L{cx} {y-s}L{cx+s*2} {y}L{cx} {y+s}Z")
        parts.append(f"M{cx-s*.8} {y}L{cx} {y-s*.4}L{cx+s*.8} {y}L{cx} {y+s*.4}Z")
        k += 1
    return (f'<path d="{" ".join(parts)}" fill="none" stroke="{color}" stroke-width="1.2" '
            f'stroke-linejoin="round" opacity="{opacity}"/>')


def svg(h: int, body: str, title: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" '
            f'role="img" aria-label="{e(title)}"><title>{e(title)}</title>{DEFS}{body}\n</svg>\n')


# ─── Cabecera ──────────────────────────────────────────────────────────────
def header() -> str:
    H = 360
    cmd = "$ deploy --stack next,nest,flutter --cloud aws,gcp,digitalocean"
    cw = len(cmd) * 8.43
    bw = cw + 76
    bx = (W - bw) / 2
    body = f"""
  {frame(H, dots=True)}
  <g>
    <circle cx="48" cy="44" r="4.5" fill="{JADE}"><animate attributeName="opacity" values="1;.25;1" dur="2s" repeatCount="indefinite"/></circle>
    {t(64, 49, "DISPONIBLE PARA PROYECTOS", 12, JADE, weight=700, extra='letter-spacing="2.5"')}
    {t(W-44, 49, "ECUADOR · UTC−5", 12, MUTED, anchor="end", extra='letter-spacing="2.5"')}
  </g>
  {t(600, 112, "FULL-STACK · CLOUD · IA", 14, GOLD, weight=700, anchor="middle", extra='letter-spacing="6"')}
  <text x="600" y="190" font-family="{SANS}" font-size="84" font-weight="800" text-anchor="middle" letter-spacing="6" fill="{JADE}" opacity=".35" filter="url(#blur)">KAAR JOSEPH</text>
  <text x="600" y="190" font-family="{SANS}" font-size="84" font-weight="800" text-anchor="middle" letter-spacing="6" fill="url(#name)">KAAR JOSEPH</text>
  {t(600, 228, "Ingeniero en Ciencias Computacionales  ·  Pueblo Shuar  ·  Ecuador", 18, MUTED, SANS, anchor="middle")}
  <rect x="{bx:.0f}" y="252" width="{bw:.0f}" height="40" rx="10" fill="{PANEL}" stroke="{LINE}"/>
  {t(bx+20, 277, "❯", 14, JADE, weight=700)}
  <clipPath id="typing"><rect x="{bx+40:.0f}" y="256" height="32" width="0">
    <animate attributeName="width" values="0;{cw:.0f};{cw:.0f};0" keyTimes="0;.5;.93;1" dur="8s" repeatCount="indefinite"/>
  </rect></clipPath>
  <g clip-path="url(#typing)">{t(bx+40, 277, cmd, 14, TEXT)}</g>
  <rect y="263" width="8" height="18" fill="{JADE}">
    <animate attributeName="x" values="{bx+42:.0f};{bx+44+cw:.0f};{bx+44+cw:.0f};{bx+42:.0f}" keyTimes="0;.5;.93;1" dur="8s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/>
  </rect>
  {band(48, 326, W-96)}
"""
    return svg(H, body, "Kaar Joseph — Full-Stack · Cloud · IA")


# ─── Sobre mí (terminal) ───────────────────────────────────────────────────
ABOUT = [
    ("rol", "Full-Stack & Cloud Engineer"),
    ("formación", "Ing. Ciencias Computacionales — Universidad Politécnica Salesiana"),
    ("origen", "Ecuador · Pueblo Shuar"),
    ("frontend", "Next.js · React · Angular · Tailwind CSS"),
    ("móvil", "Flutter · Android"),
    ("backend", "NestJS · Node.js · Go · Django · Flask · Spring Boot"),
    ("datos", "PostgreSQL + PostGIS · Prisma · Redis · MongoDB"),
    ("cloud", "AWS · Google Cloud · DigitalOcean · Vercel · Render"),
    ("devops", "Docker · GitHub Actions · Turborepo · pnpm"),
    ("ia", "Visión por computador · NLP · cómputo paralelo con CUDA"),
    ("enfoque", "SaaS multi-tenant · apps offline-first · arquitectura modular"),
]


def about() -> str:
    H = 120 + len(ABOUT) * 27 + 40
    rows = []
    for i, (k, v) in enumerate(ABOUT):
        y = 128 + i * 27
        rows.append(t(64, y, k, 15, JADE, weight=700) + t(206, y, v, 15, TEXT))
    body = f"""
  {frame(H, glow=True)}
  <path d="M.5 44V14A13.5 13.5 0 0 1 14 .5h{W-28}A13.5 13.5 0 0 1 {W-.5} 14v30z" fill="{PANEL}"/>
  <line x1="0" y1="44" x2="{W}" y2="44" stroke="{LINE}"/>
  <circle cx="28" cy="22" r="6" fill="{LINE}"/><circle cx="48" cy="22" r="6" fill="{LINE}"/><circle cx="68" cy="22" r="6" fill="{JADE}"/>
  {t(600, 27, "kaar@shuar ~ whoami", 13, MUTED, anchor="middle")}
  {t(40, 86, "❯", 15, JADE, weight=700)}{t(64, 86, "cat perfil.yml", 15, MUTED)}
  <line x1="40" y1="{H-56}" x2="40" y2="104" stroke="{LINE}" stroke-width="2"/>
  {''.join(rows)}
  {t(40, H-24, "❯", 15, JADE, weight=700)}
  <rect x="64" y="{H-37}" width="9" height="17" fill="{JADE}"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>
  {band(W-40-30*8, H-30, 30*8, s=6, opacity=.45)}
"""
    return svg(H, body, "Sobre mí — Kaar Joseph")


# ─── Título de sección ─────────────────────────────────────────────────────
def section(num: str, title: str, hint: str) -> str:
    H = 64
    tx = 92
    end = tx + len(title) * 19.5 + 26
    hint_w = len(hint) * 7.2 + 24
    stop = W - 28 - hint_w - 18
    body = f"""
  {frame(H, rx=12, glow=False)}
  {t(28, 40, num, 16, GOLD, weight=700)}
  {t(tx, 41, title.upper(), 22, TEXT, SANS, 800, extra='letter-spacing="3"')}
  <rect x="{end:.0f}" y="31" width="{stop-end:.0f}" height="1.5" fill="url(#rule)"/>
  <rect x="{W-28-hint_w:.0f}" y="19" width="{hint_w:.0f}" height="26" rx="6" fill="{PANEL}" stroke="{LINE}"/>
  {t(W-28-hint_w/2, 36, hint, 12, MUTED, anchor="middle")}
"""
    return svg(H, body, title)


# ─── Pie ───────────────────────────────────────────────────────────────────
def footer() -> str:
    H = 150
    body = f"""
  {frame(H)}
  {band(48, 34, W-96)}
  {t(600, 86, "Explora, aprende y mejora continuamente; siempre hay algo nuevo que descubrir.", 18, TEXT, SANS, anchor="middle")}
  {t(600, 118, "gracias por pasar · nos vemos en el código", 13, JADE, anchor="middle", extra='letter-spacing="2"')}
"""
    return svg(H, body, "Gracias por visitar")


SECTIONS = {
    "about": ("01", "Sobre mí", "whoami"),
    "work": ("02", "Experiencia profesional", "producción"),
    "projects": ("03", "Proyectos e investigación", "git log"),
    "stack": ("04", "Tecnologías", "stack"),
    "metrics": ("05", "Actividad", "github"),
    "music": ("06", "Lo que suena", "spotify"),
}


def main() -> None:
    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("*.svg"):
        old.unlink()
    files = {"header.svg": header(), "about.svg": about(), "footer.svg": footer()}
    for key, args in SECTIONS.items():
        files[f"title-{key}.svg"] = section(*args)
    for name, content in files.items():
        (OUT / name).write_text(content, encoding="utf-8", newline="\n")
        print(f"✓ assets/{name}")


if __name__ == "__main__":
    main()
