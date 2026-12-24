"""Valida cajas de texto en presets de reels; no verifica interfaz real ni oclusión del sujeto."""
import argparse
import json
import math
from pathlib import Path

PROFILES = {
    "instagram": (65, 269, 1015, 1248),
    "tiktok": (100, 320, 900, 1350),
}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plataforma", choices=PROFILES, required=True)
    parser.add_argument("archivo", type=Path, help='JSON: {"width":1080,"height":1920,"boxes":[{"id":"texto1","bbox":[x0,y0,x1,y1]}]}')
    opts = parser.parse_args()
    try:
        data = json.loads(opts.archivo.read_text(encoding="utf-8"))
        w, h = data["width"], data["height"]
        if not (isinstance(w, (int, float)) and isinstance(h, (int, float)) and w > 0 and h > 0 and abs(w / h - 9 / 16) < .003):
            raise ValueError("El lienzo debe ser vertical 9:16.")
        x0, y0, x1, y1 = PROFILES[opts.plataforma]
        limits = (x0*w/1080, y0*h/1920, x1*w/1080, y1*h/1920)
        boxes = data["boxes"]
        if not isinstance(boxes, list) or not boxes:
            raise ValueError("Se necesita al menos una caja medida.")
        issues = []
        for i, box in enumerate(boxes):
            coords = box["bbox"]
            if len(coords) != 4 or not all(isinstance(v, (int, float)) and math.isfinite(v) for v in coords):
                raise ValueError(f"Caja inválida: {i}")
            a,b,c,d = coords
            if not (a<c and b<d):
                raise ValueError(f"Caja vacía o invertida: {i}")
            if a < limits[0] or b < limits[1] or c > limits[2] or d > limits[3]:
                issues.append({"id": box.get("id", i), "bbox": coords})
        print(json.dumps({"plataforma":opts.plataforma,"area_segura":limits,"cajas":len(boxes),"fuera":issues,"valido":not issues},ensure_ascii=False))
        return 1 if issues else 0
    except (OSError, KeyError, TypeError, ValueError) as exc:
        parser.error(str(exc))

if __name__ == "__main__":
    raise SystemExit(main())
