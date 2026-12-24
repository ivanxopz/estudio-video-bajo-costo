---
name: estudio-video-bajo-costo
description: Planifica, produce y verifica videos originales de bajo coste para equipos modestos mediante herramientas locales y generación externa opcional; úsala para reels, relatos, animación 2D/3D, guiones, prototipos, instalación del estudio y corrección audiovisual dentro de presupuesto. No es un modelo generativo ni habilita compras o publicaciones por sí sola.
---

# Estudio de video adaptable al hardware

Objetivo: entregar proyectos editables y videos con historia, movimiento, identidad visual, audio y continuidad verificables, maximizando el trabajo local y minimizando créditos, descargas innecesarias y tiempo de retrabajo.

## 1. Elegir la ruta después del inventario
- Define propósito, audiencia, estilo, duración, plataforma y presupuesto (incluidas suscripciones ya disponibles). Comprueba hardware, programas y skills de forma de solo lectura; no asumas una GPU concreta. Si no hay permiso para instalar, muestra los pasos.
- Para explicativos, texto animado, gráficos, mascotas y escenarios planos, prioriza SVG/canvas + GSAP/HyperFrames o un motor ya disponible. Para 3D usa Blender y un rig si la acción lo requiere; para animación de personajes, poses y composición 2D son alternativas. No impongas una estética, técnica ni FPS a todas las historias.
- Para generación local, evalúa tamaño de modelos, compatibilidad, VRAM y espacio antes de descargar. Un motor de difusión no es imprescindible. Para una toma compleja, considera la rama híbrida solo si un servicio está disponible, autorizado y aporta valor.
- Consulta [decisiones.md](references/decisiones.md) para perfiles de hardware y límites; [catalogo.md](references/catalogo.md) para fuentes y selección de módulos. Si solicitan instalar o replicar el estudio, comienza por [instalacion.md](references/instalacion.md) y comprueba permisos específicos.

## 2. Preparación por capas y coste
1. Guion con gancho, desarrollo y desenlace; una acción principal por toma. Storyboard con tiempo, cámara, gesto, causa y efecto, audio y fondo. Verifica hechos de relatos educativos.
2. Diseña referencias estables: silueta, proporciones, paleta, vistas, articulaciones. Aprueba la identidad antes de invertir en movimiento. Mantén assets propios o autorizados; analiza referencias públicas sin copiar guion, audio o secuencia ajenos.
3. Bloquea movimiento con poses/esqueleto/animatic de bajo coste. En acción compleja, como punto de partida usa 5–7 poses útiles por intercambio (anticipación, ejecución, contacto/reacción, recuperación). Mide ritmo y comprueba estados antes de renderizar. La cantidad de cuadros no reemplaza una pose necesaria.
4. Haz una prueba corta de la toma más difícil. Si hay servicio externo, confirma precio vigente, duración, resolución, modo y número de salidas **antes** de usar créditos; no uses nueva cuenta ni compras extra automáticamente. No presupongas que un servicio acepta video, fotogramas intermedios o múltiples ingredientes.
5. Render selectivo, corrección de fuentes, montaje local, mezcla, subtítulos y controles. Preserva versiones aprobadas como punto de retorno. No reintentes generación de pago sin comparar el defecto y confirmar que sigue dentro de presupuesto autorizado.

Lee [produccion.md](references/produccion.md) cuando dirijas video narrativo, de acción, nostalgia, explicativo o un flujo híbrido.

## 3. Entregar con evidencia
- Define el destino antes del storyboard y conserva máster limpio y pistas de texto por plataforma. En 1080×1920, utiliza las zonas de trabajo conservadoras [x0,y0,x1,y1]: Instagram [65,269,1015,1248] (guía de anuncios Meta: reserva 14% superior, 35% inferior, 6% lateral); TikTok [100,320,900,1350] (preset propio, no oficial; verifica plantilla vigente y descripción). Escala proporcionalmente, mide cajas completas, evita rostros y controles, revisa los previews y exporta versiones separadas sin alterar el audio aprobado. Consulta la skill `reels-distribucion` para perfiles, fuentes oficiales y validación automática.
- Revisa el archivo decodificado, a velocidad normal y por momentos clave; detecta solapamientos, cambios de identidad, transparencias involuntarias, fondos que se deforman y cortes ilógicos. Si hay fallo, corrige la capa o toma específica, no aumentes FPS para disimularlo.
- Confirma pista de audio, claridad de voz, continuidad, picos y sincronía; no confundas música muy baja con ausencia de audio. Para reels, exporta habitualmente vertical 9:16 (720x1280 o 1080x1920 si el detalle de origen lo justifica), H.264/AAC y tasa de fotogramas coherente.
- Registra archivo, duración, resolución nativa y de entrega, FPS, codec, recursos, coste, limitaciones y comparaciones. Entrega MP4 principal fácil de encontrar más fuentes y registro cuando se pidan. No publiques sin aprobación.
- Lee [qa.md](references/qa.md) para pruebas, umbrales, métricas y decisión aprobar/corregir. Usa los scripts de diagnóstico solo en el directorio autorizado. Nunca sustituyas validación audiovisual por un log técnico.

## 4. Skills externas opcionales y aprendizaje
- Consulta [skills-externas.md](references/skills-externas.md) y el manifiesto de revisiones. Usa Instagram Agent y Marketing Skills para investigación y guion; Remotion y Remocn para movimiento, plantillas y subtítulos si aportan al proyecto. No conviertas las 85 skills en requisito de un PC modesto.
- Antes de ejecutar scripts, instalar componentes, conectar cuentas, enviar mensajes, publicar o gastar créditos, comprueba necesidad, licencia, seguridad y autorización específica. La instalación de una skill no concede permisos ni valida sus métricas.
- Compara el piloto con el método previo, registra evidencia y conserva las técnicas que mejoren la entrega; no copies guiones, música ni secuencias ajenas.
