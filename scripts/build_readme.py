"""Genera README.md con insignias pequeñas y coherentes (mismo fondo, logo en jade).

    python scripts/build_readme.py

Edita las listas de abajo (redes, proyectos, tecnologías) y vuelve a ejecutarlo.
"""
from __future__ import annotations

import base64
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
INK, JADE = "0E1512", "3DDC97"
USER = "KaarJoseph"

# Íconos propios para lo que no está en simple-icons (mismo color jade).
_CLOUD = ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'><path fill='#3DDC97' "
          "d='M6.5 19a4.5 4.5 0 0 1-.4-8.98A6 6 0 0 1 17.7 8.6 5.2 5.2 0 0 1 17.5 19z'/></svg>")
_DB = ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'><path fill='#3DDC97' "
       "d='M12 2C7.6 2 4 3.3 4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5c0-1.7-3.6-3-8-3zm0 2c3.9 0 6 1.1 6 1s-2.1 1-6 1-6-.9-6-1 2.1-1 6-1z'/></svg>")
_CASE = ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'><path fill='#3DDC97' "
         "d='M9 3h6a2 2 0 0 1 2 2v2h3a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V9a2 2 0 0 1 2-2h3V5a2 2 0 0 1 2-2zm0 4h6V5H9z'/></svg>")
CUSTOM = {k: "data:image/svg+xml;base64," + base64.b64encode(v.encode()).decode() for k, v in
          {"aws": _CLOUD, "db": _DB, "work": _CASE}.items()}


def _label(s: str) -> str:
    return quote(s.replace("-", "--").replace("_", "__"), safe="")


def badge(label: str, logo: str, size: str = "flat-square") -> str:
    lg = quote(CUSTOM[logo], safe="") if logo in CUSTOM else logo
    color = "" if logo in CUSTOM else f"&logoColor={JADE}"
    url = f"https://img.shields.io/badge/{_label(label)}-{INK}?style={size}&logo={lg}{color}"
    return f'<img src="{url}" alt="{label}"/>'


def link_badge(label: str, logo: str, href: str) -> str:
    return f'<a href="{href}">{badge(label, logo, "for-the-badge")}</a>'


# ─── Redes (@KaarJoseph) ───────────────────────────────────────────────────
SOCIAL = [
    ("Portafolio", "netlify", "https://kaarjoseph.netlify.app/"),
    ("GitHub @KaarJoseph", "github", f"https://github.com/{USER}"),
    ("LinkedIn", "work", "https://www.linkedin.com/in/kaar-joseph-5612481a2/"),
    ("Instagram @KaarJoseph", "instagram", f"https://www.instagram.com/{USER}/"),
    ("Facebook @KaarJoseph", "facebook", f"https://www.facebook.com/{USER}"),
]

# ─── Proyectos: (nombre, enlace o None, contexto, descripción, [(insignia, logo)]) ─
WORK = [
    ("TRAZZA", None, "NANTAR TECH · AgriTech SaaS",
     "Trazabilidad agrícola de origen (cacao, café y guayusa) lista para EUDR: panel web, PWA sin conexión y app móvil sobre datos geoespaciales.",
     [("Next.js", "nextdotjs"), ("NestJS", "nestjs"), ("Flutter", "flutter"), ("PostGIS", "postgresql"), ("DigitalOcean", "digitalocean")]),
    ("PANDORA ERP", f"https://github.com/{USER}/PANDORA-FRONTEND-ARCHITECTURE", "FSO · ERP en la nube",
     "ERP multi-tenant con facturación electrónica del SRI, inventario, caja y contabilidad; arquitectura frontend modular por capas.",
     [("Next.js", "nextdotjs"), ("NestJS", "nestjs"), ("Prisma", "prisma"), ("Redis", "redis"), ("Vercel", "vercel")]),
    ("CONVERSA", None, "NANTAR TECH · Atención al cliente",
     "Centro de atención omnicanal con WhatsApp: despliegue e integración de Chatwoot con Evolution API en contenedores.",
     [("Docker", "docker"), ("WhatsApp", "whatsapp"), ("PostgreSQL", "postgresql")]),
    ("Mensajería distribuida", None, "Pasantías · Backend",
     "Intermediario en Go que recibe solicitudes REST y las deriva a un sistema de mensajería, incluso bajo alta demanda.",
     [("Go", "go"), ("REST", "swagger")]),
    ("Pruebas de carga", None, "Pasantías · Rendimiento",
     "Simulación de usuarios reales con Locust para medir el comportamiento del sistema en distintos niveles de demanda.",
     [("Python", "python"), ("Locust", "locust")]),
    ("BioShuar", f"https://github.com/{USER}/BioShuarSites", "Corporación UNSA",
     "Sitios, gestión segura de usuarios y enlaces para BioShuar, emprendimiento de la nacionalidad Shuar.",
     [("TypeScript", "typescript"), ("Angular", "angular"), ("Python", "python")]),
]

PROJECTS = [
    ("Amira", f"https://github.com/{USER}/Amira-Conectando-con-tu-bienestar", "IA · Bienestar",
     "Asistente emocional inteligente que conversa con el usuario y acompaña su bienestar.",
     [("Python", "python"), ("TypeScript", "typescript"), ("Jupyter", "jupyter")]),
    ("InsightFlow", f"https://github.com/{USER}/InsightFlow", "IA · NLP",
     "Extrae comentarios de YouTube, TikTok y blogs para medir la aceptación de la IA con análisis de sentimiento.",
     [("Python", "python"), ("Jupyter", "jupyter")]),
    ("Imágenes en GPU", f"https://github.com/{USER}/ProcesamientoImagenesPyCuda", "Cómputo paralelo",
     "Filtros de convolución en paralelo sobre GPU con PyCUDA, con app móvil FilterApp.",
     [("CUDA", "nvidia"), ("Flask", "flask"), ("Python", "python")]),
    ("Detección MobileNetV3", f"https://github.com/{USER}/Object_Detection_MobileNetV3_OpenCV", "Visión por computador",
     "Detección de objetos en tiempo real con MobileNetV3, optimizada en C++.",
     [("C++", "cplusplus"), ("OpenCV", "opencv")]),
    ("AppDetector", f"https://github.com/{USER}/AppDetector", "Visión · Android",
     "Detección de facciones del rostro en Android con C++ nativo, OpenCV y Haar Cascade.",
     [("Java", "openjdk"), ("C++", "cplusplus"), ("OpenCV", "opencv")]),
    ("Microservicios de cursos", f"https://github.com/{USER}/microservices-courses-back", "Arquitectura",
     "Registro de cursos y estudiantes con arquitectura de microservicios en Java y frontend en Angular.",
     [("Java", "openjdk"), ("Angular", "angular"), ("TypeScript", "typescript")]),
]

# ─── Tecnologías (solo lo que usas) ────────────────────────────────────────
STACK = [
    ("Lenguajes", [("TypeScript", "typescript"), ("JavaScript", "javascript"), ("Python", "python"), ("Go", "go"),
                   ("Java", "openjdk"), ("Dart", "dart"), ("C++", "cplusplus"), ("R", "r")]),
    ("Frontend", [("Next.js", "nextdotjs"), ("React", "react"), ("Angular", "angular"), ("Tailwind CSS", "tailwindcss"),
                  ("Framer Motion", "framer"), ("GSAP", "greensock"), ("TanStack Query", "reactquery"),
                  ("Zustand", "react"), ("Radix UI", "radixui"), ("Leaflet", "leaflet"), ("PWA", "pwa")]),
    ("Móvil", [("Flutter", "flutter"), ("Riverpod", "flutter"), ("Android Studio", "androidstudio")]),
    ("Backend", [("NestJS", "nestjs"), ("Node.js", "nodedotjs"), ("Go", "go"), ("Django", "django"), ("Flask", "flask"),
                 ("Spring Boot", "springboot"), ("Prisma", "prisma"), ("Zod", "zod"), ("BullMQ", "redis"),
                 ("Swagger", "swagger"), ("JWT", "jsonwebtokens")]),
    ("Datos", [("PostgreSQL", "postgresql"), ("PostGIS", "postgresql"), ("Redis", "redis"), ("MongoDB", "mongodb"),
               ("MySQL", "mysql"), ("SQLite", "sqlite"), ("Oracle", "db"), ("Firebase", "firebase")]),
    ("Cloud", [("AWS", "aws"), ("Google Cloud", "googlecloud"), ("DigitalOcean", "digitalocean"), ("Vercel", "vercel"),
               ("Render", "render"), ("Netlify", "netlify")]),
    ("DevOps", [("Docker", "docker"), ("GitHub Actions", "githubactions"), ("Turborepo", "turborepo"), ("pnpm", "pnpm"),
                ("Linux", "linux"), ("Git", "git")]),
    ("Calidad", [("Vitest", "vitest"), ("Jest", "jest"), ("Locust", "locust"), ("Selenium", "selenium")]),
    ("IA y datos", [("OpenCV", "opencv"), ("CUDA", "nvidia"), ("PySpark", "apachespark"), ("Jupyter", "jupyter"),
                    ("Anaconda", "anaconda")]),
]


def card(name, href, ctx, desc, tags) -> str:
    title = f'<a href="{href}"><b>{name}</b></a>' if href else f"<b>{name}</b>"
    priv = "" if href else " · <i>privado</i>"
    return (f'<td width="33%" valign="top">\n\n{title}<br/>\n<sub><code>{ctx}</code>{priv}</sub>\n\n'
            f'<sub>{desc}</sub>\n\n{" ".join(badge(l, g) for l, g in tags)}\n\n</td>')


def grid(items) -> str:
    rows = []
    for i in range(0, len(items), 3):
        rows.append("<tr>\n" + "\n".join(card(*p) for p in items[i:i + 3]) + "\n</tr>")
    return "<table>\n" + "\n".join(rows) + "\n</table>"


def stack_table() -> str:
    rows = [f'<tr><td align="right" width="120"><sub><b>{cat.upper()}</b></sub></td>'
            f'<td>{" ".join(badge(l, g) for l, g in items)}</td></tr>' for cat, items in STACK]
    return "<table>\n" + "\n".join(rows) + "\n</table>"


def main() -> None:
    snake = f"https://raw.githubusercontent.com/{USER}/{USER}/output"
    md = f"""<div align="center">

<img src="./assets/header.svg" width="100%" alt="Kaar Joseph — Full-Stack · Cloud · IA"/>

<br/><br/>

{" ".join(link_badge(*s) for s in SOCIAL)}

<img src="https://komarev.com/ghpvc/?username={USER}&label=visitas&color={INK}&style=flat-square" alt="visitas"/>
<img src="https://img.shields.io/github/followers/{USER}?label=seguidores&style=flat-square&color={INK}&logo=github&logoColor={JADE}" alt="seguidores"/>

</div>

<br/>

<img src="./assets/title-about.svg" width="100%" alt="01 · Sobre mí"/>

<img src="./assets/about.svg" width="100%" alt="Perfil de Kaar Joseph"/>

Ingeniero en **Ciencias Computacionales** y miembro del pueblo **Shuar**. Construyo productos completos: el modelo de datos, la API, la web, la app móvil y su despliegue en la nube. Me gustan los sistemas que funcionan donde otros fallan, como apps que trabajan **sin conexión** en el campo o plataformas **multi-tenant** que atienden a muchas empresas a la vez.

<br/>

<img src="./assets/title-work.svg" width="100%" alt="02 · Experiencia profesional"/>

{grid(WORK)}

<br/>

<img src="./assets/title-projects.svg" width="100%" alt="03 · Proyectos e investigación"/>

{grid(PROJECTS)}

<div align="center">
{link_badge("Ver todos los repositorios", "github", f"https://github.com/{USER}?tab=repositories")}
</div>

<br/>

<img src="./assets/title-stack.svg" width="100%" alt="04 · Tecnologías"/>

{stack_table()}

<br/>

<img src="./assets/title-metrics.svg" width="100%" alt="05 · Actividad"/>

<div align="center">

<img src="https://streak-stats.demolab.com/?user={USER}&hide_border=true&background={INK}&ring={JADE}&fire=E9B949&currStreakNum=E6EDE9&currStreakLabel={JADE}&sideNums=E6EDE9&sideLabels=93A69D&dates=55675E&stroke=22302A&locale=es" width="720" alt="Racha de contribuciones"/>

<img src="./profile-3d-contrib/profile-night-green.svg" width="100%" alt="Contribuciones en 3D"/>

<img src="./profile-summary-card-output/github_dark/1-repos-per-language.svg" width="32%" alt="Repos por lenguaje"/>
<img src="./profile-summary-card-output/github_dark/2-most-commit-language.svg" width="32%" alt="Commits por lenguaje"/>
<img src="./profile-summary-card-output/github_dark/3-stats.svg" width="32%" alt="Estadísticas"/>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="{snake}/github-contribution-grid-snake-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="{snake}/github-contribution-grid-snake.svg">
  <img alt="Snake de contribuciones" src="{snake}/github-contribution-grid-snake-dark.svg" width="100%">
</picture>

</div>

<br/>

<img src="./assets/title-music.svg" width="100%" alt="06 · Lo que suena"/>

<div align="center">
  <a href="https://open.spotify.com/user/22uk6twzqkczc4hvfa3rorf6q"><img src="spotifyVF.gif" width="120" alt="Spotify"/></a>
  <br/>
  {link_badge("Mis playlists", "spotify", "https://open.spotify.com/user/22uk6twzqkczc4hvfa3rorf6q")}
</div>

<br/>

<img src="./assets/footer.svg" width="100%" alt="Gracias por visitar"/>
"""
    (ROOT / "README.md").write_text(md, encoding="utf-8", newline="\n")
    print("✓ README.md")


if __name__ == "__main__":
    main()
