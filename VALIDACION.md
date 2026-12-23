# Validación de la edición inicial · 2026-12-23

Entorno Windows de referencia, Python 3.12.10 y FFmpeg 9.1. No se efectuó una instalación limpia de todos los programas desde cero; los ejecutables existentes se reutilizaron para las comprobaciones. No se generaron créditos ni se publicó contenido.

## Equipo de referencia verificado

Inventario de la máquina de pruebas confirmado el 23-12-2026: Intel Core i5-10300H (4 núcleos/8 hilos), 32 GB RAM (31,8 GiB utilizables), GTX 1650 4 GiB VRAM (driver 621.01), dos SSD de 512 y 500 GB nominales, Windows 11 Home x64 (10.0.26300). Se verificaron el hardware y la disponibilidad del sistema; ampliar RAM o cambiar GPU no se ha ensayado en esta edición. Los perfiles recomendados son estimaciones razonadas, no benchmarks adicionales.

| Comprobación | Resultado |
|---|---|
| Validador de estructura propio | OK: YAML frontmatter, nombre, rutas relativas, enlaces internos, catálogo JSON, coherencia manifiesto/lock y hosts de paquetes |
| Validador quick_validate de Codex | OK: Skill is valid! |
| Crear estudio: modo plan | OK: no creó destino |
| Crear estudio: aplicación | OK: nueve directorios originales |
| Crear estudio: repetir aplicación | OK: conservó los nueve existentes |
| Smoke test FFmpeg | OK: MP4 sintético de 3,000 s, 720x1280, 30 fps, 90 cuadros H.264, AAC 48 kHz, decodificación sin error |
| Blender MCP 2.7.0 | OK: consulta de escena nueva por socket localhost, sin modificar proyectos |
| yt-dlp 2026.12.12 | OK: versión y extractores disponibles; sin prueba con sesión/login |
| Earshot 1.0.0 | OK: pip check, WAV 3,022 s, medición -19,7 LUFS/-1,0 dBTP, Torch CPU; handshake MCP y 20 herramientas; CLAP/AST safetensors cacheados y describe offline clasificó puerta rechinante (z +4,8), madera (z +3,1). Algunas etiquetas AST incongruentes: no es una prueba de reconocimiento universal. |
| Privacidad del lockfile | 133 registros de paquetes; destinos resolved de registry.npmjs.org, ninguno externo |

La prueba de FFmpeg es técnica, no afirma calidad creativa, naturalidad ni validez de un modelo generativo. Falta ejecutar una evaluación independiente del comportamiento de la skill en un proyecto nuevo, repetir instalación en otro equipo y comprobar las integraciones opcionales de acuerdo con el catálogo. Los archivos de prueba quedaron en local/ que no se comparte por defecto.

Para repetir: sigue [el manual](estudio-video-bajo-costo/references/instalacion.md) y registra versiones, resultados y limitaciones.
