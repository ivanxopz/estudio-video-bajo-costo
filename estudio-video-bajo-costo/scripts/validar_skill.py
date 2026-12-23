#!/usr/bin/env python3
"""Validación offline y portable de la estructura; no prueba decisiones de un agente."""
from pathlib import Path
import re
import json

skill = Path(__file__).resolve().parent.parent
repo = skill.parent
def main():
    entry = (skill / "SKILL.md").read_text(encoding="utf-8")
    m = re.match(r"^---\s*\nname: ([a-z0-9-]{1,64})\ndescription: (.+)\n---\s*\n", entry)
    assert m and m.group(1) == skill.name, "Frontmatter o nombre incorrecto"
    assert len(m.group(2)) <= 1024, "Descripción demasiado extensa"
    required = ("README.md", "LICENCIA-PROPUESTA.md", "CONTRIBUIR.md", ".gitignore",
                "entorno-node/package.json", "entorno-node/package-lock.json")
    for filename in required:
        assert (repo / filename).is_file(), f"Falta {filename}"
    for ref in ("instalacion.md","decisiones.md","produccion.md","qa.md","catalogo.md","dependencias.json"):
        assert (skill / "references" / ref).is_file(), f"Falta {ref}"
    for p in [repo / filename for filename in required if filename.endswith(".md")] + list(skill.rglob("*.md")):
        content = p.read_text(encoding="utf-8")
        for target in re.findall(r"\]\(([^()\s]+)\)", content):
            if target.startswith(("https://","http://","#","mailto:")):
                continue
            assert (p.parent / target.split("#")[0]).exists(), f"Enlace interno roto: {p.name}: {target}"
        assert not re.search(r"C:\\Users\\[^\\\s]+", content), f"Ruta personal en {p.name}"
    manifest = json.loads((skill / "references/dependencias.json").read_text(encoding="utf-8"))
    assert manifest["base"] and manifest["opcionales"]
    lock = json.loads((repo / "entorno-node/package-lock.json").read_text(encoding="utf-8"))
    pkg = json.loads((repo / "entorno-node/package.json").read_text(encoding="utf-8"))
    assert lock["packages"][""]["dependencies"] == pkg["dependencies"], "Lock no corresponde al manifiesto"
    for val in lock["packages"].values():
        if val.get("resolved"):
            assert val["resolved"].startswith("https://registry.npmjs.org/"), "Resolución externa inesperada"
    print("OK: estructura, frontmatter, enlaces internos, catálogo y manifiesto npm.")
if __name__ == "__main__":
    main()
