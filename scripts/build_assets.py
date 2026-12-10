"""Genera los gráficos SVG del perfil: cabecera con partículas, títulos de sección,
tarjetas de proyecto y pie.

    python scripts/build_assets.py

Toda la estética sale de los tokens de abajo. Los textos de las tarjetas están en
PROJECTS y RESEARCH.
"""
from __future__ import annotations

import math
import random
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"

# ─── Paleta ────────────────────────────────────────────────────────────────
BG = "#070B18"
PANEL = "#0C1326"
LINE = "#1B2643"
TEXT = "#EAF0FF"
MUTED = "#9AA6C4"
DIM = "#5D6A8C"
SKY = "#38BDF8"
BLUE = "#4C8DFF"
VIOLET = "#8B7CFF"
SANS = "'Segoe UI','Inter','Helvetica Neue',Ubuntu,Arial,sans-serif"


def e(s: str) -> str:
    return escape(s, {'"': "&quot;"})


def t(x, y, s, size=15, fill=TEXT, weight=400, anchor="start", extra="") -> str:
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{SANS}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" {extra}>{e(s)}</text>')


def defs(extra: str = "") -> str:
    return f"""<defs>
    <linearGradient id="brand" x1="0" x2="1" spreadMethod="reflect">
      <stop offset="0" stop-color="{SKY}"/><stop offset=".5" stop-color="{BLUE}"/><stop offset="1" stop-color="{VIOLET}"/>
      <animateTransform attributeName="gradientTransform" type="translate" values="-.6 0;.6 0;-.6 0" dur="12s" repeatCount="indefinite"/>
    </linearGradient>
    <linearGradient id="fadeLine" x1="0" x2="1">
      <stop offset="0" stop-color="{BLUE}" stop-opacity=".9"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/>
    </linearGradient>
    <filter id="aurora" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="55"/></filter>
    <filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.5" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
    {extra}
  </defs>"""


def doc(w: int, h: int, body: str, title: str, extra_defs: str = "") -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{e(title)}"><title>{e(title)}</title>{defs(extra_defs)}{body}\n</svg>\n')


def panel(w: int, h: int, rx: int = 18) -> str:
    return (f'<clipPath id="clip"><rect width="{w}" height="{h}" rx="{rx}"/></clipPath>'
            f'<rect width="{w}" height="{h}" rx="{rx}" fill="{BG}"/>')


def aurora(w: int, h: int, scale: float = 1.0) -> str:
    """Manchas de luz difusas que se desplazan lentamente (efecto «aurora»)."""
    blobs = [
        (w * .18, h * .15, 260, BLUE, .55, "0 0;60 30;0 0", 18),
        (w * .82, h * .25, 240, VIOLET, .45, "0 0;-50 40;0 0", 22),
        (w * .55, h * 1.05, 280, SKY, .30, "0 0;40 -30;0 0", 20),
    ]
    out = []
    for cx, cy, r, c, op, vals, dur in blobs:
        out.append(f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{r*scale:.0f}" ry="{r*scale*.55:.0f}" fill="{c}" '
                   f'opacity="{op}" filter="url(#aurora)"><animateTransform attributeName="transform" type="translate" '
                   f'values="{vals}" dur="{dur}s" repeatCount="indefinite"/></ellipse>')
    return f'<g clip-path="url(#clip)">{"".join(out)}</g>'


def particles(w: int, h: int, n: int, seed: int, link: float = 125, avoid=None) -> str:
    """Red de partículas a la deriva unidas por líneas finas (estilo Gemini / Framer Motion)."""
    rnd = random.Random(seed)
    dur = 24
    pts = []
    while len(pts) < n:
        x, y = rnd.uniform(16, w - 16), rnd.uniform(16, h - 16)
        if avoid and avoid[0] < x < avoid[2] and avoid[1] < y < avoid[3] and rnd.random() < .75:
            continue
        ang = rnd.uniform(0, math.tau)
        amp = rnd.uniform(18, 42)
        dx, dy = math.cos(ang) * amp, math.sin(ang) * amp
        xs = [x, x + dx, x + dx * .3 - dy * .5, x]
        ys = [y, y + dy, y + dy * .3 + dx * .5, y]
        pts.append((xs, ys, -rnd.uniform(0, dur), rnd.uniform(.9, 2.3), rnd.choice([SKY, BLUE, VIOLET, TEXT]),
                    rnd.uniform(.35, .95)))

    def vals(a):
        return ";".join(f"{v:.1f}" for v in a)

    spline = 'calcMode="spline" keyTimes="0;.33;.66;1" keySplines=".45 0 .55 1;.45 0 .55 1;.45 0 .55 1"'
    lines, dots = [], []
    for i in range(n):
        for j in range(i + 1, n):
            xi, yi, bi = pts[i][0][0], pts[i][1][0], pts[i][2]
            xj, yj, bj = pts[j][0][0], pts[j][1][0], pts[j][2]
            d = math.hypot(xi - xj, yi - yj)
            if d < link:
                op = .28 * (1 - d / link) + .04
                lines.append(
                    f'<line stroke="{SKY}" stroke-width=".7" opacity="{op:.2f}">'
                    f'<animate attributeName="x1" values="{vals(pts[i][0])}" dur="{dur}s" begin="{bi:.1f}s" repeatCount="indefinite" {spline}/>'
                    f'<animate attributeName="y1" values="{vals(pts[i][1])}" dur="{dur}s" begin="{bi:.1f}s" repeatCount="indefinite" {spline}/>'
                    f'<animate attributeName="x2" values="{vals(pts[j][0])}" dur="{dur}s" begin="{bj:.1f}s" repeatCount="indefinite" {spline}/>'
                    f'<animate attributeName="y2" values="{vals(pts[j][1])}" dur="{dur}s" begin="{bj:.1f}s" repeatCount="indefinite" {spline}/>'
                    f'</line>')
    for xs, ys, b, r, c, op in pts:
        tw = 2.5 + (abs(b) % 3)
        dots.append(
            f'<circle r="{r:.1f}" fill="{c}" opacity="{op:.2f}">'
            f'<animate attributeName="cx" values="{vals(xs)}" dur="{dur}s" begin="{b:.1f}s" repeatCount="indefinite" {spline}/>'
            f'<animate attributeName="cy" values="{vals(ys)}" dur="{dur}s" begin="{b:.1f}s" repeatCount="indefinite" {spline}/>'
            f'<animate attributeName="opacity" values="{op:.2f};{op*.3:.2f};{op:.2f}" dur="{tw:.1f}s" repeatCount="indefinite"/>'
            f'</circle>')
    return f'<g clip-path="url(#clip)">{"".join(lines)}{"".join(dots)}</g>'


def border(w: int, h: int, rx: int = 18, op: float = .55) -> str:
    return (f'<rect x=".75" y=".75" width="{w-1.5}" height="{h-1.5}" rx="{rx}" fill="none" stroke="{LINE}" stroke-width="1.5"/>'
            f'<rect x=".75" y=".75" width="{w-1.5}" height="{h-1.5}" rx="{rx}" fill="none" stroke="url(#brand)" '
            f'stroke-width="1.5" opacity="{op}"/>')


# ─── Cabecera ──────────────────────────────────────────────────────────────
def header() -> str:
    W, H = 1200, 400
    vignette = (f'<radialGradient id="vig" cx="50%" cy="50%" r="50%">'
                f'<stop offset="0" stop-color="{BG}" stop-opacity=".85"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></radialGradient>')
    role = "INGENIERO EN CIENCIAS COMPUTACIONALES"
    rw = len(role) * 8.6 + 40
    body = f"""
  {panel(W, H, 22)}
  {aurora(W, H)}
  {particles(W, H, 56, seed=11, link=115, avoid=(300, 90, 900, 320))}
  <ellipse cx="600" cy="205" rx="430" ry="150" fill="url(#vig)"/>
  <rect x="{600-rw/2:.0f}" y="92" width="{rw:.0f}" height="32" rx="16" fill="{PANEL}" fill-opacity=".85" stroke="{LINE}"/>
  <circle cx="{600-rw/2+18:.0f}" cy="108" r="4" fill="{SKY}"><animate attributeName="opacity" values="1;.3;1" dur="2.4s" repeatCount="indefinite"/></circle>
  {t(600 + 8, 113, role, 13, MUTED, 600, "middle", 'letter-spacing="2.5"')}
  <text x="600" y="214" font-family="{SANS}" font-size="86" font-weight="800" text-anchor="middle" letter-spacing="-1" fill="url(#brand)">Kaar Joseph</text>
  {t(600, 258, "Desarrollo full-stack  ·  Inteligencia artificial  ·  Automatización", 21, TEXT, 500, "middle")}
  {t(600, 296, "Profesional Shuar  ·  Ecuador", 16, MUTED, 400, "middle", 'letter-spacing=".5"')}
  {border(W, H, 22, .5)}
"""
    return doc(W, H, body, "Kaar Joseph — Ingeniero en Ciencias Computacionales", vignette)


# ─── Títulos de sección ────────────────────────────────────────────────────
def section(title: str) -> str:
    W, H = 1200, 58
    tw = len(title) * 13.6
    x0 = 56 + tw + 22
    body = f"""
  {panel(W, H, 14)}
  <rect x="24" y="19" width="4" height="20" rx="2" fill="url(#brand)"/>
  {t(42, 37, title, 22, TEXT, 700)}
  <rect x="{x0:.0f}" y="28.5" width="{W-40-x0:.0f}" height="1.2" fill="url(#fadeLine)"/>
  <circle cy="29" r="2.6" fill="{SKY}" filter="url(#glow)">
    <animate attributeName="cx" values="{x0:.0f};{W-60};{x0:.0f}" dur="7s" repeatCount="indefinite" calcMode="spline" keyTimes="0;.5;1" keySplines=".45 0 .55 1;.45 0 .55 1"/>
  </circle>
  <rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="14" fill="none" stroke="{LINE}"/>
"""
    return doc(W, H, body, title)


# ─── Tarjetas ──────────────────────────────────────────────────────────────
def wrap(s: str, size: float, width: float) -> list[str]:
    per = int(width / (size * .52))
    lines, cur = [], ""
    for word in s.split():
        if len(cur) + len(word) + 1 > per:
            lines.append(cur)
            cur = word
        else:
            cur = f"{cur} {word}".strip()
    return lines + [cur] if cur else lines


def card(name: str, kind: str, desc: str, tags: list[str], status: str = "", w: int = 590, h: int = 236,
         seed: int = 1) -> str:
    lines = wrap(desc, 15, w - 64)[:4]
    chip = ""
    if status:
        cw = len(status) * 7.4 + 30
        chip = (f'<rect x="{w-28-cw:.0f}" y="24" width="{cw:.0f}" height="26" rx="13" fill="{BLUE}" fill-opacity=".14" stroke="{BLUE}" stroke-opacity=".5"/>'
                f'<circle cx="{w-28-cw+14:.0f}" cy="37" r="3.2" fill="{SKY}"><animate attributeName="opacity" values="1;.3;1" dur="2s" repeatCount="indefinite"/></circle>'
                + t(w - 28 - cw + 24, 41.5, status, 12, TEXT, 600))
    pills, x = [], 32
    for tag in tags:
        pw = len(tag) * 7.3 + 22
        pills.append(f'<rect x="{x:.0f}" y="{h-50}" width="{pw:.0f}" height="26" rx="7" fill="{PANEL}" stroke="{LINE}"/>'
                     + t(x + pw / 2, h - 32.5, tag, 12.5, MUTED, 600, "middle"))
        x += pw + 8
    body = f"""
  {panel(w, h)}
  <g clip-path="url(#clip)">
    <ellipse cx="{w*.95:.0f}" cy="0" rx="190" ry="110" fill="{BLUE}" opacity=".35" filter="url(#aurora)"/>
    <ellipse cx="0" cy="{h:.0f}" rx="150" ry="90" fill="{VIOLET}" opacity=".22" filter="url(#aurora)"/>
  </g>
  {particles(w, h, 12, seed=seed, link=95, avoid=(0, 50, w * .8, h - 56))}
  {t(32, 42, kind.upper(), 12, SKY, 700, extra='letter-spacing="2"')}
  {chip}
  {t(32, 84, name, 27, TEXT, 800)}
  {''.join(t(32, 116 + i * 22, ln, 15, '#B9C4DE') for i, ln in enumerate(lines))}
  {''.join(pills)}
  {border(w, h, 18, .4)}
"""
    return doc(w, h, body, f"{name} — {kind}")


PROJECTS = [
    ("pandora", "PANDORA Soft ERP", "Gestión empresarial", "",
     "ERP multi-empresa con aislamiento estricto de datos, control de acceso por roles (RBAC) y facturación electrónica bajo normativa del SRI. Liderazgo técnico desde su concepción.",
     ["Next.js", "NestJS", "Prisma", "PostgreSQL"]),
    ("trazza", "TRAZZA", "Trazabilidad agrícola", "En desarrollo",
     "Plataforma para la trazabilidad integral del producto agrícola: cada etapa del ciclo queda registrada de forma inmutable y se consulta mediante códigos QR.",
     ["Next.js", "NestJS", "PostgreSQL", "Flutter"]),
    ("financiero", "Mensajería financiera", "Interoperabilidad bancaria", "",
     "Sistema de mensajería basado en eventos para notificaciones de instituciones financieras, con pruebas de carga y estrés y monitoreo en tiempo real de servicios críticos.",
     ["Go", "Python", "Node.js", "TypeScript"]),
    ("conversa", "Conversa CRM", "Relación con clientes", "En desarrollo",
     "Sistema omnicanal para centralizar las conversaciones con los clientes y organizar los flujos de atención y seguimiento en un solo lugar.",
     ["Omnicanal", "WhatsApp", "Docker"]),
    ("yusa", "Yusa", "Comercio electrónico", "",
     "Backend de una plataforma e-commerce para la integración digital de productores locales: lógica de negocio, flujos de usuario e inventario.",
     ["Node.js", "TypeScript", "NestJS", "Prisma"]),
    ("senescyt", "Automatización SENESCYT", "Web scraping", "",
     "Extracción automatizada de títulos de educación superior (institutos y universidades) a partir del número de cédula, con procesamiento de imágenes.",
     ["Python", "Selenium", "OpenCV"]),
    ("amira", "Amira", "Inteligencia artificial", "",
     "Asistente virtual con visión artificial que analiza en tiempo real las expresiones faciales y las respuestas emocionales del usuario.",
     ["Python", "OpenCV", "Deep Learning"]),
    ("emotionslens", "EmotionsLens", "Visión artificial", "",
     "Sistema de reconocimiento facial que detecta y clasifica emociones mediante modelos de inteligencia artificial.",
     ["Python", "Deep Learning", "Android"]),
]

RESEARCH = [
    ("volk", "Texto a voz para el robot Volk", "Tesis de grado", "Investigación",
     "Módulo de conversión de texto a voz (TTS) en español latinoamericano, basado en Deep Learning, para el asistente robótico Volk.",
     ["Python", "PyTorch", "Coqui TTS"]),
    ("ikiam", "IKIAM", "I+D · Agricultura", "MVP",
     "Aplicación móvil que diagnostica enfermedades del cacao: modelos de Deep Learning, procesamiento nativo en C++ e interfaz en Flutter.",
     ["Flutter", "C++", "TensorFlow", "FastAPI"]),
]


# ─── Pie ───────────────────────────────────────────────────────────────────
def footer() -> str:
    W, H = 1200, 170
    body = f"""
  {panel(W, H, 22)}
  {aurora(W, H, .7)}
  {particles(W, H, 34, seed=5, avoid=(250, 40, 950, 140))}
  {t(600, 82, "Explora, aprende y mejora continuamente.", 24, TEXT, 700, "middle")}
  {t(600, 116, "Gracias por visitar mi perfil", 15, MUTED, 400, "middle", 'letter-spacing=".5"')}
  {border(W, H, 22, .5)}
"""
    return doc(W, H, body, "Gracias por visitar")


SECTIONS = {
    "about": "Sobre mí",
    "projects": "Proyectos destacados",
    "research": "Investigación",
    "stack": "Tecnologías",
    "activity": "Actividad en GitHub",
    "music": "Lo que me acompaña al programar",
}


def main() -> None:
    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("*.svg"):
        old.unlink()
    files = {"header.svg": header(), "footer.svg": footer()}
    for key, title in SECTIONS.items():
        files[f"title-{key}.svg"] = section(title)
    for i, (key, name, kind, status, desc, tags) in enumerate(PROJECTS + RESEARCH):
        files[f"card-{key}.svg"] = card(name, kind, desc, tags, status, seed=100 + i)
    for name, content in files.items():
        (OUT / name).write_text(content, encoding="utf-8", newline="\n")
        print(f"✓ assets/{name}")


if __name__ == "__main__":
    main()
