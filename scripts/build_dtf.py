#!/usr/bin/env python3
"""Prepara las fotos de las plantillas transfer DTF para la web.

  python scripts/build_dtf.py         todo: JPEG desde los escaneos y despues las versiones WebP
  python scripts/build_dtf.py webp    solo las versiones WebP, desde los JPEG que ya hay en img/dtf/

Entrada: escaneos en design/dtf/<REFERENCIA>.jpg (por ejemplo JN014.jpg).
         Si no hay escaneo, vale la imagen limpia de la hoja (por ejemplo la
         del post de Instagram) en design/dtf/ig/<REFERENCIA>.jpg.
Salida:  img/dtf/<REFERENCIA>.jpg              600 x 849, para la tarjeta
         img/dtf/<REFERENCIA>-grande.jpg       1300 x 1839, para la ventana de detalle
         img/dtf/mini/<REFERENCIA>-480.webp    para la tarjeta en el movil (pesa menos de la mitad)
         img/dtf/mini/<REFERENCIA>-600.webp    para la tarjeta en pantallas densas

Recorta el borde gris del escaner y deja todas las hojas con la misma
proporcion (A4). Las imagenes de design/dtf/ig/ no se recortan: se centran
sobre blanco hasta la proporcion A4. El escaneo manda si existen los dos. Despues hay que ejecutar scripts/sync_transfers.py.
Necesita Pillow.
"""
import sys
from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "design" / "dtf"
OUT = ROOT / "img" / "dtf"
MINI = OUT / "mini"
SIZES = {"": (600, 849), "-grande": (1300, 1839)}
WEBP_WIDTHS = (480, 600)   # los mismos anchos que busca scripts/sync_transfers.py


def build_jpegs():
    OUT.mkdir(parents=True, exist_ok=True)
    for path in sorted(SRC.glob("*.jpg")):
        im = Image.open(path).convert("RGB")
        w, h = im.size
        im = im.crop((round(w * .035), round(h * .012), round(w * .975), round(h * .99)))
        for suffix, size in SIZES.items():
            ImageOps.fit(im, size, Image.LANCZOS).save(
                OUT / f"{path.stem}{suffix}.jpg", quality=82, optimize=True, progressive=True)
        print(path.stem)

    scanned = {p.stem for p in SRC.glob("*.jpg")}
    for path in sorted((SRC / "ig").glob("*.jpg")):
        if path.stem in scanned:
            continue
        im = Image.open(path).convert("RGB")
        for suffix, size in SIZES.items():
            ImageOps.pad(im, size, Image.LANCZOS, color=im.getpixel((4, 4))).save(
                OUT / f"{path.stem}{suffix}.jpg", quality=82, optimize=True, progressive=True)
        print(path.stem, "(ig)")


def build_webp():
    """Versiones ligeras de cada tarjeta, reducidas desde la imagen grande (mas nitidas que desde la de 600)."""
    MINI.mkdir(parents=True, exist_ok=True)
    count = 0
    for card in sorted(OUT.glob("*.jpg")):
        if card.stem.endswith("-grande"):
            continue
        big = OUT / f"{card.stem}-grande.jpg"
        with Image.open(big if big.is_file() else card) as im:
            im = im.convert("RGB")
            for width in WEBP_WIDTHS:
                small = im.copy()
                small.thumbnail((width, width * 4), Image.LANCZOS)
                small.save(MINI / f"{card.stem}-{width}.webp", "WEBP", quality=78 if width > 500 else 76, method=6)
        count += 1
    print(f"WebP: {count} plantillas x {len(WEBP_WIDTHS)} anchos -> {MINI.relative_to(ROOT)}")


if __name__ == "__main__":
    if "webp" not in sys.argv[1:]:
        build_jpegs()
    build_webp()
