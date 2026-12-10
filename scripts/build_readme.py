"""Genera README.md a partir de los gráficos de assets/ y de las listas de abajo.

    python scripts/build_assets.py; python scripts/build_readme.py

Las insignias usan el logo oficial y el color de cada marca. AWS y LinkedIn ya no
están en el catálogo de shields.io: sus logos están en scripts/icons/.
"""
from __future__ import annotations

import base64
import re
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent.parent
ICONS = Path(__file__).resolve().parent / "icons"
USER = "KaarJoseph"
NAVY = "0C1326"


def _icon(file: str | None = None, path: str | None = None, fill: str = "white") -> str:
    """Logo propio como data URI (relleno blanco) para shields.io."""
    if file:
        svg = (ICONS / file).read_text(encoding="utf-8")
        path = re.search(r'<path d="([^"]+)"', svg).group(1)
    svg = f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'><path fill='{fill}' d='{path}'/></svg>"
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()


GLOBE = ("M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm6.9 6h-2.9a15.7 15.7 0 0 0-1.4-3.6A8 8 0 0 1 18.9 8zM12 4c.8 1.2 1.5 2.5 "
         "1.9 4h-3.8c.4-1.5 1.1-2.8 1.9-4zM4.3 14a8.2 8.2 0 0 1 0-4h3.4a16.5 16.5 0 0 0 0 4zm.8 2h2.9c.3 1.3.8 2.5 1.4 "
         "3.6A8 8 0 0 1 5.1 16zM8 8H5.1a8 8 0 0 1 4.3-3.6C8.8 5.5 8.3 6.7 8 8zm4 12c-.8-1.2-1.5-2.5-1.9-4h3.8c-.4 "
         "1.5-1.1 2.8-1.9 4zm2.3-6H9.7a14.7 14.7 0 0 1 0-4h4.6a14.7 14.7 0 0 1 0 4zm.3 5.6c.6-1.1 1.1-2.3 1.4-3.6h2.9a8 "
         "8 0 0 1-4.3 3.6zm1.7-5.6a16.5 16.5 0 0 0 0-4h3.4a8.2 8.2 0 0 1 0 4z")
CUSTOM = {"aws": _icon("amazonaws.svg"), "linkedin": _icon("linkedin.svg"), "web": _icon(path=GLOBE)}


def _label(s: str) -> str:
    return quote(s.replace("-", "--").replace("_", "__"), safe="")


def badge(label: str, color: str, logo: str | None, logo_color: str = "white", style: str = "flat-square") -> str:
    url = f"https://img.shields.io/badge/{_label(label)}-{color}?style={style}"
    if logo in CUSTOM:
        # La URL con el logo embebido es demasiado larga para el proxy de imágenes de
        # GitHub: se descarga la insignia una vez y se sirve desde el propio repo.
        url += f"&logo={quote(CUSTOM[logo], safe='')}"
        local = ROOT / "assets" / "badges" / f"{logo}-{style}.svg"
        local.parent.mkdir(parents=True, exist_ok=True)
        local.write_bytes(urlopen(Request(url, headers={"User-Agent": "readme-builder"}), timeout=30).read())
        url = f"./assets/badges/{local.name}"
    elif logo:
        url += f"&logo={logo}&logoColor={logo_color}"
    return f'<img src="{url}" alt="{label}"/>'


# ─── Redes ─────────────────────────────────────────────────────────────────
SOCIAL = [
    ("Portafolio", "web", "https://kaarjoseph.netlify.app/"),
    ("LinkedIn", "linkedin", "https://www.linkedin.com/in/kaar-joseph-5612481a2/"),
    ("GitHub", "github", f"https://github.com/{USER}"),
    ("Instagram", "instagram", f"https://www.instagram.com/{USER}/"),
    ("Facebook", "facebook", f"https://www.facebook.com/{USER}"),
]

# ─── Tecnologías: (nombre, color de marca, logo, color del logo) ───────────
STACK = [
    ("Lenguajes", [
        ("TypeScript", "3178C6", "typescript", "white"), ("JavaScript", "F7DF1E", "javascript", "black"),
        ("Python", "3776AB", "python", "white"), ("Java", "ED8B00", "openjdk", "white"),
        ("Go", "00ADD8", "go", "white"), ("C++", "00599C", "cplusplus", "white"), ("Dart", "0175C2", "dart", "white")]),
    ("Frontend y móvil", [
        ("Next.js", "000000", "nextdotjs", "white"), ("React", "20232A", "react", "61DAFB"),
        ("Tailwind CSS", "06B6D4", "tailwindcss", "white"), ("Framer Motion", "0055FF", "framer", "white"),
        ("Flutter", "02569B", "flutter", "white"), ("Android", "34A853", "android", "white")]),
    ("Backend y datos", [
        ("Node.js", "339933", "nodedotjs", "white"), ("NestJS", "E0234E", "nestjs", "white"),
        ("FastAPI", "009688", "fastapi", "white"), ("Prisma", "2D3748", "prisma", "white"),
        ("PostgreSQL", "4169E1", "postgresql", "white"), ("Supabase", "3FCF8E", "supabase", "white")]),
    ("Inteligencia artificial", [
        ("TensorFlow", "FF6F00", "tensorflow", "white"), ("PyTorch", "EE4C2C", "pytorch", "white"),
        ("OpenCV", "5C3EE8", "opencv", "white"), ("Jupyter", "F37626", "jupyter", "white")]),
    ("Automatización", [
        ("Selenium", "43B02A", "selenium", "white"), ("Beautiful Soup", "3776AB", "python", "white")]),
    ("Nube y DevOps", [
        ("AWS", "232F3E", "aws", None), ("Google Cloud", "4285F4", "googlecloud", "white"),
        ("DigitalOcean", "0080FF", "digitalocean", "white"), ("Vercel", "000000", "vercel", "white"),
        ("Docker", "2496ED", "docker", "white"), ("GitHub Actions", "2088FF", "githubactions", "white"),
        ("Git", "F05032", "git", "white")]),
]

PROJECT_CARDS = ["pandora", "trazza", "financiero", "conversa", "yusa", "senescyt", "amira", "emotionslens"]
RESEARCH_CARDS = ["volk", "ikiam"]


def pairs(keys: list[str]) -> str:
    rows = []
    for i in range(0, len(keys), 2):
        rows.append(" ".join(f'<img src="./assets/card-{k}.svg" width="49%" alt="{k}"/>' for k in keys[i:i + 2]))
    return "\n<br/>\n".join(rows)


def stack_table() -> str:
    rows = []
    for cat, items in STACK:
        b = " ".join(badge(n, c, l, lc or "white") for n, c, l, lc in items)
        rows.append(f'<tr>\n<td width="190"><b>{cat}</b></td>\n<td>{b}</td>\n</tr>')
    return '<table>\n' + "\n".join(rows) + "\n</table>"


def main() -> None:
    social = " ".join(f'<a href="{h}">{badge(n, NAVY, l, style="for-the-badge")}</a>' for n, l, h in SOCIAL)
    snake = f"https://raw.githubusercontent.com/{USER}/{USER}/output"
    md = f"""<div align="center">

<img src="./assets/header.svg" width="100%" alt="Kaar Joseph — Ingeniero en Ciencias Computacionales"/>

<br/><br/>

{social}

</div>

<br/>

<img src="./assets/title-about.svg" width="100%" alt="Sobre mí"/>

Soy **Ingeniero en Ciencias Computacionales** por la Universidad Politécnica Salesiana y profesional del pueblo **Shuar**. Diseño y construyo software de punta a punta: plataformas empresariales, sistemas para el sector financiero y aplicaciones con **inteligencia artificial**. Me motiva resolver problemas complejos con tecnología que tenga impacto real en las personas y en las comunidades.

- **Plataformas empresariales** — arquitectura multi-empresa, control de acceso por roles y facturación electrónica.
- **Sector financiero** — interoperabilidad bancaria, mensajería por eventos, pruebas de carga y monitoreo de servicios críticos.
- **Inteligencia artificial** — Deep Learning, visión artificial y síntesis de voz, también en dispositivos móviles.
- **Automatización** — web scraping y procesamiento de datos para eliminar trabajo manual.

Hoy trabajo como **Desarrollador de Software en FSO Group**. Antes fui Programador Full Stack en la **Corporación UNSA** y Desarrollador de Software en **ETIKOS**. Hablo **español** y **shuar chicham** como lenguas nativas, e **inglés** a nivel intermedio.

<br/>

<img src="./assets/title-projects.svg" width="100%" alt="Proyectos destacados"/>

<div align="center">

{pairs(PROJECT_CARDS)}

</div>

<br/>

<img src="./assets/title-research.svg" width="100%" alt="Investigación"/>

<div align="center">

{pairs(RESEARCH_CARDS)}

</div>

<br/>

<img src="./assets/title-stack.svg" width="100%" alt="Tecnologías"/>

{stack_table()}

<br/>

<img src="./assets/title-activity.svg" width="100%" alt="Actividad en GitHub"/>

<div align="center">

<img src="https://streak-stats.demolab.com/?user={USER}&hide_border=true&background=070B18&ring=4C8DFF&fire=38BDF8&currStreakNum=EAF0FF&currStreakLabel=4C8DFF&sideNums=EAF0FF&sideLabels=9AA6C4&dates=5D6A8C&stroke=1B2643&locale=es" width="720" alt="Racha de contribuciones"/>

<img src="./profile-3d-contrib/profile-night-view.svg" width="100%" alt="Contribuciones en 3D"/>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="{snake}/github-contribution-grid-snake-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="{snake}/github-contribution-grid-snake.svg">
  <img alt="Contribuciones" src="{snake}/github-contribution-grid-snake-dark.svg" width="100%">
</picture>

</div>

<br/>

<img src="./assets/title-music.svg" width="100%" alt="Lo que me acompaña al programar"/>

<div align="center">
  <a href="https://open.spotify.com/user/22uk6twzqkczc4hvfa3rorf6q"><img src="spotifyVF.gif" width="120" alt="Spotify"/></a>
  <br/>
  <a href="https://open.spotify.com/user/22uk6twzqkczc4hvfa3rorf6q">{badge("Spotify", "1DB954", "spotify", style="for-the-badge")}</a>
</div>

<br/>

<img src="./assets/footer.svg" width="100%" alt="Gracias por visitar"/>
"""
    (ROOT / "README.md").write_text(md, encoding="utf-8", newline="\n")
    print("✓ README.md")


if __name__ == "__main__":
    main()
