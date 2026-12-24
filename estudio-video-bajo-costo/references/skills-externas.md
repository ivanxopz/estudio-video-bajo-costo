# Integración opcional de skills externas · v0.1.3

Inventario verificado el 24-12-2026 en Windows, con 85 nuevas carpetas de Agent Skills instaladas y su SKILL.md confirmado (aprox. 6 MB de contenido, excluidos motores, modelos y dependencias). Skill Creator ya está incluido en Codex. La verificación es de instalación, no de ejecución, eficacia ni licencia comercial de todos los componentes. No se copian archivos de terceros a este repositorio.

## Paquetes y revisiones fijadas

### [Jakeschincariol/instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill/tree/d03c56bb598be770c60b201f94237e5d1a4268a6/skills) · 13
- Revisión: `d03c56bb598be770c60b201f94237e5d1a4268a6`
- Licencia indicada: MIT.
- Skills: `ig-audit`, `ig-caption`, `ig-carousel`, `ig-comment`, `ig-dm`, `ig-human`, `ig-plan`, `ig-profile`, `ig-reel`, `ig-reply`, `ig-repurpose`, `ig-story`, `ig-viral`.

### [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/52e78c716af775e50b80f72025413872aa0b09b5/skills) · 53
- Revisión: `52e78c716af775e50b80f72025413872aa0b09b5`
- Licencia indicada: MIT.
- Skills: `ab-testing`, `ad-creative`, `ads`, `ai-seo`, `analytics`, `aso`, `attribution`, `churn-prevention`, `co-marketing`, `cold-email`, `community-marketing`, `competitor-profiling`, `competitors`, `content-strategy`, `conversion-tracking`, `copy-editing`, `copywriting`, `cro`, `customer-research`, `directory-submissions`, `emails`, `events`, `free-tools`, `image`, `influencer-marketing`, `launch`, `lead-magnets`, `link-building`, `marketing-council`, `marketing-ideas`, `marketing-loops`, `marketing-plan`, `marketing-psychology`, `offers`, `onboarding`, `paywalls`, `popups`, `pricing`, `product-marketing`, `programmatic-seo`, `prospecting`, `public-relations`, `referrals`, `reverse-engineer-marketing`, `revops`, `sales-enablement`, `schema`, `seo-audit`, `signup`, `site-architecture`, `sms`, `social`, `video`.

### [remotion-dev/skills](https://github.com/remotion-dev/skills/tree/2d814248b8204fd4ee081ec67a8d334f020a3b88/skills) · 14
- Revisión: `2d814248b8204fd4ee081ec67a8d334f020a3b88`
- Licencia indicada: Revisar términos upstream y licencia de Remotion.
- Skills: `remotion-best-practices`, `remotion-captions`, `remotion-create`, `remotion-docs`, `remotion-elements`, `remotion-interactivity`, `remotion-license`, `remotion-maps`, `remotion-markup`, `remotion-multimedia`, `remotion-render`, `remotion-saas`, `remotion-studio`, `remotion-upgrade`.

### [Remocn/remocn](https://github.com/Remocn/remocn/tree/7a7e03f67858f1959d5d404eada792ccca212bd1/plugins/remocn/skills) · 5
- Revisión: `7a7e03f67858f1959d5d404eada792ccca212bd1`
- Licencia indicada: MIT.
- Skills: `remocn-add`, `remocn-changelog`, `remocn`, `remocn-setup`, `remocn-video`.

Skill Creator: usa el componente incluido en Codex; no dupliques el equivalente de [Anthropic](https://github.com/anthropics/skills/tree/main/skills/skill-creator).

## Selección por tarea
- Antes de guion: ig-reel, ig-viral, content-strategy, competitor-profiling y copywriting. Evaluar ganchos y contexto; los scores heurísticos no predicen el algoritmo ni se consideran validados en español.
- Dirección: remotion-best-practices, remotion-captions, remocn y remocn-video. Usar plantillas o componentes selectivos en un proyecto aislado; preferir motor existente para el primer prototipo. No descargar biblioteca completa de Remocn.
- Montaje: zona segura específica de Instagram/TikTok, audio autorizado, subtítulos completos, continuidad y previsualización. Verificar versiones y licencias de componentes antes de uso comercial.
- Medición: ig-audit, analytics, ab-testing y social; datos reales de alcance, retención y guardados. No inventar métricas.
- Comercio: marketing-plan, product-marketing, pricing, offers y otros según necesidad. No ejecutar campañas, contactar personas, conectar cuentas, instalar dependencias con scripts ni gastar dinero sin autorización específica. Las skills de DM/comentarios son para preparar borradores, no interacción automática.

## Reproducir instalación
1. Usa fuentes y revisiones fijadas de arriba. Inspecciona cada SKILL.md y archivos auxiliares antes de copiarlos; no ejecutes scripts de terceros durante la instalación. Consulta la licencia upstream.
2. Copia cada carpeta de skill seleccionada al directorio admitido por el agente sin reemplazar otra. En Codex puede usarse el instalador de skills por ruta y revisión; Remocn debe obtenerse de plugins/remocn/skills, no de toda su biblioteca de recursos. Para reproducir los alias locales de Remocn, renombra carpeta y campo name de SKILL.md coherentemente. Evita colisión de video con Marketing Skills.
3. Comprueba nombres, SKILL.md, dependencias relativas y disponibilidad en la próxima sesión. Instala motores o paquetes npm solo si el proyecto los necesita y luego de revisar su licencia y coste. No se requiere habilitar API, credenciales ni otra suscripción para consultar las skills.
4. Prueba con un reel piloto y conserva métricas observadas; promueve al canon únicamente una técnica que haya demostrado mejorar el resultado.
