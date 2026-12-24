# Dependencias, skills y fuentes del estudio

La skill orquesta técnicas, no contiene ni ejecuta automáticamente estas otras skills. La instalación de terceros requiere revisar origen, licencia, código, requisitos y posibles efectos/pagos. Se listan nombres y fuentes, no se redistribuye ningún SKILL.md ajeno. El inventario histórico de 41 nombres es evidencia de exploración previa, no requisito de instalación de los 41. El estado de cada PC se debe comprobar.

## Programas y módulos
El inventario de versiones, fuentes, requisitos y estado se mantiene en [dependencias.json](dependencias.json). La ruta mínima es agente compatible + Python + Node/npm + FFmpeg/FFprobe + HyperFrames/GSAP (o motores locales equivalentes); voz, subtítulos automáticos, 3D, difusión y servicios externos son opcionales. 

## Skills de producción por necesidad
| Problema o etapa | Skills de referencia | Fuente de origen / revisión documentada |
|---|---|---|
| Dirección, animación 2D y ritmo | animated-infographic, animation-principles, chart-animation, explainer-video, javascript-animation, lower-thirds, motion-art-direction, remotion-video, repo-launch-video, talking-head-b-roll | [iart-ai/motion-skills](https://github.com/iart-ai/motion-skills/tree/eaa73411fc299ef205c89ada88f0d74f018378d1) |
| Explicativos y sonido | explainer-default, explainer-engaging, explainer-high-energy, motion-broll, sound-effects | [Barty-Bart/motion-graphics](https://github.com/Barty-Bart/motion-graphics/tree/3d83d987d658601d8a1269eb691622bdcd427335) |
| Montaje, compresión y QA | ffmpeg-skill | [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill/tree/69925be3fd4041630b760909738442b5b3cdc516) |
| Rótulos, montaje y zonas seguras | ghost-editor | [kurbaitaev/ghost-editor](https://github.com/kurbaitaev/ghost-editor/tree/3f0fd7dd32f78b1d75542fbc7d3ff9e673b5c130) |
| Animación precisa | gsap-core | [greensock/gsap-skills](https://github.com/greensock/gsap-skills) (revisión no confirmada) |
| Dirección y referencia | motion-video-director | [mattypark/Motion-graphics-skill](https://github.com/mattypark/Motion-graphics-skill/tree/5db5896235cb2894dab70a94e89d004dfc28d444) (licencia de redistribución no confirmada) |
| Clips cortos | shorts | [AgriciDaniel/claude-shorts](https://github.com/AgriciDaniel/claude-shorts/tree/a369fad9d84287edbb8fa3ab515f268e770f683b) |
| Motor y recursos locales | hyperframes, hyperframes-cli, hyperframes-registry, media-use, reverse-any-video, style-sampling | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes/tree/v0.10.58) |
| Descubrimiento (no ejecución automática) | find-skills | [vercel-labs/skills](https://github.com/vercel-labs/skills) (revisión no confirmada) |

## 14 referencias de proyecto
| Nombre | Fuente y revisión registrada |
|---|---|
| analyze-video | [woven-video/skills](https://github.com/woven-video/skills/tree/fa13183767c0498b40e373a7fe60eeef59ccd12e) |
| animate-image | [runware/runware-skills](https://github.com/runware/runware-skills/tree/299727696a0643eb437b9ed91631bf3e089fda8a) |
| audio-mixing, captions-subtitles, comfyui-ai-video, video-qa | [iamaanahmad/agents-video-editing-skills](https://github.com/iamaanahmad/agents-video-editing-skills/tree/263d96de152fb725e8e01b4c7d44ee4f02a0b8a7) |
| blender-grease-pencil | [edemaistre/blender-expert-skills](https://github.com/edemaistre/blender-expert-skills/tree/2c03822b33152cebe2f8fce2dded39de4ad8265c) |
| frame-interpolation | [mojomast/open-higgsfield-skills](https://github.com/mojomast/open-higgsfield-skills/tree/5a1a2d492540d349a2d84d413e4b71f88aa94519) |
| remotion-best-practices | [remotion-dev/skills](https://github.com/remotion-dev/skills/tree/5aa7ec5dea3e3f8dcb97345393b05a4f43648e1a) |
| shotlist | [quegenx/agent-skills](https://github.com/quegenx/agent-skills/tree/935b8a241aba255b6c790ed6c7426b6d148ab3eb) |
| video-editing | [prunaai/pruna-skills](https://github.com/prunaai/pruna-skills/tree/1a69de9103def138809123e2390f8e8f615d5cc1) |
| video-prompting | [symbaiex/skills](https://github.com/symbaiex/skills/tree/55e1e56889aae74e2c16c1961c60473f4d5622b8) |
| video-upscale, wan-flf-video | [artokun/comfyui-mcp](https://github.com/artokun/comfyui-mcp/tree/1e480352910b9c6628bf405ccdefd3683dc18142) |
Las 27 globales y 14 de proyecto se registraron como nombres únicos en el inventario original; aquí se ofrecen referencias para consulta, no se afirma que todas sigan disponibles o sean requeridas. Al instalar una skill, revisa y selecciona la carpeta correspondiente de la revisión indicada y utiliza el método soportado por el agente. No descargues repositorios completos sin motivo. Algunas invocan APIs o servicios de pago: evita esas rutas salvo consentimiento. Si no puedes verificar licencia, no redistribuyas el contenido.

## Recursos audiovisuales y canal
- Fuentes propias o recursos con licencia adecuada: [Openverse](https://openverse.org/) para buscar audios/imágenes, y consultar la licencia de cada asset en su proveedor. Para música, [Mixkit](https://mixkit.co/) y [Pixabay](https://pixabay.com/) son opciones a revisar para el uso previsto, no garantías.
- Herramientas de análisis público como vidIQ son opcionales y pueden tener cuotas. No usar métricas ausentes como ceros ni inferir viralidad de unas pocas referencias; no gastar créditos extra ni publicar sin aprobación.
- Blender MCP, yt-dlp y Earshot (generación, medición, cacheo, MCP y reconocimiento offline de una muestra) fueron comprobados individualmente el 23-12-2026. No se ha probado el conjunto de forma integral. Instalar solo tras revisión y verificar cada herramienta; ver [instalacion.md](instalacion.md).

Licencias: cada programa, skill, modelo, música, fuente y captura retiene sus derechos y términos. Este proyecto enlaza orígenes; no pretende licenciar su software, logos o contenido.


## Ampliación opcional v0.1.3 (24-12-2026)
Consulta [85 skills externas, fuentes fijadas y aliases](skills-externas.md) y [manifiesto](skills-externas.json). El inventario nuevo no reemplaza el histórico ni constituye requisito para instalar el estudio. No se redistribuye código ajeno.
