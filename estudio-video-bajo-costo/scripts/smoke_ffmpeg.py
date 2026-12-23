#!/usr/bin/env python3
"""Prueba técnica local FFmpeg: 3 segundos, 720x1280/30fps, video y audio sintéticos."""
import argparse
import json
from pathlib import Path
import subprocess
import shutil

def run(cmd):
    return subprocess.run(cmd, check=True, text=True, capture_output=True)
def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--destino", type=Path, default=Path("local"))
    parser.add_argument("--ffmpeg", default=shutil.which("ffmpeg"))
    parser.add_argument("--ffprobe", default=shutil.which("ffprobe"))
    args = parser.parse_args()
    if not args.ffmpeg or not args.ffprobe:
        parser.error("Se requieren FFmpeg y FFprobe en PATH o como argumentos.")
    dest = args.destino.expanduser().resolve()
    dest.mkdir(parents=True, exist_ok=True)
    video = dest / "prueba-tecnica.mp4"
    report = dest / "prueba-tecnica.json"
    if video.exists() or report.exists():
        parser.error("Ya existe resultado. Selecciona otra carpeta.")
    run([args.ffmpeg, "-hide_banner", "-loglevel", "error", "-n",
         "-f", "lavfi", "-i", "testsrc2=size=720x1280:rate=30:duration=3",
         "-f", "lavfi", "-i", "sine=frequency=440:sample_rate=48000:duration=3",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "veryfast",
         "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", str(video)])
    data = json.loads(run([args.ffprobe, "-v", "error", "-show_streams", "-show_format",
                           "-of", "json", str(video)]).stdout)
    v = next(s for s in data["streams"] if s["codec_type"] == "video")
    a = next(s for s in data["streams"] if s["codec_type"] == "audio")
    run([args.ffmpeg, "-hide_banner", "-v", "error", "-xerror", "-i", str(video),
         "-f", "null", "-"])
    checks = {"video_h264":v["codec_name"]=="h264","resolucion":(v["width"],v["height"])==(720,1280),
              "fps":v["r_frame_rate"]=="30/1","cuadros":int(v["nb_frames"])==90,
              "audio_aac":a["codec_name"]=="aac","audio_hz":int(a["sample_rate"])==48000,
              "duracion":abs(float(data["format"]["duration"])-3)<0.15,"decodifica":True}
    payload = {"archivo":video.name,"checks":checks,"duracion_s":float(data["format"]["duration"]),
               "bytes":int(data["format"]["size"]),"nota":"Prueba de streams sintéticos, no prueba estética ni certificación de motor IA."}
    report.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(payload, ensure_ascii=True, indent=2))
    if not all(checks.values()):
        raise SystemExit(1)
if __name__ == "__main__":
    main()
