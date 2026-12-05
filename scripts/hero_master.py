#!/usr/bin/env python3
"""La portada ampliada: la escena de la web (1536 x 816) hecha mas ancha y mas alta con un generador de
imagenes, y encajada de vuelta sobre el arte original. Nada de reflejar ni clonar trozos del arte.

  python scripts/hero_master.py                                rehace los dos maestros con las imagenes generadas
                                                               ya guardadas (hace falta cuando cambia la portada)
  python scripts/hero_master.py lienzo ancho|alto SALIDA.png   escribe el lienzo que se le da al generador (la
                                                               portada con franjas grises donde debe pintar) y
                                                               muestra el encargo que lo acompana
  python scripts/hero_master.py encajar ancho|alto NUEVA.png   guarda una imagen recien generada y rehace los maestros

Maestros, en design/:
  hero-ancho.png     2456 x 816. La escena con 460 px mas a cada lado: la pila de retales completa a la
                     izquierda; el jarron, las flores y las telas enteros a la derecha. De aqui salen las alas
                     de la portada de escritorio (python scripts/build_arte.py wings).
  hero-completo.png  2456 x 1296. El ancho con 180 px mas de pared arriba y 300 px mas de mesa abajo, para
                     recortar la portada con otras formas (apaisada, cuadrada, vertical).
Al lado se guarda cada imagen tal como la devolvio el generador (hero-ancho-generado.png,
hero-completo-generado.png). De ellas solo se usa lo pintado de nuevo: el generador repinta el lienzo
entero, con el centro parecido pero no identico, asi que aqui
  1. se busca donde cae el original dentro de lo generado (puntos SIFT y una transformacion de semejanza),
  2. se lleva lo generado al marco del lienzo,
  3. se iguala su tono al del original junto a cada costura (fila a fila en los lados, columna a columna
     arriba y abajo: la pared generada sale un punto mas palida y sin eso se nota un escalon), y
  4. se pone el original encima, fundido en una franja estrecha.
"""
import shutil
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
ARTE = ROOT / "img" / "arte"
DESIGN = ROOT / "design"
SIDE, TOP, BOTTOM = 460, 180, 300        # lo que cada maestro anade a la escena, en px de la escena (1536 x 816)
GREY = 128
MASTERS = {"ancho": DESIGN / "hero-ancho.png", "alto": DESIGN / "hero-completo.png"}
GENERATED = {"ancho": DESIGN / "hero-ancho-generado.png", "alto": DESIGN / "hero-completo-generado.png"}

BRIEF = {
    "ancho": """Use your built-in image generation tool (not code, not PIL, not mirroring) to EDIT the attached image and save the result as a PNG in the current folder. Do not create, edit or delete any other file.

The attached image is a wide canvas for a product still life used as the opening banner of a handmade patchwork shop. Its CENTRE is finished artwork: a striped linen tote bag with a log-cabin patchwork panel standing on a pale wooden table against a butter-yellow wall, a raspberry-pink spool of thread on the left whose thread loops over to the bag, and on the right a speckled ceramic jug of daisies and a stack of folded floral fabrics. The two flat grey panels at the far left and far right are EMPTY CANVAS.

Task (outpainting): paint over ONLY the two grey panels so the scene continues naturally to both sides, and keep the central artwork exactly as it is: same position, same size, same colours, same bag, spool, thread, jug and flowers, nothing moved or redrawn differently.
- The wall continues as the same warm butter-yellow with the same soft daylight and gentle shading; the pale wooden tabletop continues at exactly the same height and perspective.
- Objects that are cut off at the old edges must simply be completed in a natural way: the stack of folded fabrics with small white flowers at the left edge, and the jug, the daisies and the folded fabrics at the right edge. Do not mirror or duplicate them.
- Beyond those, keep it calm: at most one small extra sewing prop on each side (for example a pin cushion or a few loose buttons on the table). No second bag, no second jug, no second spool, no text, no logos, no people, no frame.
- The outermost part of each side (roughly the last eighth of the picture at each end) must be only the plain wall and the empty table, evenly lit, so the picture can be extended further.
- Same painterly photographic style, same grain and sharpness as the centre. Keep the same very wide 3:1 format as the canvas and make it as large as you can.""",
    "alto": """Use your built-in image generation tool (not code, not PIL, not mirroring) to EDIT the attached image and save the result as a PNG in the current folder. Do not create, edit or delete any other file.

The attached image is a canvas for a product still life used as the opening banner of a handmade patchwork shop. The wide middle band is finished artwork: a striped linen tote bag with a log-cabin patchwork panel on a pale wooden table against a butter-yellow wall, a raspberry-pink spool of thread whose thread loops over to the bag, stacks of folded fabrics, and a speckled jug of daisies. The flat grey band along the TOP and the flat grey band along the BOTTOM are EMPTY CANVAS.

Task (outpainting): paint over ONLY the two grey bands and keep the finished middle band exactly as it is: same position, same size, same colours, nothing moved or redrawn differently.
- Top band: simply more of the same butter-yellow wall, with the same soft daylight and gentle shading, completely plain. No objects, no shelf, no frame, no shadows of new things.
- Bottom band: more of the same pale wooden tabletop coming towards the viewer, same wood, same light, same perspective, with the soft contact shadows of the bag, the spool and the fabric stacks continuing naturally. The raspberry thread that runs off the old bottom edge near the middle should continue for a short way and end in a loose, relaxed curl lying on the table. Otherwise the new table area stays empty and calm: no new props, no text, no logos.
- Same painterly photographic style, grain and sharpness as the middle band. Keep the same proportions as the canvas and make it as large as you can.""",
}


def whole_scene():
    """La portada tal como la ensena la web en reposo: la escena con el bolso y el hilo encima (BGR)."""
    scene = Image.open(ARTE / "hero-movil.jpg").convert("RGB")
    out = np.asarray(scene, np.float32)
    for name in ("bolso.webp", "hilo.png"):
        layer = np.asarray(Image.open(ARTE / name).convert("RGBA").resize(scene.size, Image.LANCZOS), np.float32)
        a = layer[..., 3:4] / 255
        out = out * (1 - a) + layer[..., :3] * a
    return cv2.cvtColor(out.round().astype(np.uint8), cv2.COLOR_RGB2BGR)


def wide_canvas():
    scene = whole_scene()
    canvas = np.full((scene.shape[0], scene.shape[1] + 2 * SIDE, 3), GREY, np.uint8)
    canvas[:, SIDE:SIDE + scene.shape[1]] = scene
    return canvas


def tall_canvas(wide):
    canvas = np.full((wide.shape[0] + TOP + BOTTOM, wide.shape[1], 3), GREY, np.uint8)
    canvas[TOP:TOP + wide.shape[0]] = wide
    return canvas


def locate(generated, canvas, known):
    """Lleva la imagen generada al marco del lienzo. `known` es la mascara de lo que en el lienzo es arte."""
    sift = cv2.SIFT_create(7000)
    kc, dc = sift.detectAndCompute(cv2.cvtColor(canvas, cv2.COLOR_BGR2GRAY), known)
    kg, dg = sift.detectAndCompute(cv2.cvtColor(generated, cv2.COLOR_BGR2GRAY), None)
    good = [m for m, n in cv2.BFMatcher().knnMatch(dg, dc, k=2) if m.distance < .72 * n.distance]
    src = np.float32([kg[m.queryIdx].pt for m in good])
    dst = np.float32([kc[m.trainIdx].pt for m in good])
    M, inl = cv2.estimateAffinePartial2D(src, dst, method=cv2.RANSAC, ransacReprojThreshold=2.5, maxIters=5000, confidence=.999)
    inl = inl.ravel().astype(bool)
    res = np.linalg.norm((src[inl] @ M[:, :2].T + M[:, 2]) - dst[inl], axis=1)
    print("  generada %d x %d | %d puntos en comun | escala %.4f | error mediano %.2f px"
          % (generated.shape[1], generated.shape[0], inl.sum(), np.hypot(M[0, 0], M[1, 0]), np.median(res)))
    if inl.sum() < 150 or np.median(res) > 2:
        raise SystemExit("La imagen generada no conserva el arte original lo bastante para encajarla: hay que generarla otra vez.")
    return cv2.warpAffine(generated, M, (canvas.shape[1], canvas.shape[0]), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)


def _hsv(img):
    return cv2.cvtColor(np.clip(img, 0, 255).astype(np.uint8), cv2.COLOR_BGR2HSV)


def is_wall(img):
    h = _hsv(img)
    return (h[..., 0] >= 14) & (h[..., 0] <= 36) & (h[..., 1] < 135) & (h[..., 2] > 200)


def is_table(img, sat=95, val=185):
    h = _hsv(img)
    return (h[..., 1] < sat) & (h[..., 2] > val)


def cosine(n):
    return (1 - np.cos(np.linspace(0, np.pi, n))) / 2            # 0 -> 1


def fit_wide(generated):
    """Maestro ancho: los lados de la imagen generada, el centro de la portada real."""
    canvas = wide_canvas()
    H, Wc = canvas.shape[:2]
    x0, x1 = SIDE, Wc - SIDE
    known = np.zeros((H, Wc), np.uint8)
    known[:, x0:x1] = 255
    g = locate(generated, canvas, known).astype(np.float32)
    c = canvas.astype(np.float32)
    # tono general, canal a canal, medido en el centro (donde las dos imagenes ensenan lo mismo)
    a_, c_ = g[:, x0:x1].reshape(-1, 3), c[:, x0:x1].reshape(-1, 3)
    close = np.abs(a_ - c_).max(axis=1) < 40
    for ch in range(3):
        ok = close & (a_[:, ch] < 247) & (c_[:, ch] < 247) & (a_[:, ch] > 8)      # lo quemado no dice nada de la ganancia
        if ok.sum() > 5000 and np.ptp(np.percentile(a_[ok, ch], [5, 95])) > 40:
            k = float(np.clip(np.polyfit(a_[ok, ch], c_[ok, ch], 1)[0], .88, 1.12))
            b = float(np.median(c_[ok, ch] - k * a_[ok, ch]))
        else:
            k, b = 1.0, float(np.median(c_[close, ch] - a_[close, ch]))
        g[..., ch] = g[..., ch] * k + b
    g = np.clip(g, 0, 255).round()
    rows = np.arange(H)
    wall_rows = rows < H * .84

    def gain(band):
        """Ganancia por fila y canal, medida donde las dos imagenes ensenan pared (o mesa) lisa junto a la costura."""
        cc, aa = c[:, band], g[:, band]
        near = np.abs(cc - aa).max(axis=2) < 50
        ok_wall, ok_table = is_wall(cc) & is_wall(aa) & near, is_table(cc) & is_table(aa) & near
        ratio = np.full((H, 3), np.nan, np.float32)
        for y in range(H):
            sel = ok_wall[y] if wall_rows[y] else ok_table[y]
            if sel.sum() >= 12:
                ratio[y] = np.median(cc[y][sel], axis=0) / np.maximum(np.median(aa[y][sel], axis=0), 1)
        out = np.ones((H, 3), np.float32)
        for ch in range(3):
            for part, deg in ((wall_rows, 2), (~wall_rows, 0)):
                ok = part & ~np.isnan(ratio[:, ch])
                if ok.sum() >= 20:
                    out[part, ch] = np.polyval(np.polyfit(rows[ok] / H, ratio[ok, ch], deg), rows[part] / H)
        out = cv2.GaussianBlur(out.reshape(H, 1, 3), (1, 0), sigmaX=0.01, sigmaY=10).reshape(H, 3)   # sin escalon entre pared y mesa
        return np.clip(out, .85, 1.18)

    mid = (x0 + x1) // 2
    g[:, :mid] *= gain(slice(x0, x0 + 200))[:, None]
    g[:, mid:] *= gain(slice(x1 - 200, x1))[:, None]
    g = np.clip(g, 0, 255)
    lap = 48                                                       # el fundido cae dentro del borde de la escena
    alpha = np.ones(Wc, np.float32)
    alpha[:x0] = alpha[x1:] = 0
    alpha[x0:x0 + lap], alpha[x1 - lap:x1] = cosine(lap), cosine(lap)[::-1]
    A = alpha[None, :, None]
    return (c * A + g * (1 - A)).round().astype(np.uint8)


def fit_tall(generated, wide):
    """Maestro completo: la pared de arriba y la mesa de abajo de la imagen generada, el maestro ancho en medio."""
    canvas = tall_canvas(wide)
    Hc, Wc = canvas.shape[:2]
    y0, y1 = TOP, TOP + wide.shape[0]
    known = np.zeros((Hc, Wc), np.uint8)
    known[y0:y1] = 255
    g = locate(generated, canvas, known).astype(np.float32)
    c = canvas.astype(np.float32)
    cols = np.arange(Wc)

    def gain(band, test):
        """Ganancia por columna y canal junto a la costura, suavizada con un polinomio a lo ancho."""
        cc, aa = c[band], g[band]
        ok = test(cc) & test(aa) & (np.abs(cc - aa).max(axis=2) < 55)
        out = np.ones((Wc, 3), np.float32)
        for ch in range(3):
            r = np.full(Wc, np.nan, np.float32)
            for x in range(Wc):
                s = ok[:, x]
                if s.sum() >= 8:
                    r[x] = np.median(cc[:, x, ch][s]) / max(np.median(aa[:, x, ch][s]), 1)
            have = ~np.isnan(r)
            if have.sum() >= 200:
                out[:, ch] = np.clip(np.polyval(np.polyfit(cols[have] / Wc, r[have], 3), cols / Wc), .85, 1.18)
        return out

    mid = (y0 + y1) // 2
    g[:mid] *= gain(slice(y0, y0 + 170), is_wall)[None]
    g[mid:] *= gain(slice(y1 - 90, y1), lambda im: is_table(im, 100, 180))[None]
    g = np.clip(g, 0, 255)
    lap_top, lap_bottom = 40, 22
    alpha = np.ones(Hc, np.float32)
    alpha[:y0] = alpha[y1:] = 0
    alpha[y0:y0 + lap_top], alpha[y1 - lap_bottom:y1] = cosine(lap_top), cosine(lap_bottom)[::-1]
    A = alpha[:, None, None]
    return (c * A + g * (1 - A)).round().astype(np.uint8)


def rebuild():
    if not GENERATED["ancho"].is_file():
        raise SystemExit(f"Falta {GENERATED['ancho'].relative_to(ROOT)}: la escena ampliada por el generador.")
    print("maestro ancho")
    wide = fit_wide(cv2.imread(str(GENERATED["ancho"])))
    cv2.imwrite(str(MASTERS["ancho"]), wide)
    print("  wrote", MASTERS["ancho"].relative_to(ROOT), wide.shape[1], "x", wide.shape[0])
    if GENERATED["alto"].is_file():
        print("maestro completo")
        tall = fit_tall(cv2.imread(str(GENERATED["alto"])), wide)
        cv2.imwrite(str(MASTERS["alto"]), tall)
        print("  wrote", MASTERS["alto"].relative_to(ROOT), tall.shape[1], "x", tall.shape[0])
    print("Ahora: python scripts/build_arte.py wings   (las alas de la portada salen del maestro ancho)")


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        rebuild()
    elif len(args) == 3 and args[0] == "lienzo" and args[1] in MASTERS:
        if args[1] == "alto" and not MASTERS["ancho"].is_file():
            raise SystemExit("El lienzo alto sale del maestro ancho: primero hay que tener design/hero-ancho.png.")
        canvas = wide_canvas() if args[1] == "ancho" else tall_canvas(cv2.imread(str(MASTERS["ancho"])))
        cv2.imwrite(args[2], canvas)
        print("wrote", args[2], canvas.shape[1], "x", canvas.shape[0], "\n\nEncargo para el generador:\n")
        print(BRIEF[args[1]])
    elif len(args) == 3 and args[0] == "encajar" and args[1] in MASTERS:
        if Path(args[2]).resolve() != GENERATED[args[1]].resolve():
            shutil.copyfile(args[2], GENERATED[args[1]])
        rebuild()
    else:
        raise SystemExit(__doc__)
