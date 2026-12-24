# Estudio audiovisual de bajo costo · Agent Skill

Una metodología para producir contenido audiovisual original en equipos modestos, sin obligación de añadir otra suscripción. La IA dirige y automatiza un conjunto de herramientas locales; **la skill no es un modelo de video ni una aplicación que funcione sola**.

## Equipo de referencia verificado

Pruebas realizadas en Windows en diciembre de 2026; inventario de hardware confirmado el 23-12-2026, no requisitos mínimos certificados.

| Componente | Equipo probado |
|---|---|
| CPU | Intel Core i5-10300H, 4 núcleos / 8 hilos, 2,50 GHz base |
| RAM | 32 GB instalados (31,8 GiB utilizables) |
| GPU | NVIDIA GeForce GTX 1650, 4 GB de VRAM (4096 MiB), controlador 621.01 |
| Almacenamiento | Dos SSD de 512 GB y 500 GB nominales |
| Sistema | Windows 11 Home, 64 bits |

**Recomendación de entrada:** CPU de 4 núcleos, 16 GB de RAM y SSD con 30 GB libres para 2D, edición y audio básico; no exige GPU dedicada. Con 8–12 GB de RAM, probar primero una escena sencilla, no prometer rendimiento. Para 2D/3D e IA local selectiva, recomendamos 32 GB de RAM, GPU de 4 GB o más y 60–100 GB libres según los modelos. Para mayor margen generativo, 8 GB de VRAM o más es orientativo, no obligatorio ni garantía. No es necesario comprar hardware para probar la ruta básica.

Las pruebas 2D, Blender, audio CPU y la muestra generativa modesta se realizaron en el equipo de referencia. Los perfiles inferiores y superiores son recomendaciones, no equipos validados. Consulta el [detalle y límites](estudio-video-bajo-costo/references/decisiones.md).

## Qué incluye

- [Integración opcional de 85 skills externas](estudio-video-bajo-costo/references/skills-externas.md): Instagram, marketing, Remotion y Remocn; versiones fijadas, selección por tarea, instalación y límites.

- [Skill de distribución para Instagram y TikTok](reels-distribucion/SKILL.md): zonas seguras, subtítulos y validador de cajas; perfil diferenciado por plataforma.
- [Skill principal](estudio-video-bajo-costo/SKILL.md): instrucciones para el agente y selección de técnicas por toma.
- [Manual de instalación desde cero](estudio-video-bajo-costo/references/instalacion.md): Windows, estructura, comandos, herramientas adicionales y pruebas.
- [Matriz de hardware y coste](estudio-video-bajo-costo/references/decisiones.md), [canon de producción](estudio-video-bajo-costo/references/produccion.md), [control de calidad](estudio-video-bajo-costo/references/qa.md).
- [Inventario y fuentes](estudio-video-bajo-costo/references/catalogo.md) y [manifiesto de dependencias](estudio-video-bajo-costo/references/dependencias.json).
- Herramientas originales para crear una estructura de proyecto sin sobrescribir y verificar FFmpeg. Un entorno Node bloqueado a la configuración histórica del piloto, separado del agente.

## Inicio rápido
1. Descarga o clona este repositorio público; la edición inicial continúa en revisión. No requiere crear una cuenta nueva para renderizar localmente.
2. Lee el manual. Instala Python, Node.js y FFmpeg desde sus fuentes oficiales. Instala el motor local indicado, no todos los módulos opcionales.
3. En un agente compatible con Agent Skills, copia la carpeta completa `estudio-video-bajo-costo` a la ubicación de skills de tu proyecto o agente. Para Codex, una ruta local de proyecto habitual es `.agents/skills/estudio-video-bajo-costo/`; verifica la documentación de tu versión. No confundas la raíz del repositorio con el directorio de skill.
4. Desde la raíz del repositorio, ejecuta `python estudio-video-bajo-costo/scripts/crear_estudio.py --destino "C:\Videos\MiEstudio"`. El script imprime el plan y solo lo aplica con `--crear`. Elige tu propia carpeta vacía.
5. Ejecuta la prueba de humo técnica. Después pide al agente crear una prueba de 5–10 s con tu tema y revisa su propuesta antes de renderizar.

Ejemplo:

> Usa $estudio-video-bajo-costo. Quiero un reel original vertical de 20 segundos sobre un negocio que organiza productos. Tengo 8 GB de RAM, sin GPU dedicada y no quiero pagar nada adicional. Propón herramientas y storyboard; empieza con una prueba breve, no uses servicios con créditos, comprueba el audio y deja el proyecto editable.

## Lo que se ha aprendido
El estudio original utilizó HTML/SVG/GSAP/HyperFrames para explicativos, Blender para personajes y escenarios, FFmpeg para exportar y ComfyUI/LTX para ensayos generativos. En un PC de referencia con GTX 1650 (4 GB), hubo render local 2D satisfactorio y clips generativos de resolución nativa pequeña; la generación compleja siguió presentando limitaciones de anatomía y continuidad. Las pruebas no garantizan el mismo resultado en otros equipos. El método se adapta al hardware: no es imprescindible difusión ni GPU dedicada para las rutas deterministas.

La rama híbrida es optativa: primero storyboard, identidad y animatic; solo si el usuario dispone de una herramienta externa y la autoriza, gastar créditos selectivamente; montar y verificar localmente. No se promete viralidad, render nativo 4K, licencias de material ajeno ni publicación automática.

## Estado para GitHub
Edición de revisión v0.1.3 (85 skills externas opcionales; distribución de reels v0.1.0; hardware v0.1.1 y pruebas de base v0.1.0): documentación original, dependencias y utilidades de diagnóstico listas para revisar. La prueba de humo no valida todos los escenarios ni constituye certificación de todos los módulos. Las dependencias se descargan desde sus fuentes: no se redistribuyen otras skills, modelos, assets privados, cuentas, historiales ni credenciales.
 
**Licencia propuesta**: MIT únicamente para la documentación/código original de este repositorio, pendiente de aprobación expresa del titular antes de adoptar una licencia. Lee [LICENCIA-PROPUESTA.md](LICENCIA-PROPUESTA.md) y [referencias de terceros](estudio-video-bajo-costo/references/catalogo.md). Los programas y recursos externos conservan sus propios términos. Esta edición está disponible en un repositorio público de revisión; no se ha adoptado una licencia de distribución. La visibilidad pública no implica una licencia MIT.

Resultados reproducibles: [VALIDACION.md](VALIDACION.md).

Consulta [CONTRIBUIR.md](CONTRIBUIR.md) para enviar mejoras sin exponer información sensible.
