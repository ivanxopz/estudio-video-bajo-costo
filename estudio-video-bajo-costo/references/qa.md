# Protocolo de aseguramiento de calidad

## Antes de renderizar
- [ ] Derechos y alcance: referencias propias/licenciadas, no publicar sin aprobación.
- [ ] Guion y storyboard: cada toma tiene acción, tiempo y enlace; duración cabe con voz y pausas reales.
- [ ] Identidad y estilo aprobados; fondo/cámara y paleta propuestos; resolución/frames elegidos por intención.
- [ ] Presupuesto, modelos y descarga autorizados; muestra corta primero.
- [ ] Salida no sobrescribe nada; reservar versión anterior.

## Después de renderizar
- Mira reproducción normal y segundos críticos; en acción usa intervalos de 0,25 s en la revisión (no es el FPS) y cuadro a cuadro donde haya defectos.
- Comprueba siluetas, ojos/manos/patas/cola, oclusiones, proporciones, contactos, trayectoria, respuesta del personaje, escala, orientación de pantalla y fondo. Prohibir falsos solapamientos, transparencia accidental y deformación del fondo. Si cuadro roto o salto temporal, registra momento exacto y tramo.
- Subtítulos: correspondencia con las palabras, ortografía, legibilidad/contraste, zonas seguras reales de la plataforma; no tapar rostro o acciones.
- Audio: pista presente, voz inteligible, música/effects equilibrados, pausas, sincronización, ausencia de saltos y clipping. Para narrados, referencia de trabajo ~-13 a -16 LUFS integrados y pico verdadero ≤ -1,5 dBTP. Ajustar al género y plataforma; no es requisito universal ni sustituye escuchar. Si se requiere audio presente, archivo mudo falla aunque lo demás pase; si el silencio era intencional, registrar.
- Exportación vertical 9:16 normalmente 720x1280 o 1080x1920; 24 fps narrativo, 30 fps explicativo/animación frecuente, 48 fps si hay movimientos genuinos o interpolación útil y comprobada. H.264 / yuv420p y AAC preferibles para compatibilidad. Decidir bitrate según duración, detalle y destino. No vender píxeles duplicados como detalle nativo.

## Medir archivo (Windows)
```powershell
ffprobe -v error -show_entries "stream=codec_type,codec_name,width,height,r_frame_rate,nb_frames,sample_rate,channels:format=duration,size" -of json "video.mp4"
ffmpeg -hide_banner -v error -xerror -i "video.mp4" -f null NUL
ffmpeg -hide_banner -i "video.mp4" -vn -af ebur128=peak=true -f null NUL
ffmpeg -hide_banner -i "video.mp4" -vn -af volumedetect -f null NUL
```
Unix: sustituir NUL por /dev/null. La prueba de decodificación descubre errores de streams, no errores visuales de composición. Para obtener una hoja de contacto de cada segundo, ajusta fps y escala (en carpeta nueva):
```powershell
ffmpeg -i "video.mp4" -vf "fps=1,scale=180:-1,tile=5x4" -frames:v 1 "contacto.png"
```
Este comando produce solo primera hoja (máximo 20 s); para escenas largas, obtener hojas por tramos con -ss y -t o imágenes por segundo. No publicar las hojas que contienen material privado.

## Ficha de una producción
```text
Proyecto, propósito, público, versión, fecha:
Ruta de producción y herramientas/versiones:
Autorización y derechos de fuentes:
Guion, storyboard, identidad y animatic:
Hardware y configuración:
Resolución nativa -> exportada, duración, FPS:
Vídeo/audio/codecs/frame count:
Tiempo de render; pico RAM/VRAM solo si medidos:
Créditos: máximo autorizado / consumidos / segundos útiles:
Resultado a velocidad normal y cuadros críticos:
Audio: loudness, peak, escucha:
Defecto observado, momento, causa comprobada o hipótesis:
Corrección propuesta y comparación:
Aprobación expresa / versión que se conserva:
Estado: aprobado / corregir / pendiente (motivo):
```

**Cierre**: no ocultar defectos, no prometer métricas de éxito social. Entrega simple: MP4 principal y enlace/carpeta visible, máster y fuentes aparte. Si el destino tiene límite, ofrece copia comprimida claramente identificada conservando el máster (no confundir compresión con mejora).
