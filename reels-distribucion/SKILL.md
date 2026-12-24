---
name: reels-distribucion
description: "Diseña y verifica reels verticales para Instagram y TikTok: zonas seguras, encuadre, subtítulos, capas, vista previa y exportación por plataforma. Úsala al crear o adaptar un video vertical a una red concreta; no publica ni compra servicios."
metadata:
  version: "0.1.0"
---

# Distribución de reels por plataforma

## 1. Selecciona el destino antes del storyboard
Identifica Instagram Reels, TikTok o ambos, duración, relación de aspecto y si se trata de una publicación orgánica o anuncio. Si se piden ambas redes, conserva un máster limpio sin textos incrustados y dos pistas de subtítulos editables. Ajusta el diseño antes del render final; no escales ni recortes una imagen ya aprobada para mover texto. Este método es compatible con cualquier agente capaz de componer y verificar video; no necesita un modelo de imagen ni créditos.

## 2. Perfiles de trabajo
Lienzo de referencia: 1080 × 1920, 9:16. Coordenadas desde la esquina superior izquierda, píxeles. Para otra resolución proporcional, escala x por ancho/1080 e y por alto/1920. Estos rectángulos son márgenes conservadores de diseño, no una garantía de la interfaz en todos los dispositivos.

| Perfil | Rectángulo seguro [x0,y0,x1,y1] | Ancla superior de texto narrativo | Ancla inferior orientativa de subtítulos hablados |
|---|---|---|---|
| Instagram Reels | [65,269,1015,1248] | (540,320) | (540,1130) |
| TikTok | [100,320,900,1350] | (500,405) | (500,1200) |

- Instagram: Meta recomienda reservar 14% arriba, 35% abajo y 6% a ambos lados en su guía de anuncios. Se adapta al formato orgánico como referencia conservadora. El área de abajo contiene descripción, cuenta y botones; en otros contextos también puede haber recortes de vista previa.
- TikTok: la guía oficial In-Feed indica que la zona depende de dimensiones, longitud de descripción y elementos interactivos, y proporciona plantillas. Los valores de la tabla son un **preset propio**, no medidas oficiales de TikTok. Reserva más espacio a la derecha para controles y abajo para descripción. Revisa el preview de la publicación y la plantilla vigente si el tipo de publicación cambia.
- Si el rostro o la acción ocupan la posición recomendada, desplaza el texto dentro del rectángulo seguro o reencuadra la composición antes de aprobar; nunca deformes ni cubras el sujeto.
- Texto hablado inferior: ancla por el borde inferior; texto narrativo superior: ancla por el borde superior. Comprueba la caja real, incluidas sombras y contorno. Los márgenes de seguridad tienen prioridad sobre la posición estética.

## 3. Subtítulos y legibilidad
- Máximo dos líneas por bloque como punto de partida; corta por unidades de sentido. Ajusta duración a lectura real y voz, nunca cortando una palabra.
- Usa tamaño visible a escala móvil (orientación inicial 56–72 px en 1080×1920, depende de métricas de fuente y motor). Contraste alto con contorno/sombra y sin recubrir un rostro.
- Centra dentro de la zona segura, no necesariamente del lienzo. Si el texto se sale, divide la frase o reduce tamaño solo si sigue siendo legible. Evita alineación pegada a botones.
- Prevé márgenes para nombre/descripcion, UI derecha y navegación superior. Simula las áreas tapadas durante la revisión. Las vistas previas de feed/perfil también pueden recortarse: si necesitas portada, verifica el recorte por separado.
- Revisa exactamente cada bloque de texto en el fotograma más desfavorable; el número de píxeles del ancla no es la caja visible. El helper opcional permite verificar los límites con coordenadas medidas del layout: `python scripts/validar_cajas.py --plataforma tiktok cajas.json`.

## 4. Render y QA
1. Bloquea encuadre, duración, movimientos, audio y cortes del máster.
2. Compón leyendas independientes por plataforma. Si el usuario corrige únicamente subtítulos, conserva plano y audio aprobados; reutiliza el máster sin textos o vuelve a componer desde las fuentes.
3. Exporta MP4 H.264, píxel yuv420p, tamaño vertical 1080×1920 salvo motivo, FPS constante coherente con la fuente, AAC estéreo cuando haya audio. No prometas detalle nativo por aumento de resolución.
4. Mide todas las cajas y haz revisión visual con un contacto de momentos clave más reproducción normal. Comprueba ortografía, ausencia de texto cortado y de superposición sobre interfaz o personaje; ajusta cada escena si procede. Verifica también duración y streams con ffprobe y decodificación limpia. Si no se cambió el audio, cópialo sin recodificar cuando sea compatible y comprueba hash de la pista.
5. Entrega archivos separados con nombres claros, e.g. `tema_Instagram_FHD.mp4` y `tema_TikTok_FHD.mp4`. No publiques hasta aprobación. Respeta los derechos de audio y material, y usa solo recursos autorizados. Una guía de anuncios no habilita música licenciada para pauta.

## Fuentes oficiales consultadas (2026-12-24)
- Meta, [Instagram Reels – especificaciones de video y zonas seguras](https://business-auth.facebook.com/business/ads-guide/update/video/instagram-reels/outcome-engagement).
- TikTok, [Auction In-Feed Ads – safe zone y plantillas oficiales descargables](https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads?lang=en).
- TikTok, [Creative best practices](https://ads.tiktok.com/resources/help/article/creative-best-practices?lang=en).
Estas guías son de anuncios; sirven como referencia conservadora, no como captura exacta de la interfaz orgánica. Consulta las fuentes vigentes y la vista previa del destino cuando cambie la interfaz.

Ejemplo de instrucción: «Crea un reel original vertical para Instagram y TikTok. Usa reels-distribucion; prepara una pista de texto por red, aplica zonas seguras a 1080×1920, comprueba cada caja y revisa una vista previa con UI antes de exportar los dos MP4. Conserva el máster limpio para futuros cambios».
