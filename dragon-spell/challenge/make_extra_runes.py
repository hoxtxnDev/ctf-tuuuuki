#!/usr/bin/env python3
"""Genera las runas adicionales (guion bajo y digitos 0-9) en png_letters/.

El alfabeto original solo cubria A-Z, punto, coma, espacio y llaves. La flag
institucional DUOC{...} lleva digitos y guiones bajos, asi que se dibujan runas
nuevas con el mismo estilo: trazo grueso, ligeramente ondulado, sobre lienzo
transparente de 528x528. La semilla fija hace la generacion reproducible.
"""
import math
import random
from pathlib import Path

from PIL import Image, ImageDraw

SIZE = 528
SS = 4              # supersampling para suavizar bordes
WIDTH = 14          # grosor del trazo (px, escala 1x)
OUT = Path(__file__).parent / "png_letters"


def circle(cx, cy, rx, ry, n=48):
    pts = [(cx + rx * math.cos(2 * math.pi * i / n - math.pi / 2),
            cy + ry * math.sin(2 * math.pi * i / n - math.pi / 2)) for i in range(n + 1)]
    return pts


# Cada runa es una lista de trazos; cada trazo es una polilinea.
RUNES = {
    "Digit-0": [[(264, 60), (415, 255), (264, 450), (115, 255), (264, 60)]],                 # rombo
    "Digit-1": [circle(264, 255, 125, 185)],                                                  # ovalo
    "Digit-2": [[(264, 70), (410, 440), (120, 440), (264, 70)]],                              # triangulo
    "Digit-3": [[(130, 130), (400, 130)], [(130, 255), (400, 255)], [(130, 380), (400, 380)]],  # tres barras
    "Digit-4": [[(135, 110), (395, 110), (395, 400), (135, 400), (135, 110)]],                # cuadrado
    "Digit-5": [[(264, 60), (410, 200), (360, 440), (168, 440), (118, 200), (264, 60)]],      # pentagono
    "Digit-6": [[(130, 70), (400, 190), (130, 320), (400, 445)]],                             # zigzag
    "Digit-7": [[(150, 440), (285, 70)], [(270, 440), (405, 70)]],                            # dos diagonales
    "Digit-8": [[(190, 60), (190, 450)], [(340, 60), (340, 450)]],                            # dos barras verticales
    "Digit-9": [[(264, 60), (364, 160), (264, 260), (164, 160), (264, 60)], [(264, 260), (264, 450)]],  # rombo con tallo
    "Underscore": [[(130, 440), (400, 440)], [(264, 440), (264, 250)]],                       # base con tallo
}


def wobble(points, rng):
    """Subdivide cada segmento y agrega ruido suave perpendicular (trazo a mano)."""
    out = []
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        length = math.hypot(x1 - x0, y1 - y0)
        steps = max(2, int(length / 35))
        nx, ny = (-(y1 - y0) / length, (x1 - x0) / length) if length else (0, 0)
        for i in range(steps):
            t = i / steps
            off = (rng.uniform(-2.2, 2.2) if i else rng.uniform(-3, 3)) * min(1.0, length / 40)
            out.append((x0 + (x1 - x0) * t + nx * off, y0 + (y1 - y0) * t + ny * off))
    out.append((points[-1][0] + rng.uniform(-3, 3), points[-1][1] + rng.uniform(-3, 3)))
    return out


def render(strokes, seed):
    rng = random.Random(seed)
    img = Image.new("L", (SIZE * SS, SIZE * SS), 0)
    d = ImageDraw.Draw(img)
    for stroke in strokes:
        pts = wobble(stroke, rng)
        w = int((WIDTH + rng.uniform(-1.5, 1.5)) * SS)
        scaled = [(x * SS, y * SS) for x, y in pts]
        d.line(scaled, fill=255, width=w, joint="curve")
        r = w / 2
        for x, y in (scaled[0], scaled[-1]):       # puntas redondeadas
            d.ellipse((x - r, y - r, x + r, y + r), fill=255)
    mask = img.resize((SIZE, SIZE), Image.LANCZOS)
    out = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    out.putalpha(mask)
    return out


def main():
    for i, (name, strokes) in enumerate(RUNES.items()):
        render(strokes, seed=1000 + i).save(OUT / f"{name}.png")
        print("escrito", OUT / f"{name}.png")


if __name__ == "__main__":
    main()
