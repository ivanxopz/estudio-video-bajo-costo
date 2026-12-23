# Canon de producción audiovisual por capas

Usa el mínimo de herramientas que resuelvan la tarea. Las fases son aplicables con software libre y equipos modestos; adapta el nivel de detalle al proyecto.

## A. Preproducción según el medio
| Elemento | Entregable |
|---|---|
| Tema y audiencia | objetivo editorial, canal, duración, necesidad del espectador |
| Guion | inicio que engancha, giro o explicación, desenlace; narración leída en tiempo real |
| Storyboard | número de plano, intervalo, ángulo, desplazamiento, luz, fondo, personaje, acción, causa/reacción, transición y cue de sonido |
| Hoja de personaje | silueta, proporciones, vista frontal/lateral/tres cuartos, marcas, paleta, mano dominante o anatomía particular, objetos recurrentes |
| Animatic | movimiento bloqueado con poses, tiempo, cámara y estado anterior/final compatibles |
| Registro | derechos de referencias, fuente informativa, versión, presupuesto |

Un reel de 60 s no se obtiene recortando pausas de un guion de 2:30: reescribe y conserva las ideas esenciales. Asegura que la pregunta inicial recibe respuesta. Para relatos históricos distingue documentos, hipótesis y recreaciones. Para ficción distingue homenaje/referencia de copia de materiales. No hagas depender el interés solo de overlays.

## B. Animar en lugar de interpolar por reflejo
En escenas de acción, crea una cadena: guardia → anticipación → avance/acción → contacto y reacción → recuperación. Conserva apoyos, peso, perspectiva, dirección de pantalla y objetos. El movimiento de ambos personajes debe tener una causa legible. Un impacto rápido puede ocupar 0,2–0,4 s como punto de partida, no norma de toda acción. Suspenso y melancolía piden otras cadencias. El cambio de plano debe continuar la acción o marcar una decisión narrativa, no esconder un cuadro roto de forma arbitraria.

Separa fondo, personaje y efectos; no permitas que un efecto transparente arrastre el fondo. Cuando un detalle importante atraviesa una mano, mantén la oclusión y capa correctas. No interpolar un cambio de cámara como si fuera movimiento del personaje. Identifica tramo defectuoso y corrige la fuente/pose, luego prueba solo ese tramo antes del montaje.

## C. Ruta local
1. Dibuja assets propios/licenciados y anota uso. Para composiciones HTML/SVG, utiliza coordenadas, curvas y timeline seekable (pausado/controlado por tiempo), fuentes instaladas y recursos locales. Diseños editables y fondos estables.
2. Para 3D construye malla coherente, rig y pesos; define animación y cámara. Revisa ojos, rostro, articulación, contacto con suelo, manos/cola y silueta en varias vistas. Preserva el modelo aprobado.
3. Para generar por difusión, refina imagen inicial y referencias; duración 2–5 s de toma piloto. Si hay ControlNet compatible, utiliza mapa de pose y lineart para conservar anatomía; verifica su contribución. Reescalar solo tras elegir toma aceptable.
4. Render aislado, corto, con destino nuevo; confirma que hay movimiento útil y continuidad. Prueba y registra una sola variable de interés en comparativas.

## D. Ruta híbrida, solo cuando el beneficio y autorización sean claros
Árbol del estudio:
- Preproducción y animatic locales (sin créditos de video).
- Perfeccionamiento visual opcional mediante generador de imágenes cuando ya disponible (p. ej. Nano Banana); identidad y paleta no se reinventan.
- Movimiento por video-to-video/transferencia cuando el modo real lo admita (p. ej. Gemini Omni Flash); conservar trayectoria, tiempos y referencias. Si no admite el modo deseado, elige una toma compatible. No asumir funciones por publicidad.
- Toma cinematográfica selectiva mediante Veo u otro motor autorizado: fotogramas compatibles, cámara explícita, una acción principal. Las referencias de ingredientes no equivalen a poses temporales forzadas. Modo inicio/final ancla dos estados, no todos los intermedios; dividir si la acción pierde continuidad.
- Montaje local de tomas aprobadas, mejora de cortes/ritmo, audio, subtítulo, color y exportaciones.
Verifica disponibilidad/modos/coste actuales en fuentes oficiales [Google Flow](https://support.google.com/flow/) y [guía Gemini Omni](https://deepmind.google/models/gemini-omni/prompt-guide/). El método no requiere Flow ni depende de sus precios. No presentar upscale como resolución nativa; no generar más salidas ni segundos de los previstos. Comparar el mismo animatic en las rutas local y externa: identidad, movimiento, detalle, duración útil, defectos, coste, tiempo. Una corrección parcial puede aprovechar el máster aprobado mejor que regenerar el video entero.

## E. Sonido, entrega y archivo
Diseña cues antes de editar. Voz en primer plano (si existe), música de apoyo y efectos que correspondan a acciones. Música con permiso y niveles controlados; no definas volumen igual para toda obra. Para relatos relajados, el piloto de mezcla narrada favoreció voz aproximadamente 21 dB por encima de música, sujeto a percepción y medición. Quita clics con fades breves, evita efectos sobrepuestos, verifica audio con decodificación y escucha. 
Conserva máster aprobado y exportación para plataforma separados. En cada carpeta de episodio, incluye guion, referencias, fuentes, resultados, QA y notas de versión. Reutiliza aprendizajes comprobados; no acumules skills solo por cantidad. Ver [qa.md](qa.md).
