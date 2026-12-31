#!/usr/bin/env python3
"""Optimiza los assets del taller para la custom view de Notion.

- Convierte cada tira de animación (N cuadros de 512x512 en fila) en una
  cuadrícula WebP de COLUMNAS columnas con cuadros de TAM px.
- Convierte el fondo, la capa del escritorio y los pergaminos a WebP.
- Escribe assets/agentes/manifest.json con las rutas nuevas, la cuadrícula
  y la escala/ancla ajustadas al nuevo tamaño de cuadro.

Uso: python3 scripts/optimizar_sprites.py
Las tiras PNG originales no se modifican: el script siempre parte de ellas.
"""
import json
import math
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parent.parent
ASSETS = RAIZ / "assets"
AGENTES = ASSETS / "agentes"
MANIFEST = AGENTES / "manifest.json"
ORIGINAL = AGENTES / "manifest_original.json"

TAM_ORIGEN = 512
TAM = 256
COLUMNAS = 6
CALIDAD = 82
MAX_LADO = 2048

# Posición de la capa frontal del Maestro sobre el fondo de 2048 px.
CAPA_MAESTRO = {"archivo": "capas/escritorio_maestro.webp", "x": 800, "y": 1000}


def a_webp(origen: Path, destino: Path, calidad: int = CALIDAD) -> None:
    im = Image.open(origen)
    im = im.convert("RGBA") if "A" in im.getbands() else im.convert("RGB")
    im.save(destino, "WEBP", quality=calidad, method=6)


def tira_a_cuadricula(origen: Path, destino: Path, cuadros: int) -> tuple[int, int]:
    tira = Image.open(origen).convert("RGBA")
    filas = math.ceil(cuadros / COLUMNAS)
    ancho, alto = COLUMNAS * TAM, filas * TAM
    if max(ancho, alto) > MAX_LADO:
        raise ValueError(f"{destino.name}: {ancho}x{alto} supera {MAX_LADO}px")
    hoja = Image.new("RGBA", (ancho, alto), (0, 0, 0, 0))
    for i in range(cuadros):
        cuadro = tira.crop((i * TAM_ORIGEN, 0, (i + 1) * TAM_ORIGEN, TAM_ORIGEN))
        cuadro = cuadro.resize((TAM, TAM), Image.LANCZOS)
        hoja.paste(cuadro, ((i % COLUMNAS) * TAM, (i // COLUMNAS) * TAM))
    hoja.save(destino, "WEBP", quality=CALIDAD, method=6)
    return filas, ancho * alto * 4


def main() -> None:
    if not ORIGINAL.exists():
        ORIGINAL.write_text(MANIFEST.read_text(encoding="utf-8"), encoding="utf-8")
    manifest = json.loads(ORIGINAL.read_text(encoding="utf-8"))
    factor = TAM_ORIGEN / TAM
    memoria = 0

    for nombre, p in manifest.items():
        p["ancla_sprite"] = {k: round(v / factor, 1) for k, v in p["ancla_sprite"].items()}
        p["escala"] = round(p["escala"] * factor, 4)
        base = AGENTES / nombre / "base.png"
        if base.exists():
            img = Image.open(base).convert("RGBA").resize((TAM, TAM), Image.LANCZOS)
            img.save(AGENTES / nombre / "base.webp", "WEBP", quality=CALIDAD, method=6)
            p["base"] = f"{nombre}/base.webp"
        for anim in p["animaciones"].values():
            origen = AGENTES / anim["archivo"]
            destino = origen.with_suffix(".webp")
            filas, bytes_ram = tira_a_cuadricula(origen, destino, anim["cuadros"])
            memoria += bytes_ram
            anim["archivo"] = anim["archivo"].rsplit(".", 1)[0] + ".webp"
            anim["columnas"] = COLUMNAS
            anim["filas"] = filas
            anim["tamano_cuadro"] = TAM
        if nombre == "maestro":
            p["capa_frontal"] = CAPA_MAESTRO

    a_webp(ASSETS / "taller.png", ASSETS / "taller.webp", 88)
    a_webp(ASSETS / "capas" / "escritorio_maestro.png", ASSETS / "capas" / "escritorio_maestro.webp")
    for pergamino in ("pergamino", "pergamino_bloqueado"):
        a_webp(ASSETS / "objetos" / f"{pergamino}.png", ASSETS / "objetos" / f"{pergamino}.webp")

    MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    build = [ASSETS / "taller.webp", ASSETS / "capas" / "escritorio_maestro.webp"]
    build += list((ASSETS / "objetos").glob("*.webp")) + list(AGENTES.glob("*/*.webp"))
    peso = sum(f.stat().st_size for f in build)
    print(f"Assets para el build: {len(build)} archivos, {peso / 1e6:.1f} MB")
    print(f"Memoria si se cargan todas las animaciones a la vez: {memoria / 1e6:.0f} MB")


if __name__ == "__main__":
    main()
