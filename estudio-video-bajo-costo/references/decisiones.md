# Matriz de decisiones: hardware y presupuesto

Estas categorías son **orientativas**, no mínimos oficiales. Comprueba el hardware real y recursos libres; cada motor tiene requisitos de versión específicos. El objetivo es elegir el menor coste operativo compatible con el efecto creativo.

| Perfil orientativo | Ruta de entrada | Qué evitar al principio |
|---|---|---|
| CPU, 8–12 GB RAM, sin VRAM dedicada | HTML/SVG/canvas/FFmpeg, grabación de voz y subtítulo manual; un render worker; 540p/720p | modelos de video grandes, 3D denso, multitarea y resolución 4K |
| CPU con 16 GB RAM, iGPU o gráfica modesta | 2D determinista 720/1080 según complejidad, audio/transcripción tiny CPU, 3D de baja complejidad si funciona | render largo sin piloto; instalar varios motores solapados |
| GTX 1650 4 GB o equivalente, 16/32 GB RAM | 2D y 3D EEVEE simplificado; difusión pequeña opcional con offload y prueba corta | asumir 1080p nativo generativo, varios modelos cargados, exportar 48 fps como solución mágica |
| GPU 6–8 GB y 16/32 GB RAM | mismo núcleo; probar mayor detalle o duración gradualmente; control de pose/lineart si ayuda | extrapolar benchmarks de otra GPU; actualizar entorno probado por defecto |
| GPU de mayor memoria | elegir por toma; experimentar con mayor complejidad solo si tiene sentido | gastar tiempo/recursos sin un efecto creativo medible |

Recomendación de espacio orientativa: 15–25 GB libres para dependencias 2D, caché y exportaciones pequeñas; 20–30 GB adicionales para exploración generativa pequeña, según modelo. Si no caben, optar por la ruta 2D. Mantener registro de modelo, semilla, resolución nativa, upscale, GPU, picos medidos, tiempo y número de intentos.

## Equipo de referencia verificado

Inventario comprobado el 23 de diciembre de 2026 mediante consulta del sistema y NVIDIA-SMI:

- Intel Core i5-10300H (2,50 GHz base; 4 núcleos físicos y 8 hilos).
- 32 GB RAM instalada; 31,8 GiB disponibles para el sistema.
- NVIDIA GeForce GTX 1650; 4096 MiB VRAM dedicada; driver 621.01.
- SSD físico de 512 GB y SSD físico de 500 GB nominales. Unidad de trabajo C: con 130,7 GiB libres en la revisión (valor variable, no mínimo).
- Windows 11 Home Single Language de 64 bits, versión de sistema 10.0.26300.

### Configuraciones de entrada que recomendamos

| Ruta | CPU / RAM sugerida | GPU | Disco libre sugerido | Alcance |
|---|---|---|---|---|
| Prototipo económico | 4 núcleos / 8–12 GB | Integrada o ninguna dedicada | 20–30 GB | Probar HTML/SVG y montaje básico 540–720p, un trabajo cada vez. No validado con 8 GB. |
| Estudio local recomendado | 4 núcleos o más / 16 GB | No imprescindible para 2D | 30–50 GB | Reels 2D, gráficos, narración, FFmpeg y subtítulos ligeros. |
| Producción híbrida y 3D moderado | 4–6 núcleos o más / 32 GB | 4 GB VRAM (como GTX 1650) | 60–100 GB | 2D/EEVEE moderado, Earshot CPU, modelos locales pequeños opcionales y montaje selectivo. |
| Generación local con más margen | 6 núcleos o más / 32 GB | 8 GB VRAM o más | 100 GB o más, según pesos y caché | Probar resoluciones/duraciones superiores de forma escalonada sin garantizar rendimiento. |

Estos rangos son recomendaciones de planificación, no requisitos oficiales ni garantías. El modelo elegido y los recursos libres condicionan el resultado. Una GPU con más VRAM no resuelve por sí sola anatomía, continuidad o calidad narrativa. Para la ruta híbrida, el servicio externo puede tener límites y costes; solo se usa con autorización previa.

## Pruebas históricas de referencia (no promesas)
- GTX 1650 4 GB: prueba 2D/HyperFrames estricta 5 s, 720x1280, 30 fps y AAC; 150 cuadros, sin alertas del render, ~11 s de procesamiento en esa prueba.
- LTX 2B/FP8 + T5 FP8, ComfyUI portable: muestra de 5 s, 288x512 nativo/16 fps tardó unos 143 s (pico total VRAM de 2.927 MiB); otra prueba 384x672 tardó ~257 s y pico 3.520 MiB. Las características internas de la toma no son idénticas.
- El upscale puede producir un archivo 720/1080, pero no establece detalle original. La animación generativa presentó problemas en manos y giros; se prefirió composición por capas de manera selectiva.
- Blender 3D mejora cuando se modelan articulaciones, pesos, mirada y trayectorias; una colección de formas sin rig no equivale a animación natural.
- Ruta híbrida: pruebas de video local versus modelos externos permitieron mejor textura/riqueza de movimiento en algunas tomas, no una garantía de superioridad para cada plano.

## Selección por intención
- Explicativo, tipografía, gráficos, estadísticas y software: 2D determinista. Personaje actuando, no estética de diapositivas por sistema.
- Mascota original, relato, escenario narrativo: 2D por capas o rig 3D; elegir según anatomía/estilo.
- Giro complejo, actuación o escena cinematográfica: diseñar y probar primero localmente; difusión o servicio externo solo si el usuario lo permite y el beneficio está justificado.
- Vídeo de voz: voz propia/local cuando sea posible; Edge TTS opcional y online.
- Corto para móviles: reduce bitrate antes de alterar relato, preserva máster; revisa artefactos.

## Control de presupuesto
Distingue dinero **nuevo** de suscripciones/beneficios existentes. Software con descarga gratuita no significa servicio ilimitado ni derecho indiscriminado de uso comercial. Antes de cualquier acción con coste de créditos registra:
`proveedor / modelo / resolución / segundos / salidas / precio mostrado / créditos disponibles / máximo autorizado / coste real / segundos útiles`.
Si coste por segundo útil = créditos gastados / segundos aprobados, registra también los intentos descartados. Nunca compares unidades de créditos de distintos proveedores como si fueran moneda igual. No hay compra adicional, publicación ni subida de material privado sin autorización correspondiente. Montaje, subtítulos y QA locales por defecto.
