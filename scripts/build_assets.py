"""Genera los gráficos SVG del perfil.

    python scripts/build_assets.py

Estética: base azul marino, matriz de puntos (dot matrix) animada y un color por
área de trabajo. Los textos están en ABOUT, PROJECTS, RESEARCH y STACK.
"""
from __future__ import annotations

import base64
import math
import re
from pathlib import Path
from urllib.request import Request, urlopen
from xml.sax.saxutils import escape

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "assets"
CACHE = HERE / "icons" / "skill"
BRAND = HERE / "icons" / "brand"

# ─── Paleta ────────────────────────────────────────────────────────────────
NAVY = "#0A192F"      # fondo
NAVY2 = "#112240"     # superficies
LINE = "#233554"      # bordes
WHITE = "#E6F1FF"
TEXT = "#CCD6F6"
SLATE = "#8892B0"
TEAL = "#64FFDA"
SKY = "#57CBFF"
AMBER = "#FFC857"
CORAL = "#FF8FA3"
VIOLET = "#A78BFA"
LIME = "#7EE787"
ORANGE = "#FFA45B"
SANS = "'Segoe UI','Inter','Helvetica Neue',Ubuntu,Arial,sans-serif"


def e(s: str) -> str:
    return escape(s, {'"': "&quot;"})


def t(x, y, s, size=15, fill=TEXT, weight=400, anchor="start", extra="") -> str:
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{SANS}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" {extra}>{e(s)}</text>')


def wrap(s: str, size: float, width: float) -> list[str]:
    per = int(width / (size * .5))
    lines, cur = [], ""
    for word in s.split():
        if cur and len(cur) + len(word) + 1 > per:
            lines.append(cur)
            cur = word
        else:
            cur = f"{cur} {word}".strip()
    return lines + ([cur] if cur else [])


def doc(w, h, body, title, defs="") -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{e(title)}"><title>{e(title)}</title><defs>'
            f'<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="60"/></filter>'
            f'{defs}</defs>{body}\n</svg>\n')


def base(w, h, rx=16, glow=None) -> str:
    g = ""
    if glow:
        g = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.6:.0f}" fill="{c}" opacity="{o}" filter="url(#soft)"/>'
                    for x, y, r, c, o in glow)
    return (f'<clipPath id="clip"><rect width="{w}" height="{h}" rx="{rx}"/></clipPath>'
            f'<g clip-path="url(#clip)"><rect width="{w}" height="{h}" fill="{NAVY}"/>{g}</g>')


def frame(w, h, rx=16) -> str:
    return f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="{rx}" fill="none" stroke="{LINE}"/>'


# ─── Íconos de línea (24×24) ───────────────────────────────────────────────
ICONS = {
    "layers": "M12 3 3 7.5l9 4.5 9-4.5L12 3zM3 12l9 4.5 9-4.5M3 16.5 12 21l9-4.5",
    "bank": "M3 9.5 12 4l9 5.5M5 10v7M9.5 10v7M14.5 10v7M19 10v7M3 20h18",
    "brain": "M9 4a3 3 0 0 0-3 3 3 3 0 0 0-2 5 3 3 0 0 0 2 5 3 3 0 0 0 3 3 3 3 0 0 0 3-3V7a3 3 0 0 0-3-3zM15 4a3 3 0 0 1 3 3 3 3 0 0 1 2 5 3 3 0 0 1-2 5 3 3 0 0 1-3 3 3 3 0 0 1-3-3",
    "bolt": "M13 2 4 14h7l-1 8 9-12h-7l1-8z",
    "qr": "M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 14h2v2h-2zM18 14h2v2M14 18h2M18 18h2v2h-2z",
    "chat": "M4 5h16v11H9l-5 4V5zM8 9h8M8 12h5",
    "cart": "M3 4h2l2.5 11h10L20 7H6.5M9 19.5a1 1 0 1 0 0 .01M17 19.5a1 1 0 1 0 0 .01",
    "robot": "M7 8h10a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2v-7a2 2 0 0 1 2-2zM12 4v4M9.5 13v.01M14.5 13v.01M9 16.5h6",
    "spark": "M12 3l2 6 6 2-6 2-2 6-2-6-6-2 6-2 2-6z",
    "eye": "M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12zM12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6z",
    "wave": "M3 12h2M7 8v8M11 5v14M15 8v8M19 10v4M21 12h0",
    "leaf": "M5 19C5 10 11 5 20 4c-1 9-6 15-15 15zM5 19l8-8",
}


def icon(name, x, y, color, size=24, stroke=1.8) -> str:
    s = size / 24
    return (f'<path d="{ICONS[name]}" transform="translate({x} {y}) scale({s})" fill="none" stroke="{color}" '
            f'stroke-width="{stroke/s:.2f}" stroke-linecap="round" stroke-linejoin="round"/>')


def icon_tile(name, x, y, color, size=46) -> str:
    return (f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="12" fill="{color}" fill-opacity=".12" '
            f'stroke="{color}" stroke-opacity=".35"/>' + icon(name, x + size / 2 - 12, y + size / 2 - 12, color))


# ─── Matriz de puntos ──────────────────────────────────────────────────────
FONTS = [Path("C:/Windows/Fonts/seguibli.ttf"), Path("C:/Windows/Fonts/ariblk.ttf"),
         Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-BoldOblique.ttf")]


def _glyph_mask(text: str, box_w: int, box_h: int):
    """Rasteriza el texto con una fuente gruesa itálica y devuelve una función
    dentro(x, y) en coordenadas de la caja box_w × box_h."""
    from PIL import Image, ImageDraw, ImageFont  # pip install pillow
    font_path = next(f for f in FONTS if f.exists())
    font = ImageFont.truetype(str(font_path), 400)
    img = Image.new("L", (1400, 700), 0)
    ImageDraw.Draw(img).text((40, 40), text, font=font, fill=255)
    img = img.crop(img.getbbox())
    img = img.resize((box_w, box_h))
    px = img.load()
    return lambda x, y: 0 <= x < box_w and 0 <= y < box_h and px[int(x), int(y)] > 140


EASE = 'calcMode="spline" keyTimes="0;1" keySplines=".16 1 .3 1"'


def reveal(content: str, delay: float, dy: float = 14, dur: float = .9, dx: float = 0) -> str:
    """Entrada suave: aparece y se desliza a su sitio una sola vez al cargar."""
    return (f'<g opacity="0" transform="translate({dx} {dy})">{content}'
            f'<animate attributeName="opacity" from="0" to="1" dur="{dur}s" begin="{delay:.2f}s" fill="freeze" {EASE}/>'
            f'<animateTransform attributeName="transform" type="translate" from="{dx} {dy}" to="0 0" dur="{dur}s" '
            f'begin="{delay:.2f}s" fill="freeze" {EASE}/></g>')


def monogram(ox, oy, box_w=430, box_h=250, step=8.5, frames=18, dur=12, start=.3) -> tuple[str, str]:
    """Monograma «KJ» en matriz de puntos. Al cargar, las columnas de puntos se
    ensamblan de izquierda a derecha; luego un vacío recorre las letras y empuja
    los puntos hacia afuera (efecto dot-matrix de Framer)."""
    inside = _glyph_mask("KJ", box_w, box_h)
    cols: dict[int, list[tuple[float, float]]] = {}
    y = 0.0
    while y <= box_h:
        x, ci = 0.0, 0
        while x <= box_w:
            if inside(x, y):
                cols.setdefault(ci, []).append((ox + x, oy + y))
            x += step
            ci += 1
        y += step
    cxm, cym = ox + box_w / 2, oy + box_h / 2
    ax, ay = box_w * .40, box_h * .30
    centers = [(cxm + ax * math.sin(2 * math.pi * f / frames), cym + ay * math.sin(4 * math.pi * f / frames))
               for f in range(frames + 1)]
    R = 58
    v = lambda a: ";".join(f"{q:.1f}" for q in a)
    ncols = max(cols) + 1 if cols else 1
    groups = []
    for ci in sorted(cols):
        out = []
        for px, py in cols[ci]:
            xs, ys, moved = [], [], False
            for cx, cy in centers:
                dx, dy = px - cx, py - cy
                d = math.hypot(dx, dy) or .01
                if d < R:
                    k = (R - d) / R
                    push = R * .6 * k * k * (3 - 2 * k)
                    xs.append(px + dx / d * push)
                    ys.append(py + dy / d * push)
                    moved = True
                else:
                    xs.append(px)
                    ys.append(py)
            if moved:
                out.append(f'<circle r="1.5"><animate attributeName="cx" values="{v(xs)}" dur="{dur}s" repeatCount="indefinite"/>'
                           f'<animate attributeName="cy" values="{v(ys)}" dur="{dur}s" repeatCount="indefinite"/></circle>')
            else:
                out.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="1.5"/>')
        groups.append(reveal("".join(out), start + ci / ncols * 1.1, dy=(-22 if ci % 2 else 22), dur=1.1))
    grad = (f'<linearGradient id="dotg" gradientUnits="userSpaceOnUse" x1="{ox}" y1="{oy}" x2="{ox + box_w}" y2="{oy + box_h}">'
            f'<stop offset="0" stop-color="{TEAL}"/><stop offset=".5" stop-color="{SKY}"/><stop offset="1" stop-color="{VIOLET}"/></linearGradient>')
    return f'<g fill="url(#dotg)">{"".join(groups)}</g>', grad


def dot_field(w, h, step=18, color=LINE, op=.55) -> str:
    return (f'<pattern id="field" width="{step}" height="{step}" patternUnits="userSpaceOnUse">'
            f'<circle cx="2" cy="2" r="1" fill="{color}"/></pattern>'
            f'<rect width="{w}" height="{h}" fill="url(#field)" opacity="{op}" clip-path="url(#clip)"/>')


def halftone(x0, y0, cols, rows, color, step=11, corner="tr", dur=4.5) -> str:
    """Esquina de semitono: puntos que crecen hacia la esquina y laten en diagonal."""
    out = []
    for i in range(cols):
        for j in range(rows):
            fx = i / (cols - 1)
            fy = j / (rows - 1)
            w = (fx if corner.endswith("r") else 1 - fx) * (1 - fy if corner.startswith("t") else fy)
            if w < .08:
                continue
            r = .5 + 2.1 * w
            begin = -((cols - i) + j) * .18
            out.append(f'<circle cx="{x0 + i*step:.1f}" cy="{y0 + j*step:.1f}" r="{r:.2f}" fill="{color}" opacity="{.15 + .55*w:.2f}">'
                       f'<animate attributeName="opacity" values="{.15+.55*w:.2f};{.05+.2*w:.2f};{.15+.55*w:.2f}" '
                       f'dur="{dur}s" begin="{begin:.2f}s" repeatCount="indefinite"/></circle>')
    return "".join(out)


# ─── Cabecera ──────────────────────────────────────────────────────────────
CHIPS = [("Full-Stack", SKY), ("Inteligencia artificial", VIOLET), ("Automatización", AMBER), ("Shuar · Ecuador", TEAL)]
TAGLINE = "Desarrollo plataformas empresariales, sistemas financieros y soluciones tecnológicas a la medida."


def chip(x, y, label, c, size=13) -> tuple[str, float]:
    w = len(label) * size * .56 + 34
    return (f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="30" rx="15" fill="{c}" fill-opacity=".1" stroke="{c}" stroke-opacity=".45"/>'
            f'<circle cx="{x+15:.0f}" cy="{y+15}" r="3.5" fill="{c}"/>' + t(x + 25, y + 20, label, size, WHITE, 500)), w


def header() -> str:
    W, H = 1200, 330
    mono, grad = monogram(712, 42, 420, 246)
    tagline = wrap(TAGLINE, 17, 600)
    chips, x = [], 64
    for i, (label, c) in enumerate(CHIPS):
        s, w = chip(x, 268, label, c)
        chips.append(reveal(s, 1.0 + i * .1, dy=10))
        x += w + 10
    body = f"""
  {base(W, H, 20, glow=[(160, 40, 320, TEAL, .10), (1000, 300, 340, VIOLET, .14), (620, 0, 260, SKY, .08)])}
  {dot_field(W, H)}
  {mono}
  {reveal(t(64, 84, "Hola, soy", 18, TEAL, 600, extra='letter-spacing=".5"'), .1)}
  {reveal(t(62, 142, "Kaar Joseph", 58, WHITE, 800, extra='letter-spacing="-1"'), .25, dy=20)}
  {reveal(t(64, 176, "Ingeniero en Ciencias Computacionales", 19, SKY, 600), .45)}
  {reveal(''.join(t(64, 212 + i*25, ln, 17, SLATE) for i, ln in enumerate(tagline)), .65)}
  {''.join(chips)}
  {frame(W, H, 20)}
"""
    return doc(W, H, body, "Kaar Joseph — Ingeniero en Ciencias Computacionales", grad)


# ─── Sobre mí ──────────────────────────────────────────────────────────────
AREAS = [
    ("layers", "Plataformas empresariales", "ERP multi-empresa, roles y facturación electrónica.", SKY),
    ("bank", "Sector financiero", "Interoperabilidad, mensajería por eventos y monitoreo.", AMBER),
    ("brain", "Inteligencia artificial", "Deep Learning, visión artificial y síntesis de voz.", VIOLET),
    ("bolt", "Automatización", "Web scraping y procesamiento de datos.", LIME),
]
FACTS = [
    ("Actualmente", "Desarrollador de Software · FSO Group", TEAL),
    ("Antes", "Corporación UNSA · ETIKOS S.A.", SKY),
    ("Idiomas", "Español · Shuar Chicham · Inglés", AMBER),
]
INTRO = ("Soy Ingeniero en Ciencias Computacionales y soy shuar. Diseño, desarrollo y despliego software "
         "de punta a punta: frontend, backend, bases de datos, nube y DevOps. También desarrollo modelos de "
         "inteligencia artificial y los llevo a problemas reales de la empresa, las finanzas y el campo.")


def about() -> str:
    W, H = 1200, 330
    intro = wrap(INTRO, 16, 520)
    parts = [base(W, H, 16, glow=[(120, 330, 260, TEAL, .08), (1100, 0, 260, SKY, .08)]),
             reveal(t(48, 66, "Tecnología con identidad propia.", 26, WHITE, 800), .1)]
    parts += [reveal(t(48, 104 + i * 25, ln, 16, SLATE), .25 + i * .07, dy=8) for i, ln in enumerate(intro)]
    y0 = 104 + len(intro) * 25 + 22
    for i, (k, v, c) in enumerate(FACTS):
        y = y0 + i * 30
        parts.append(reveal(f'<circle cx="54" cy="{y-5}" r="4.5" fill="{c}"/>' + t(70, y, k, 14, c, 700)
                            + t(175, y, v, 15, TEXT, 500), .7 + i * .1, dy=0, dx=-14))
    tx, ty, tw, th = 626, 28, 266, 130
    for i, (ic, title, desc, c) in enumerate(AREAS):
        x = tx + (i % 2) * (tw + 16)
        y = ty + (i // 2) * (th + 16)
        lines = wrap(desc, 13.5, tw - 20)
        parts.append(reveal(
            f'<rect x="{x}" y="{y}" width="{tw}" height="{th}" rx="14" fill="{NAVY2}" stroke="{LINE}"/>'
            f'<rect x="{x}" y="{y+18}" width="3" height="{th-36}" rx="1.5" fill="{c}"/>'
            + icon_tile(ic, x + 20, y + 18, c, 40)
            + t(x + 20, y + 84, title, 15.5, WHITE, 700)
            + "".join(t(x + 20, y + 105 + k * 18, ln, 13.5, SLATE) for k, ln in enumerate(lines[:2])),
            .35 + i * .12, dy=16))
    parts.append(frame(W, H))
    return doc(W, H, "".join(parts), "Sobre mí")


# ─── Títulos de sección ────────────────────────────────────────────────────
def section(title: str, color: str) -> str:
    W, H = 1200, 58
    tw = len(title) * 12.4
    x0 = 66 + tw + 22
    lw = W - 40 - x0
    dots = "".join(f'<circle cx="{26 + i*7}" cy="{22 + j*7}" r="1.9" fill="{color}" opacity="{.35 + .65*((i+j)%3==0)}">'
                   f'<animate attributeName="opacity" values=".3;1;.3" dur="2.4s" begin="{-(i+j)*.3:.1f}s" repeatCount="indefinite"/></circle>'
                   for i in range(3) for j in range(3))
    body = f"""
  {base(W, H, 14)}
  {reveal(dots, .05, dy=0)}
  {reveal(t(66, 37, title, 21, WHITE, 700), .12, dy=0, dx=-12)}
  <linearGradient id="ln" x1="0" x2="1"><stop offset="0" stop-color="{color}" stop-opacity=".7"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></linearGradient>
  <rect x="{x0:.0f}" y="28.5" width="0" height="1.2" fill="url(#ln)">
    <animate attributeName="width" from="0" to="{lw:.0f}" dur="1.4s" begin=".3s" fill="freeze" {EASE}/>
  </rect>
  {frame(W, H, 14)}
"""
    return doc(W, H, body, title)


# ─── Tarjetas de proyecto ──────────────────────────────────────────────────
ORG = {"pandora": "FSO Group", "financiero": "ETIKOS S.A.", "yusa": "Corporación UNSA",
       "ikiam": "Corporación UNSA", "volk": "Universidad Politécnica Salesiana"}


def card(key, name, kind, desc, tags, status, ic, c, w=590, h=236) -> str:
    lines = wrap(desc, 15, w - 70)[:3]
    status_svg = ""
    if status:
        cw = len(status) * 7.2 + 30
        status_svg = reveal(
            f'<rect x="{w-28-cw:.0f}" y="30" width="{cw:.0f}" height="26" rx="13" fill="{c}" fill-opacity=".12" stroke="{c}" stroke-opacity=".5"/>'
            f'<circle cx="{w-28-cw+14:.0f}" cy="43" r="3.2" fill="{c}"><animate attributeName="opacity" values="1;.3;1" dur="2s" repeatCount="indefinite"/></circle>'
            + t(w - 28 - cw + 24, 47.5, status, 12, WHITE, 600), .4, dy=0, dx=10)
    pills, x = [], 32
    for i, tag in enumerate(tags):
        pw = len(tag) * 7.1 + 22
        pills.append(reveal(
            f'<rect x="{x:.0f}" y="{h-50}" width="{pw:.0f}" height="26" rx="8" fill="{c}" fill-opacity=".06" stroke="{c}" stroke-opacity=".35"/>'
            + t(x + pw / 2, h - 32.5, tag, 12, TEXT, 600, "middle"), .55 + i * .07, dy=8))
        x += pw + 8
    org = reveal(t(w - 30, h - 32.5, ORG[key], 12.5, SLATE, 600, "end"), .8, dy=0) if key in ORG else ""
    hl = (f'<linearGradient id="hl" x1="0" x2="1"><stop offset="0" stop-color="{c}" stop-opacity="0"/>'
          f'<stop offset=".5" stop-color="{c}" stop-opacity=".9"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></linearGradient>')
    body = f"""
  {base(w, h, 16, glow=[(w, 0, 170, c, .16)])}
  <g clip-path="url(#clip)">{halftone(w - 190, 14, 18, 9, c, corner="tr")}</g>
  <rect x="40" y="0" width="{w-80}" height="1.5" fill="url(#hl)" opacity="0">
    <animate attributeName="opacity" from="0" to="1" dur="1.2s" begin=".2s" fill="freeze"/>
  </rect>
  <rect x="0" y="30" width="3" height="{h-60}" rx="1.5" fill="{c}"/>
  {reveal(icon_tile(ic, 30, 28, c, 48), .1, dy=0)}
  {reveal(t(92, 47, kind.upper(), 11.5, c, 700, extra='letter-spacing="1.6"') + t(92, 73, name, 22, WHITE, 800), .18, dy=0, dx=-10)}
  {status_svg}
  {reveal(''.join(t(32, 118 + i*22, ln, 15, "#A8B2D1") for i, ln in enumerate(lines)), .32, dy=10)}
  {''.join(pills)}
  {org}
  {frame(w, h, 16)}
"""
    return doc(w, h, body, f"{name} — {kind}", hl)


PROJECTS = [
    ("pandora", "PANDORA Soft ERP", "Plataforma empresarial", "",
     "ERP multi-empresa con aislamiento estricto de datos, control de acceso por roles y facturación electrónica bajo normativa del SRI.",
     ["Next.js", "NestJS", "Prisma", "PostgreSQL"], "layers", SKY),
    ("trazza", "TRAZZA", "Trazabilidad agrícola", "En desarrollo",
     "Trazabilidad integral del producto agrícola: cada etapa queda registrada de forma inmutable y se consulta con códigos QR.",
     ["Next.js", "NestJS", "PostgreSQL", "Flutter"], "qr", TEAL),
    ("financiero", "Mensajería financiera", "Sector financiero", "",
     "Mensajería por eventos para instituciones financieras, con pruebas de carga y estrés y monitoreo de servicios críticos.",
     ["Go", "Python", "Node.js", "TypeScript"], "bank", AMBER),
    ("conversa", "Conversa CRM", "Atención al cliente", "En desarrollo",
     "Sistema omnicanal que centraliza las conversaciones con los clientes y organiza los flujos de atención y seguimiento.",
     ["Omnicanal", "WhatsApp", "Docker"], "chat", CORAL),
    ("yusa", "Yusa", "Comercio electrónico", "",
     "Backend e-commerce para la integración digital de productores locales: lógica de negocio, usuarios e inventario.",
     ["Node.js", "TypeScript", "NestJS", "Prisma"], "cart", ORANGE),
    ("senescyt", "Automatización SENESCYT", "Automatización", "",
     "Extracción automatizada de títulos de educación superior a partir del número de cédula, con procesamiento de imágenes.",
     ["Python", "Selenium", "OpenCV"], "robot", LIME),
    ("amira", "Amira", "Inteligencia artificial", "",
     "Asistente virtual con visión artificial que analiza en tiempo real expresiones faciales y respuestas emocionales.",
     ["Python", "OpenCV", "Deep Learning"], "spark", VIOLET),
    ("emotionslens", "EmotionsLens", "Visión artificial", "",
     "Reconocimiento facial que detecta y clasifica emociones mediante modelos de inteligencia artificial.",
     ["Python", "Deep Learning", "Android"], "eye", VIOLET),
]

RESEARCH = [
    ("volk", "Texto a voz para el robot Volk", "Tesis de grado", "Investigación",
     "Módulo de conversión de texto a voz en español latinoamericano, basado en Deep Learning, para el asistente robótico Volk.",
     ["Python", "PyTorch", "Coqui TTS"], "wave", VIOLET),
    ("ikiam", "IKIAM", "I+D · Agricultura", "MVP",
     "App móvil que diagnostica enfermedades del cacao con Deep Learning, procesamiento nativo en C++ e interfaz en Flutter.",
     ["Flutter", "C++", "TensorFlow", "FastAPI"], "leaf", TEAL),
]


# ─── Tecnologías ───────────────────────────────────────────────────────────
STACK = [
    ("Lenguajes", SKY, [("ts", "TypeScript"), ("js", "JavaScript"), ("python", "Python"), ("java", "Java"),
                        ("go", "Go"), ("cpp", "C++"), ("dart", "Dart"), ("html", "HTML"), ("css", "CSS")]),
    ("Frontend y móvil", TEAL, [("nextjs", "Next.js"), ("react", "React"), ("angular", "Angular"),
                                ("tailwind", "Tailwind"), ("@framer", "Framer Motion"), ("flutter", "Flutter"),
                                ("androidstudio", "Android")]),
    ("Backend", CORAL, [("nodejs", "Node.js"), ("nestjs", "NestJS"), ("fastapi", "FastAPI"), ("django", "Django"),
                        ("flask", "Flask"), ("spring", "Spring"), ("prisma", "Prisma")]),
    ("Bases de datos", AMBER, [("postgres", "PostgreSQL"), ("mysql", "MySQL"), ("mongodb", "MongoDB"),
                               ("sqlite", "SQLite"), ("redis", "Redis"), ("supabase", "Supabase"),
                               ("firebase", "Firebase"), ("@oracle", "Oracle")]),
    ("Inteligencia artificial", VIOLET, [("tensorflow", "TensorFlow"), ("pytorch", "PyTorch"), ("opencv", "OpenCV"),
                                         ("anaconda", "Anaconda"), ("@jupyter", "Jupyter"), ("selenium", "Selenium")]),
    ("Nube y DevOps", LIME, [("aws", "AWS"), ("gcp", "Google Cloud"), ("@digitalocean", "DigitalOcean"),
                             ("vercel", "Vercel"), ("netlify", "Netlify"), ("@render", "Render"), ("docker", "Docker"),
                             ("githubactions", "Actions"), ("linux", "Linux")]),
    ("Herramientas", ORANGE, [("git", "Git"), ("github", "GitHub"), ("pnpm", "pnpm"), ("@turborepo", "Turborepo"),
                              ("vscode", "VS Code"), ("visualstudio", "Visual Studio"), ("eclipse", "Eclipse")]),
]

BRAND_COLORS = {"framer": "#0099FF", "jupyter": "#F37626", "digitalocean": "#0080FF", "render": "#FFFFFF",
                "turborepo": "#EF4444"}


def _skill_icon(key: str) -> str:
    """SVG de 256×256 con estilo skillicons (oscuro). Se cachea en scripts/icons/skill/."""
    CACHE.mkdir(parents=True, exist_ok=True)
    f = CACHE / f"{key.lstrip('@')}.svg"
    if not f.exists():
        if key == "@oracle":
            svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256"><rect width="256" height="256" rx="60" fill="#242938"/>'
                   '<rect x="40" y="88" width="176" height="80" rx="40" fill="none" stroke="#F80000" stroke-width="22"/></svg>')
        elif key.startswith("@"):
            slug = key[1:]
            path = re.search(r'<path d="([^"]+)"', (BRAND / f"{slug}.svg").read_text(encoding="utf-8")).group(1)
            svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256"><rect width="256" height="256" rx="60" fill="#242938"/>'
                   f'<path d="{path}" fill="{BRAND_COLORS[slug]}" transform="translate(56 56) scale(6)"/></svg>')
        else:
            svg = urlopen(Request(f"https://skillicons.dev/icons?i={key}&theme=dark",
                                  headers={"User-Agent": "readme-builder"}), timeout=30).read().decode()
        f.write_text(svg, encoding="utf-8")
    return "data:image/svg+xml;base64," + base64.b64encode(f.read_bytes()).decode()


def stack() -> str:
    W = 1200
    label_w, size, gap = 210, 52, 26
    row_h = 104
    H = 28 + len(STACK) * row_h + 10
    parts = [base(W, H, 16, glow=[(1100, 0, 300, SKY, .06), (100, H, 300, VIOLET, .06)])]
    for r, (cat, c, items) in enumerate(STACK):
        y = 28 + r * row_h
        if r:
            parts.append(f'<line x1="32" y1="{y-12}" x2="{W-32}" y2="{y-12}" stroke="{LINE}" stroke-dasharray="2 6"/>')
        parts.append(reveal(f'<circle cx="44" cy="{y+29}" r="5" fill="{c}"/>' + t(60, y + 34, cat, 15.5, WHITE, 700),
                            .1 + r * .08, dy=0, dx=-12))
        for i, (key, label) in enumerate(items):
            x = label_w + 20 + i * (size + gap + 22)
            parts.append(reveal(f'<image x="{x}" y="{y+4}" width="{size}" height="{size}" href="{_skill_icon(key)}"/>'
                                + t(x + size / 2, y + size + 22, label, 11.5, SLATE, 500, "middle"),
                                .15 + r * .08 + i * .045, dy=12, dur=.7))
    parts.append(frame(W, H))
    return doc(W, H, "".join(parts), "Tecnologías")


# ─── Pie ───────────────────────────────────────────────────────────────────
def footer() -> str:
    W, H = 1200, 150
    dots = []
    for i in range(0, 100):
        x = 30 + i * 11.4
        for j in range(5):
            y = 22 + j * 11
            dots.append(f'<circle cx="{x:.1f}" cy="{y}" r="1.6" fill="{[TEAL, SKY, VIOLET][j % 3]}" opacity=".1">'
                        f'<animate attributeName="opacity" values=".08;.75;.08" dur="3.6s" begin="{-(i*.06 + j*.12):.2f}s" repeatCount="indefinite"/></circle>')
    body = f"""
  {base(W, H, 16, glow=[(600, 150, 360, SKY, .10)])}
  {''.join(dots)}
  {reveal(t(600, 106, "Explora, aprende y mejora continuamente.", 21, WHITE, 700, "middle"), .2)}
  {reveal(t(600, 132, "Gracias por visitar mi perfil", 14, SLATE, 400, "middle"), .4)}
  {frame(W, H)}
"""
    return doc(W, H, body, "Gracias por visitar")


SECTIONS = {
    "about": ("Sobre mí", TEAL),
    "projects": ("Proyectos destacados", SKY),
    "research": ("Investigación", VIOLET),
    "stack": ("Tecnologías", AMBER),
    "activity": ("Actividad en GitHub", LIME),
    "music": ("Lo que me acompaña al programar", CORAL),
}


def main() -> None:
    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("*.svg"):
        old.unlink()
    files = {"header.svg": header(), "about.svg": about(), "stack.svg": stack(), "footer.svg": footer()}
    for key, (title, color) in SECTIONS.items():
        files[f"title-{key}.svg"] = section(title, color)
    for key, name, kind, status, desc, tags, ic, c in PROJECTS + RESEARCH:
        files[f"card-{key}.svg"] = card(key, name, kind, desc, tags, status, ic, c)
    for name, content in files.items():
        (OUT / name).write_text(content, encoding="utf-8", newline="\n")
        print(f"✓ assets/{name}  ({len(content)//1024} KB)")


if __name__ == "__main__":
    main()
