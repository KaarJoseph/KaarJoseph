<div align="center">

<img src="./assets/header.svg" width="100%" alt="Kaar Joseph — Full-Stack · Cloud · AI Engineer"/>

<br/>

<a href="https://kaarjoseph.netlify.app/"><img src="https://img.shields.io/badge/PORTAFOLIO-kaarjoseph.netlify.app-22D3EE?style=for-the-badge&logo=netlify&logoColor=white&labelColor=060912"/></a>
<a href="https://www.linkedin.com/in/kaar-joseph-5612481a2/"><img src="https://img.shields.io/badge/LINKEDIN-conectemos-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white&labelColor=060912"/></a>
<a href="https://www.instagram.com/kaar_joseph/"><img src="https://img.shields.io/badge/INSTAGRAM-@kaar__joseph-E4405F?style=for-the-badge&logo=instagram&logoColor=white&labelColor=060912"/></a>
<a href="https://www.facebook.com/KaarUnkuchSaant"><img src="https://img.shields.io/badge/FACEBOOK-Kaar-1877F2?style=for-the-badge&logo=facebook&logoColor=white&labelColor=060912"/></a>

<img src="https://komarev.com/ghpvc/?username=KaarJoseph&label=VISITAS&color=8B5CF6&style=for-the-badge&abbreviated=true"/>
<img src="https://img.shields.io/github/followers/KaarJoseph?label=SEGUIDORES&style=for-the-badge&color=34D399&labelColor=060912&logo=github"/>
<img src="https://img.shields.io/badge/ESTADO-construyendo%20SaaS-F59E0B?style=for-the-badge&labelColor=060912"/>

</div>

<br/>

<img src="./assets/title-about.svg" width="100%" alt="01 · Sobre mí"/>

<img src="./assets/about.svg" width="100%" alt="neofetch — Kaar Joseph"/>

> Ingeniero en **Ciencias Computacionales** (Universidad Politécnica Salesiana) y miembro del pueblo **Shuar**. Diseño y despliego **plataformas SaaS completas**: desde el modelo de datos geoespacial y la API, hasta la web, la PWA sin conexión, la app móvil y el pipeline que las lleva a producción en la nube.

<br/>

<img src="./assets/title-projects.svg" width="100%" alt="02 · Proyectos insignia"/>

<img src="./assets/project-trazza.svg" width="100%" alt="TRAZZA — arquitectura"/>

<details>
<summary><b>🌱 TRAZZA · ¿qué resolví técnicamente?</b></summary>
<br/>

| Reto | Solución |
|---|---|
| Productores en zonas **sin señal** | PWA _offline-first_ (Dexie + Workbox) y app **Flutter** con Drift; sincronizan cuando vuelve la conexión |
| Trazabilidad **geoespacial** de parcelas (EUDR) | **PostgreSQL 16 + PostGIS 3.4**, mapas con Leaflet / flutter_map y tiles vectoriales |
| Seguridad por **roles** a nivel de base | Roles `NOINHERIT` + contexto por transacción: la API no puede tocar nada fuera de su rol |
| Calidad en un **monorepo** grande | Turborepo + pnpm, contratos **Zod** compartidos, reglas de fronteras entre módulos, 250+ pruebas SQL |
| Inclusión | Textos en **español y shuar chicham** desde un paquete i18n compartido |
| Despliegue | **DigitalOcean NYC3** (producción + Managed DB) · **Render** (staging) · **Vercel** (Panel) |

</details>

<img src="./assets/project-pandora.svg" width="100%" alt="PANDORA ERP — arquitectura"/>

<details>
<summary><b>🏢 PANDORA ERP · ¿qué resolví técnicamente?</b></summary>
<br/>

| Reto | Solución |
|---|---|
| Varias empresas en una sola plataforma | Modelo **multi-tenant** con tres niveles de rol (Super Admin · Admin · Operativos) |
| Facturación electrónica en Ecuador | Integración **SOAP con el SRI**, firma **XAdES**, ambientes de prueba/producción y reintentos en cola |
| Procesos pesados sin bloquear al usuario | **Redis + BullMQ**, eventos y tareas programadas en NestJS |
| Migrar producción sin miedo | Pipeline: **migraciones en ensayo → backup cifrado con `age` → aplicar → smoke test**; backups diarios con retención |
| Frontend escalable | [Arquitectura modular por capas](https://github.com/KaarJoseph/PANDORA-FRONTEND-ARCHITECTURE) con Next.js, TanStack Query y Zustand |

</details>

<br/>

<img src="./assets/title-devops.svg" width="100%" alt="03 · Arquitectura & DevOps"/>

<img src="./assets/pipeline.svg" width="100%" alt="Pipeline de entrega"/>

<div align="center">

<img src="https://img.shields.io/badge/DigitalOcean-0080FF?style=for-the-badge&logo=digitalocean&logoColor=white"/>
<img src="https://img.shields.io/badge/Vercel-000000?style=for-the-badge&logo=vercel&logoColor=white"/>
<img src="https://img.shields.io/badge/Render-46E3B7?style=for-the-badge&logo=render&logoColor=black"/>
<img src="https://img.shields.io/badge/Netlify-00C7B7?style=for-the-badge&logo=netlify&logoColor=white"/>
<img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white"/>
<img src="https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white"/>
<img src="https://img.shields.io/badge/Sentry-362D59?style=for-the-badge&logo=sentry&logoColor=white"/>
<img src="https://img.shields.io/badge/Brevo-0B996E?style=for-the-badge&logo=brevo&logoColor=white"/>

</div>

<br/>

<img src="./assets/title-stack.svg" width="100%" alt="04 · Tech stack"/>

<div align="center">

<table>
  <tr>
    <td align="center" width="170"><sub><b>LENGUAJES</b></sub></td>
    <td><img src="https://skillicons.dev/icons?i=ts,js,python,dart,java,go,cpp,kotlin,html,css&theme=dark&perline=10"/></td>
  </tr>
  <tr>
    <td align="center"><sub><b>FRONTEND · MÓVIL</b></sub></td>
    <td><img src="https://skillicons.dev/icons?i=nextjs,react,angular,tailwind,flutter,androidstudio,figma&theme=dark&perline=10"/></td>
  </tr>
  <tr>
    <td align="center"><sub><b>BACKEND</b></sub></td>
    <td><img src="https://skillicons.dev/icons?i=nestjs,nodejs,express,django,flask,spring&theme=dark&perline=10"/></td>
  </tr>
  <tr>
    <td align="center"><sub><b>DATOS</b></sub></td>
    <td><img src="https://skillicons.dev/icons?i=postgres,prisma,redis,mongodb,mysql,sqlite,firebase&theme=dark&perline=10"/></td>
  </tr>
  <tr>
    <td align="center"><sub><b>CLOUD · DEVOPS</b></sub></td>
    <td><img src="https://skillicons.dev/icons?i=docker,githubactions,vercel,netlify,linux,ubuntu&theme=dark&perline=10"/></td>
  </tr>
  <tr>
    <td align="center"><sub><b>CALIDAD · TOOLING</b></sub></td>
    <td><img src="https://skillicons.dev/icons?i=pnpm,vitest,jest,git,github,vscode,sentry&theme=dark&perline=10"/></td>
  </tr>
  <tr>
    <td align="center"><sub><b>IA · VISIÓN</b></sub></td>
    <td><img src="https://skillicons.dev/icons?i=opencv,anaconda,sklearn&theme=dark&perline=10"/></td>
  </tr>
</table>

<img src="https://img.shields.io/badge/PostGIS-336791?style=flat-square&logo=postgresql&logoColor=white"/>
<img src="https://img.shields.io/badge/Turborepo-EF4444?style=flat-square&logo=turborepo&logoColor=white"/>
<img src="https://img.shields.io/badge/Zod-3E67B1?style=flat-square&logo=zod&logoColor=white"/>
<img src="https://img.shields.io/badge/TanStack_Query-FF4154?style=flat-square&logo=reactquery&logoColor=white"/>
<img src="https://img.shields.io/badge/Zustand-443E38?style=flat-square&logo=react&logoColor=white"/>
<img src="https://img.shields.io/badge/Radix_UI-161618?style=flat-square&logo=radixui&logoColor=white"/>
<img src="https://img.shields.io/badge/Framer_Motion-0055FF?style=flat-square&logo=framer&logoColor=white"/>
<img src="https://img.shields.io/badge/GSAP-88CE02?style=flat-square&logo=greensock&logoColor=black"/>
<img src="https://img.shields.io/badge/Leaflet-199900?style=flat-square&logo=leaflet&logoColor=white"/>
<img src="https://img.shields.io/badge/PWA_·_Workbox-5A0FC8?style=flat-square&logo=pwa&logoColor=white"/>
<img src="https://img.shields.io/badge/Riverpod-00B4AB?style=flat-square&logo=flutter&logoColor=white"/>
<img src="https://img.shields.io/badge/Drift_(SQLite)-003B57?style=flat-square&logo=sqlite&logoColor=white"/>
<img src="https://img.shields.io/badge/BullMQ-DC382D?style=flat-square&logo=redis&logoColor=white"/>
<img src="https://img.shields.io/badge/Swagger-85EA2D?style=flat-square&logo=swagger&logoColor=black"/>
<img src="https://img.shields.io/badge/JWT-000000?style=flat-square&logo=jsonwebtokens&logoColor=white"/>
<img src="https://img.shields.io/badge/Pino-687634?style=flat-square&logo=pino&logoColor=white"/>
<img src="https://img.shields.io/badge/dbmate-336791?style=flat-square&logo=postgresql&logoColor=white"/>
<img src="https://img.shields.io/badge/PyCUDA-76B900?style=flat-square&logo=nvidia&logoColor=white"/>
<img src="https://img.shields.io/badge/Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white"/>
<img src="https://img.shields.io/badge/Oracle-F80000?style=flat-square&logo=oracle&logoColor=white"/>
<img src="https://img.shields.io/badge/Selenium-43B02A?style=flat-square&logo=selenium&logoColor=white"/>

</div>

<br/>

<img src="./assets/title-more.svg" width="100%" alt="05 · Más proyectos"/>

<table>
<tr>
<td width="33%" valign="top">

**💜 [Amira](https://github.com/KaarJoseph/Amira-Conectando-con-tu-bienestar)**<br/>
<sub>Asistente emocional inteligente que conversa y acompaña el bienestar del usuario.</sub><br/>
<img src="https://img.shields.io/badge/-Python-3776AB?style=flat-square&logo=python&logoColor=white"/> <img src="https://img.shields.io/badge/-NLP-8B5CF6?style=flat-square"/>

</td>
<td width="33%" valign="top">

**📊 [InsightFlow](https://github.com/KaarJoseph/InsightFlow)**<br/>
<sub>Análisis de sentimiento sobre la IA con comentarios de YouTube, TikTok y blogs.</sub><br/>
<img src="https://img.shields.io/badge/-Scraping-222?style=flat-square"/> <img src="https://img.shields.io/badge/-Sentiment-8B5CF6?style=flat-square"/>

</td>
<td width="33%" valign="top">

**⚡ [PyCUDA Imaging](https://github.com/KaarJoseph/ProcesamientoImagenesPyCuda)**<br/>
<sub>Filtros de convolución en paralelo sobre GPU, con app móvil <a href="https://github.com/KaarJoseph/FilterApp">FilterApp</a>.</sub><br/>
<img src="https://img.shields.io/badge/-CUDA-76B900?style=flat-square&logo=nvidia&logoColor=white"/> <img src="https://img.shields.io/badge/-Flask-000?style=flat-square&logo=flask"/>

</td>
</tr>
<tr>
<td valign="top">

**👁️ [MobileNetV3 Detection](https://github.com/KaarJoseph/Object_Detection_MobileNetV3_OpenCV)**<br/>
<sub>Detección de objetos en tiempo real optimizada en C++ con OpenCV.</sub><br/>
<img src="https://img.shields.io/badge/-C++-00599C?style=flat-square&logo=cplusplus&logoColor=white"/> <img src="https://img.shields.io/badge/-OpenCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white"/>

</td>
<td valign="top">

**🧩 [Microservicios de Cursos](https://github.com/KaarJoseph/microservices-courses-back)**<br/>
<sub>Arquitectura de microservicios con Spring y frontend en Angular.</sub><br/>
<img src="https://img.shields.io/badge/-Spring-6DB33F?style=flat-square&logo=spring&logoColor=white"/> <img src="https://img.shields.io/badge/-Angular-DD0031?style=flat-square&logo=angular&logoColor=white"/>

</td>
<td valign="top">

**🤖 [Scraping SENESCYT](https://github.com/KaarJoseph/Scraping-Senescyt)**<br/>
<sub>Automatización de consultas de títulos académicos con Selenium.</sub><br/>
<img src="https://img.shields.io/badge/-Python-3776AB?style=flat-square&logo=python&logoColor=white"/> <img src="https://img.shields.io/badge/-Selenium-43B02A?style=flat-square&logo=selenium&logoColor=white"/>

</td>
</tr>
</table>

<div align="center">
<a href="https://github.com/KaarJoseph?tab=repositories"><img src="https://img.shields.io/badge/VER%20TODOS%20LOS%20REPOSITORIOS-→-22D3EE?style=for-the-badge&logo=github&logoColor=white&labelColor=060912"/></a>
</div>

<br/>

<img src="./assets/title-metrics.svg" width="100%" alt="06 · Métricas"/>

<div align="center">

<img src="https://streak-stats.demolab.com/?user=KaarJoseph&theme=tokyonight&hide_border=true&background=060912&ring=22D3EE&fire=F472B6&currStreakLabel=22D3EE&sideLabels=8B9BB4&dates=4B5B78&stroke=1B2742&locale=es" width="720" alt="Racha"/>

<img src="./profile-3d-contrib/profile-night-rainbow.svg" width="100%" alt="Contribuciones 3D"/>

<img src="./profile-summary-card-output/tokyonight/1-repos-per-language.svg" width="32%"/>
<img src="./profile-summary-card-output/tokyonight/2-most-commit-language.svg" width="32%"/>
<img src="./profile-summary-card-output/tokyonight/3-stats.svg" width="32%"/>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/KaarJoseph/KaarJoseph/output/github-contribution-grid-snake-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/KaarJoseph/KaarJoseph/output/github-contribution-grid-snake.svg">
  <img alt="Snake de contribuciones" src="https://raw.githubusercontent.com/KaarJoseph/KaarJoseph/output/github-contribution-grid-snake-dark.svg" width="100%">
</picture>

</div>

<br/>

<img src="./assets/title-music.svg" width="100%" alt="07 · Lo que suena"/>

<div align="center">
  <a href="https://open.spotify.com/user/22uk6twzqkczc4hvfa3rorf6q"><img src="spotifyVF.gif" width="130" alt="Spotify"/></a>
  <br/>
  <a href="https://open.spotify.com/user/22uk6twzqkczc4hvfa3rorf6q"><img src="https://img.shields.io/badge/ESCUCHA%20MIS%20PLAYLISTS-1DB954?style=for-the-badge&logo=spotify&logoColor=white&labelColor=060912"/></a>
</div>

<br/>

<img src="./assets/footer.svg" width="100%" alt="Gracias por visitar"/>
