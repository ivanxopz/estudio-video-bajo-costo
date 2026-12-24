# Manual reproducible de instalación

## Alcance
Este manual usa Windows 11 x64 como entorno de referencia. El enfoque es portable; Linux/macOS necesitan adaptar rutas, ejecutables y dependencias. Una instalación nueva no está certificada en todas las máquinas. La ruta 2D es el punto de partida, no el modelo generativo.

## Equipo de referencia verificado

El procedimiento probado corresponde a un Intel i5-10300H (4 núcleos, 8 hilos), 32 GB RAM (31,8 GiB utilizables), GTX 1650 con 4 GB VRAM, dos SSD de 512 y 500 GB nominales, Windows 11 Home x64. Para iniciar con 2D y audio básico recomendamos 16 GB RAM, CPU de 4 núcleos y SSD con 30 GB libres; una GPU dedicada no es imprescindible. Para 3D moderado y módulos opcionales, apuntar a 32 GB RAM y 60–100 GB libres. Los equipos de menor capacidad requieren una prueba de humo; no se han certificado. Consulta [perfiles y pruebas](decisiones.md).

### Etapa A · revisar antes de instalar
Desde PowerShell, en una carpeta elegida:

```powershell
Get-CimInstance Win32_ComputerSystem | Select-Object TotalPhysicalMemory
Get-CimInstance Win32_Processor | Select-Object Name,NumberOfCores
Get-PSDrive -PSProvider FileSystem | Select-Object Name,Free
Get-Command python,node,npm.cmd,ffmpeg,ffprobe,git -ErrorAction SilentlyContinue | Select-Object Name,Source
nvidia-smi     # solo cuando NVIDIA y su utilidad estén instalados
```

No tomes valores de memoria gráfica compartida como VRAM dedicada. Si otro proceso usa la GPU, mide libre y no lo cierres. Define un presupuesto de disco, tiempo y créditos; evita instalaciones globales, reemplazos de entornos existentes y cambios de PATH innecesarios.

### Etapa B · herramientas mínimas
Instala únicamente lo que falte desde estas fuentes (revisar versiones y requisitos actuales):
- [Python para Windows](https://www.python.org/downloads/windows/): entorno probado 3.12.x.
- [Node.js](https://nodejs.org/en/download): Node 22.22.0 probado localmente en el motor aislado; npm. Si usas versión mantenida distinta, prueba antes.
- [FFmpeg](https://ffmpeg.org/download.html) y FFprobe; Windows build de referencia 9.1, no requisito de versión exacta. Comprobar disponibilidad de encoder libx264/AAC.
- Agente compatible con skills (por ejemplo Codex, con una cuenta propia y permisos limitados); no se requiere API key para ejecutar los renders locales ya preparados.
- Git es opcional para versionar/revisar. [Git](https://git-scm.com/downloads).

Verifica:

```powershell
python --version
node --version
npm.cmd --version
ffmpeg -version
ffprobe -version
ffmpeg -hide_banner -encoders
```

En Windows, npm.cmd evita que la política de scripts de PowerShell afecte a npm.ps1. Si FFmpeg no está en PATH, utiliza la ruta a su ejecutable dentro de tu carpeta de herramientas o ajusta PATH solo para la sesión. No copies rutas privadas o globales de otra persona. Si un ejecutable falla, diagnostica primero.

### Etapa C · crear estudio
Copia la carpeta de skill a la ubicación compatible de tu agente, siempre como carpeta íntegra. Desde la raíz de este repositorio:

```powershell
python estudio-video-bajo-costo/scripts/crear_estudio.py --destino "C:\Videos\MiEstudio"
python estudio-video-bajo-costo/scripts/crear_estudio.py --destino "C:\Videos\MiEstudio" --crear
```

El script no instala componentes, no descarga ni modifica nombres existentes. Si el destino no es nuevo, respeta sus contenidos. El estudio separa referencias/licencias, guiones/storyboard, assets, episodios, renders, reservorio, registros y dependencias descartables.

### Etapa D · motor local 2D
Se proporciona una instantánea de manifiesto npm y lockfile de una configuración comprobada. En una carpeta de entorno separada (copia los dos manifiestos desde `entorno-node`; si ya hay un package.json con contenido, no lo sustituyas):

```powershell
Set-Location "<ruta-del-repositorio>\entorno-node"
npm.cmd ci
$env:DO_NOT_TRACK = '1'
$env:HYPERFRAMES_TELEMETRY_DISABLED = '1'
$node = '.\node_modules\node\bin\node.exe'
$cli = '.\node_modules\hyperframes\bin\hyperframes.mjs'
& $node $cli --version
& $node $cli doctor
```

`npm ci` accede a internet y ejecuta scripts de instalación de paquetes; revisa package-lock y los términos antes. La instantánea bloquea paquetes principales y transitivos, pero no el sistema operativo, navegador ni drivers. Incluye Node 22.22.0 aislado, GSAP 3.13.0, HyperFrames 0.10.58. Verifica que el agente no active render en nube ni cuentas externas. Si falta el navegador y el usuario autoriza descargarlo, la versión probada admite `& $node $cli browser ensure`; revisa `--help`. [HyperFrames](https://github.com/heygen-com/hyperframes) [GSAP](https://github.com/greensock/GSAP). No introduzcas plugins no revisados.

Para una composición compatible con el motor (carpeta independiente con index.html, assets y timeline renderizable), usa:

```powershell
& $node $cli render "<ruta-composicion>" --output "<ruta-estudio>\renders\prueba-v01.mp4" --fps 30 --workers 1 --no-browser-gpu --quality looks --strict
```

Esta sintaxis pertenece a la versión histórica; confirma capacidad en la versión instalada. Crea primero una composición de 5 s original, comprueba el movimiento, color, safe zones, audio y log de render. Verifica el resultado con FFprobe y FFmpeg. Un motor ya instalado distinto puede usarse si satisface el mismo QA.

### Etapa E · audio y subtítulos opcionales
Desde el directorio del estudio (no desde el Python embebido de ComfyUI):
```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip --version
.\.venv\Scripts\python.exe -m pip install "edge-tts==7.4.2" "faster-whisper==1.2.1"
```

Las versiones son de referencia; consulta disponibilidad de ruedas y compatibilidad. No es un lock transitive. Puedes omitir ambas si grabas voz y escribes subtítulos manualmente. [edge-tts](https://github.com/rany2/edge-tts) usa un servicio externo cuyo acceso y condiciones pueden cambiar; no enviar contenido sensible ni prometer disponibilidad ilimitada. [faster-whisper](https://github.com/SYSTRAN/faster-whisper) permite usar el modelo tiny multilingüe en CPU/int8: descarga de pesos por separado, con permiso. Transcribe y corrige, verifica tiempos y acentos. El motor de voz no debe imitar personas reales sin consentimiento correspondiente.

### Etapa F · módulos opcionales, no todos a la vez
- **Blender**: instala/extrae edición compatible desde [blender.org](https://www.blender.org/download/); 5.2.5 portátil fue la versión usada en la referencia. Usa EEVEE o render simplificado, escenas pequeñas, proxies, cámara y huesos/weights. Confirma `blender --version` (o ruta del exe); valida una escena aislada. [Blender MCP](https://github.com/ahujasid/mcp-for-blender) es un complemento comunitario distinto de Blender. Revisa sus instrucciones, fija una versión y configúralo solo en localhost si el agente lo soporta. No requiere abrir puertos públicos; no actives funciones externas o de pago. Prueba una consulta/escena nueva sin tocar proyectos reales. Verificado el 23-12-2026: Blender MCP 2.7.0 (commit ed60f22a78d1a30e57178622092dcb6bda0fa9e6), Blender 5.2.5 y socket local 127.0.0.1:9876 leyendo una escena de prueba Cubo/Luz/Cámara. Instalado en venv aislado; sin premium ni telemetría.
- **yt-dlp**: [repositorio](https://github.com/yt-dlp/yt-dlp); permite obtener material que tienes permiso de conservar/analizar respetando acceso y condiciones. No utilizar cookies, sesiones ni métodos de evasión sin autorización y permiso del proveedor; no publicar clips ajenos. Revisa dependencias y `yt-dlp --version` antes de usar. Verificado yt-dlp 2026.12.12: ejecutable y extractores de Instagram/TikTok/YouTube disponibles; no se probó download con login.
- **Earshot**: [repositorio](https://github.com/Leonxlnx/earshot); no instalar homónimos de PyPI. Revisar código, dependencias y revisión antes de instalar una URL Git o clonar. Usa venv separado y extras mínimos de acuerdo con el proyecto (generación, medición, MCP o escucha). Earshot MCP >=2 y Blender MCP >=1.26,<2 son incompatibles en un mismo entorno. La base funciona con CPU; la escucha tiene modelos adicionales y ocupa disco. No habilites API de pago ni descargues modelos si no se autorizan. Prueba un WAV y su sincronía; no reemplaza biblioteca musical. Verificado 23-12-2026: Earshot 1.0.0 (commit 613c86743cc912c1dbbbf7a8c54ac472184b5b05), Torch 2.16.0+cpu y pip check OK. Efecto de puerta rechinante WAV 3,022 s, -19,7 LUFS integrados y -1,0 dBTP medidos. MCP registrado: inicialización y listado de 20 herramientas verificados; FFmpeg/FFprobe localizados mediante wrapper. Modelos CLAP/AST descargados en safetensors y caché confirmada. Reconocimiento offline de la muestra: CLAP identificó puerta rechinante (z +4,8) y madera (z +3,1); AST produjo también etiquetas incongruentes. No garantiza clasificar correctamente todos los audios: combinar medición, escucha humana y verificación de sincronía.
- **ComfyUI/LTX**: solo cuando la toma necesita difusión y el equipo tiene recursos. [ComfyUI v0.49.0](https://github.com/Comfy-Org/ComfyUI/releases/tag/v0.49.0) y [LTX Video](https://huggingface.co/Lightricks/LTX-Video). Configuración documentada: Windows portable CUDA 12.6, GTX 1650 4 GB, LTX 2B Distilled FP8 + T5 FP8 (aprox. 9,62 GB en pesos). Descarga tras revisar licencia, tamaño y compatibilidad. Usa el Python embebido y servidor local únicamente; no mezclar PyTorch con el venv de audio. En el equipo original funcionaron `--listen 127.0.0.1 --port 18188 --disable-all-custom-nodes --disable-api-nodes --lowvram --cpu-vae` junto al resto de argumentos de su runtime; consulta `main.py --help` antes de reproducir, pues el conjunto depende de versión. Prueba un flujo oficial de 2–5 s, comprueba resolución nativa, movimiento y pico de GPU antes de escalar. No instalar Wan/otros modelos pesados por defecto.
- **Control de dibujo y reescalado**: ControlNet Lineart/OpenPose e imgutils en el entorno generativo ayudan a contornos/poses; Real-ESRGAN ncnn/Vulkan puede reescalar tras evaluar el resultado. [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN). Modelos y licencias separados. No inventan continuidad ni resolución nativa.
- **Flow/Omni/Veo/Nano Banana**: opcional para un usuario con acceso legítimo ya disponible. No se incluye ejecutable, no contratar ni habilitar por instalar la skill. Consulta sesiones y precios vigentes, cuenta créditos aprobados. Manual del flujo: [produccion.md](produccion.md).
- **Remotion / otros motores**: alternativa a la ruta HTML para composiciones React; revisa licencia y límites de uso del motor en [Remotion](https://www.remotion.dev/). No instalar si HyperFrames/FFmpeg cubren la tarea.

### Etapa G · validar antes de crear un reel
Desde el repositorio, crea una prueba sintética local de 3 s (sin internet; requiere FFmpeg en PATH y Python):
```powershell
python estudio-video-bajo-costo/scripts/smoke_ffmpeg.py --destino local
python estudio-video-bajo-costo/scripts/validar_skill.py
```
`smoke_ffmpeg.py` genera señal audiovisual de prueba, no una producción creativa. Requiere FFmpeg/FFprobe, libx264 y AAC. Si ya existe el resultado, no lo sobrescribe; elige una nueva carpeta. Consulta [qa.md](qa.md). Los archivos locales no deben publicarse. Para comprobar la skill como tal, crea una composición HyperFrames/Blender original pertinente al equipo, genera la exportación, verifica la reproducción y registra los resultados; la prueba sintética no certifica esos motores.

## Si el entorno falla
- `nvidia-smi` falla: no concluyas que el PC no sirve; utiliza ruta CPU/2D.
- FFmpeg no encuentra encoder o exe: comprueba versión/build/path, no reemplaces hasta entenderlo.
- `doctor` indica navegador ausente: verifica y autoriza descarga, sin activar nube.
- Modelo no cabe: reduce resolución/duración, CPU/offload donde sea compatible; no repetir a ciegas.
- Arte rígido: añade poses útiles y articulaciones, no confundir interpolar con animar.
- No hay audio: inspecciona streams primero; si hay audio, comprueba niveles y reproducción.
- Instalación interrumpida: verifica destino y log antes de repetir. Documenta estado exacto, desde qué versión y qué queda bloqueado.


## Módulos opcionales de contenido, marketing y motion
Para añadir las skills verificadas en v0.1.3, consulta [skills-externas.md](skills-externas.md). Instala solo las necesarias, sin sustituir las instaladas y sin ejecutar scripts de terceros durante la copia. Los motores, APIs y paquetes de componentes tienen requisitos y licencias independientes.
