#!/usr/bin/env python3
"""Recorta el arte del concepto (design/clop-original-concept.png, 1024x1536)
en las imagenes que usa la web. El texto pintado de las bandas rosa y
frambuesa se borra (inpainting) para ponerlo como texto real, traducible.

Run: python scripts/build_arte.py
"""
from pathlib import Path
import cv2
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "design" / "clop-original-concept.png"
OUT = ROOT / "img" / "arte"

# (x0, y0, x1, y1) en coordenadas de la banda
# titulo, intro, regla del titulo y las dos flechas pintadas (en movil los pasos van en columna)
PROCESS_TEXT = [(30, 2, 330, 116), (405, 22, 655, 92), (44, 110, 84, 126), (350, 198, 402, 232), (678, 198, 728, 232)]
# los pies de foto van sobre rosa liso: relleno plano con borde difuminado
PROCESS_CAPTIONS = [(90, 291, 328, 380), (415, 291, 632, 382), (742, 291, 958, 380)]
WORKSHOP_TEXT = [(36, 10, 366, 138), (370, 30, 628, 90), (372, 88, 596, 140)]


def clean(band, boxes, radius=9):
    mask = np.zeros(band.shape[:2], np.uint8)
    for x0, y0, x1, y1 in boxes:
        mask[y0:y1, x0:x1] = 255
    return cv2.inpaint(band, mask, radius, cv2.INPAINT_TELEA)


def flat_fill(band, boxes, feather=7):
    out = band.astype(np.float32)
    for x0, y0, x1, y1 in boxes:
        ref = np.concatenate([band[y0 + 40:y1, max(0, x0 - 30):x0].reshape(-1, 3),
                              band[y0 + 40:y1, x1:x1 + 30].reshape(-1, 3)])
        color = np.median(ref, axis=0)
        mask = np.zeros(band.shape[:2], np.float32)
        mask[y0:y1, x0:x1] = 1
        mask = cv2.GaussianBlur(mask, (0, 0), feather)
        mask[y0 + feather:y1 - feather, x0 + feather:x1 - feather] = 1
        m = mask[..., None]
        out = out * (1 - m) + color * m
    return np.clip(out, 0, 255).astype(np.uint8)


UPSCALE = 1.5          # las fotos de portada se sirven a 1536 px: mas nitidas en pantallas retina
BAG_RECT = (468, 0, 450, 540)
EDGE_NEAR, EDGE_FADE = 5, 9   # px del relleno tras el bolso que copian el color pintado vecino, y lo que tarda en fundirse


def sharper(img, f=UPSCALE):
    big = cv2.resize(img, None, fx=f, fy=f, interpolation=cv2.INTER_LANCZOS4)
    soft = cv2.GaussianBlur(big, (0, 0), 1.0)
    return cv2.addWeighted(big, 1.35, soft, -0.35, 0)


def bag_mask(img):
    """Silueta del bolso (GrabCut desde un rectangulo), limpia y con un solo trozo.

    GrabCut se deja fuera el ribete de lunares del borde y la lengueta del cierre, que son casi del color
    de la pared. Se le suman aparte: la tela (tostada, o el blanco de los lunares; nunca el amarillo de la
    pared ni la sombra que las asas dejan en ella) que queda pegada a la silueta en su mitad de arriba.
    Sin esto esas piezas se quedaban pintadas en el fondo y el relleno de detras del bolso las borraba."""
    mask = np.zeros(img.shape[:2], np.uint8)
    bg, fg = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
    cv2.grabCut(img, mask, BAG_RECT, bg, fg, 6, cv2.GC_INIT_WITH_RECT)
    m = np.where((mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    big = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
    m = np.where(lab == big, 255, 0).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
    # la tela que GrabCut no cogio
    L, a, b = [c.astype(np.int16) for c in cv2.split(cv2.cvtColor(img, cv2.COLOR_BGR2LAB))]
    tan = (a >= 129) & (a <= 143) & (b >= 146) & (b <= 165) & (L >= 110)     # pared: a 126-128, b 166-169
    dot = (L >= 215) & (b <= 150)
    rows = np.nonzero(m.any(axis=1))[0]
    upper = np.zeros(m.shape, bool)
    upper[:rows[0] + int(.55 * (rows[-1] - rows[0]))] = True
    near = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (33, 33))) > 0
    red = cv2.dilate((a >= 150).astype(np.uint8), np.ones((7, 7), np.uint8)) > 0   # titular y flores: su filo suavizado parece tela
    more = m | (((tan | dot) & near & upper & ~red).astype(np.uint8) * 255)
    more = cv2.morphologyEx(more, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    more = cv2.morphologyEx(more, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) | m
    n, lab, st, _ = cv2.connectedComponentsWithStats(more, 8)
    more = np.where(lab == 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA])), 255, 0).astype(np.uint8)
    # huecos pequenos dentro de la silueta que no son pared (el boton del cierre): son bolso
    wall = (np.abs(a - 127) <= 3) & (b >= 162)
    n, lab, st, _ = cv2.connectedComponentsWithStats(255 - more, 4)
    for i in range(1, n):
        if st[i, cv2.CC_STAT_AREA] <= 500 and wall[lab == i].mean() < .5:
            more[lab == i] = 255
    return more


def side_color(img, y, a, b):
    """Color medio de un tramo de fila y si es pared, prefiriendo los pixeles que son pared
    (asi el boton rosa pintado junto a las asas no se cuela en el relleno)."""
    px = img[y, max(0, a):max(0, min(img.shape[1], b))]
    if len(px) == 0:
        return None, False
    hsv = cv2.cvtColor(px[None], cv2.COLOR_BGR2HSV)[0]
    wall = (hsv[:, 0] >= 14) & (hsv[:, 0] <= 34) & (hsv[:, 1] < 125) & (hsv[:, 2] > 205)
    return (px[wall].mean(axis=0), True) if wall.any() else (px.mean(axis=0), False)


def fill_behind(img, mask, avoid=None):
    """Quita el bolso del fondo. `avoid` marca lo pintado que no debe prestar su color (el titular del concepto).

    Lo que el bolso tapa se rellena fila a fila entre sus bordes (pared y mesa): barato, y solo se ve un
    instante mientras el bolso aterriza. Lo que NO tapa se queda tal como esta pintado: la pared que se ve
    entre las asas es la del arte, no un relleno (antes se rellenaba tambien, y como a la altura del borde
    del bolso la fila acaba en el ramo, quedaban rayas claras y oscuras entre las asas). Y el filo del
    relleno, que asoma un par de pixeles alrededor del bolso, toma el color pintado mas cercano."""
    out = img.copy().astype(np.float32)
    grown = cv2.dilate(mask, np.ones((5, 5), np.uint8), iterations=2)
    for y in range(img.shape[0]):
        xs = np.nonzero(grown[y])[0]
        if len(xs) == 0:
            continue
        x0, x1 = xs.min(), xs.max()
        left, lwall = side_color(img, y, x0 - 22, x0)
        right, rwall = side_color(img, y, x1 + 1, x1 + 23)
        if left is None: left, lwall = right, rwall
        if right is None: right, rwall = left, lwall
        # a la izquierda del bolso hay pared o mesa; a la derecha, a ratos el ramo, el jarron o las telas:
        # el color de la derecha solo cuenta si se parece al de la izquierda
        if rwall and not lwall:
            left = right
        elif (lwall and not rwall) or np.abs(right - left).max() > 30:
            right = left
        t = np.linspace(0, 1, x1 - x0 + 1)[:, None]
        out[y, x0:x1 + 1] = left * (1 - t) + right * t
    out = out.astype(np.uint8)
    blur = cv2.GaussianBlur(out, (0, 0), 3)
    sel = grown > 0
    out[sel] = blur[sel]
    out[~sel] = img[~sel]
    # color pintado mas cercano a cada pixel del relleno (el de fuera de la silueta ampliada)
    dist = cv2.distanceTransform(sel.astype(np.uint8), cv2.DIST_L2, 5)
    taken = sel if avoid is None else sel | (avoid > 0)
    _, lab = cv2.distanceTransformWithLabels(taken.astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
    flat = np.flatnonzero(~taken.ravel())
    where = np.zeros(int(lab.max()) + 1, np.int64)
    where[lab.ravel()[flat]] = flat
    near = img.reshape(-1, 3)[where[lab.ravel()]].reshape(img.shape)
    near = cv2.GaussianBlur(near, (0, 0), 2)
    w = np.clip(1 - (dist - EDGE_NEAR) / EDGE_FADE, 0, 1)[..., None] * sel[..., None]
    return (near * w + out * (1 - w)).round().astype(np.uint8)


def save(name, img, q=86):
    cv2.imwrite(str(OUT / name), img, [cv2.IMWRITE_JPEG_QUALITY, q, cv2.IMWRITE_JPEG_PROGRESSIVE, 1])
    print("wrote", name, img.shape[1], "x", img.shape[0])


# ---------------------------------------------------------------- portada
# El hilo pintado se separa del fondo: la animacion cose ese mismo hilo
# (no uno nuevo encima). Tres tramos, cada uno con su punto de partida y su
# franja de tiempo dentro de la animacion (0..1).
# solo los dos tramos que salen del carrete; el que rodea el bolso sigue pintado
THREAD_ZONES = [(262, 248, 500, 520), (262, 470, 520, 544)]
THREAD_SKIP = [(80, 315, 335, 370)]          # boton «Descubre como nace»
THREAD_RUNS = [  # (punto de inicio aproximado, t0, t1)
    ((262, 440), 0.00, 1.00),   # carrete -> esquina del bolso
    ((267, 500), 0.12, 0.85),   # carrete -> pie del bolso, por la mesa
]
LOGO_BOX = (36, 6, 214, 66)                  # logotipo inventado del concepto
# version para movil: sin titular, menu ni botones pintados (van como texto real)
MOBILE_TEXT = [(40, 70, 516, 233), (40, 233, 472, 274), (70, 272, 392, 310), (76, 308, 342, 384),
               (266, 12, 590, 56), (806, 4, 990, 64), (472, 233, 514, 239)]


def thread_mask(img):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    h, s, v = cv2.split(hsv)
    m = (((h >= 160) | (h <= 2)) & (s > 110) & (v > 140)).astype(np.uint8)
    zone = np.zeros_like(m)
    for x0, y0, x1, y1 in THREAD_ZONES:
        zone[y0:y1, x0:x1] = 1
    for x0, y0, x1, y1 in THREAD_SKIP:
        zone[y0:y1, x0:x1] = 0
    m *= zone
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    keep = np.zeros_like(m)
    for i in range(1, n):
        x, y, w, hh, _ = st[i]
        if (w * w + hh * hh) ** .5 > 60:
            keep[lab == i] = 1
    return keep


def geodesic_order(mask):
    """Imagen de control: R = momento (1..255) en que la aguja pasa por cada
    pixel del hilo; G = numero de tramo (1, 2...) para que la aguja siga el primero."""
    from collections import deque
    order = np.zeros(mask.shape, np.float32)
    run_id = np.zeros(mask.shape, np.uint8)
    n, lab = cv2.connectedComponents(mask, connectivity=8)
    ys, xs = np.nonzero(mask)
    for run, ((sx, sy), t0, t1) in enumerate(THREAD_RUNS, start=1):
        d2 = (xs - sx) ** 2 + (ys - sy) ** 2
        k = int(np.argmin(d2))
        comp = lab[ys[k], xs[k]]
        dist = np.full(mask.shape, -1, np.int32)
        q = deque([(ys[k], xs[k])])
        dist[ys[k], xs[k]] = 0
        while q:
            y, x = q.popleft()
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    yy, xx = y + dy, x + dx
                    if 0 <= yy < mask.shape[0] and 0 <= xx < mask.shape[1] and dist[yy, xx] < 0 and lab[yy, xx] == comp:
                        dist[yy, xx] = dist[y, x] + 1
                        q.append((yy, xx))
        sel = dist >= 0
        order[sel] = t0 + (t1 - t0) * dist[sel] / dist.max()
        run_id[sel] = run
    r = np.zeros(mask.shape, np.uint8)
    r[mask > 0] = np.clip(1 + order[mask > 0] * 254, 1, 255).astype(np.uint8)
    return np.dstack([np.zeros_like(r), run_id, r])  # BGR -> R=orden, G=tramo


def logo_lockup():
    """Logotipo real (Logo.jpeg) en horizontal y con fondo transparente."""
    src = cv2.imread(str(ROOT / "Logo.jpeg"))
    emblem, words = src[8:262, 28:276], src[286:404, 12:306]
    scale = words.shape[0] / emblem.shape[0] * 1.08
    emblem = cv2.resize(emblem, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
    gap = 18
    hgt = max(emblem.shape[0], words.shape[0])
    canvas = np.full((hgt, emblem.shape[1] + gap + words.shape[1], 3), 255, np.uint8)
    canvas[(hgt - emblem.shape[0]) // 2:][:emblem.shape[0], :emblem.shape[1]] = emblem
    canvas[(hgt - words.shape[0]) // 2:][:words.shape[0], emblem.shape[1] + gap:] = words
    alpha = np.clip((255 - canvas[..., 1].astype(np.float32)) / 150 * 255, 0, 255).astype(np.uint8)
    rgba = np.dstack([np.full(alpha.shape, c, np.uint8) for c in (0x9C, 0x67, 0xF8)] + [alpha])
    cv2.imwrite(str(OUT / "logo-clop.png"), rgba)
    print("wrote logo-clop.png", rgba.shape[1], "x", rgba.shape[0])


def hero_scene(art):
    """La portada, por capas: la escena sin bolso ni hilo (hero-movil.jpg), el bolso (bolso.webp) y el hilo
    (hilo.png + hilo-orden.png), mas la fila de pared que el movil estira tras el titular y la portada
    entera en una sola imagen para compartir el enlace (hero.jpg).
    `python scripts/build_arte.py hero` la rehace sola (y despues las alas, que dependen de ella)."""
    hero = art[0:544].copy()
    mask = thread_mask(hero)
    grown = cv2.dilate(mask, np.ones((3, 3), np.uint8), iterations=2)
    # capa del hilo: pixeles originales con borde suave
    alpha = cv2.GaussianBlur(grown.astype(np.float32), (0, 0), 0.8)
    alpha = np.clip(alpha * 1.4, 0, 1)
    thread_alpha = alpha
    layer = hero.copy()
    layer[alpha == 0] = 0                    # pixeles invisibles a cero: PNG ligero
    cv2.imwrite(str(OUT / "hilo.png"), np.dstack([layer, (alpha * 255).astype(np.uint8)]),
                [cv2.IMWRITE_PNG_COMPRESSION, 9])
    cv2.imwrite(str(OUT / "hilo-orden.png"), geodesic_order(grown))
    print("wrote hilo.png + hilo-orden.png,", int(grown.sum()), "thread px")
    # fondo sin hilo y sin el logotipo inventado
    clean_mask = cv2.dilate(grown, np.ones((3, 3), np.uint8), iterations=1) * 255
    x0, y0, x1, y1 = LOGO_BOX
    clean_mask[y0:y1, x0:x1] = 255
    hero_clean = cv2.inpaint(hero, clean_mask, 7, cv2.INPAINT_TELEA)
    # el bolso como capa aparte (aterriza sobre la mesa al cargar)
    bmask = bag_mask(hero_clean)
    alpha = cv2.GaussianBlur(bmask, (0, 0), 0.7)
    rgba = np.dstack([cv2.cvtColor(hero_clean, cv2.COLOR_BGR2RGB), alpha])
    rgba[alpha == 0] = 0
    bag = Image.fromarray(sharper(rgba).clip(0, 255).astype(np.uint8), "RGBA")
    bag.save(str(OUT / "bolso.webp"), "WEBP", quality=92, method=6)
    print("wrote bolso.webp", bag.size)
    zone = np.zeros(hero.shape[:2], np.uint8)
    for x0, y0, x1, y1 in MOBILE_TEXT:
        zone[y0:y1, x0:x1] = 1
    hh, ss, vv = cv2.split(cv2.cvtColor(hero_clean, cv2.COLOR_BGR2HSV))
    painted = cv2.dilate(((~((hh >= 14) & (hh <= 34) & (ss < 125) & (vv > 205))) & (zone > 0)).astype(np.uint8),
                         np.ones((5, 5), np.uint8))          # el titular y los botones pintados del concepto
    bag_src, bag_alpha = hero_clean, alpha.astype(np.float32) / 255
    hero_clean = fill_behind(hero_clean, bmask, avoid=painted)
    # dentro de cada zona solo se borran los pixeles que no son pared
    hh, ss, vv = cv2.split(cv2.cvtColor(hero_clean, cv2.COLOR_BGR2HSV))
    is_wall = (hh >= 14) & (hh <= 34) & (ss < 125) & (vv > 205)
    text_mask = ((~is_wall) & (zone > 0)).astype(np.uint8)
    text_mask = cv2.morphologyEx(text_mask, cv2.MORPH_CLOSE, np.ones((11, 11), np.uint8))
    text_mask = cv2.dilate(text_mask, np.ones((3, 3), np.uint8), iterations=2) * zone * 255
    mobile = cv2.inpaint(hero_clean, text_mask, 9, cv2.INPAINT_TELEA)
    save("hero-movil.jpg", sharper(mobile), 92)
    # la portada entera (escena + bolso + hilo, sin los textos pintados del concepto), a 1200 x 630: es la
    # imagen que ensenan WhatsApp, Instagram y demas al compartir el enlace (og:image)
    whole = mobile.astype(np.float32)
    for src, al in ((bag_src, bag_alpha), (hero, thread_alpha)):
        whole = whole * (1 - al[..., None]) + src * al[..., None]
    whole = sharper(whole.round().astype(np.uint8))
    cut = (whole.shape[0] - round(whole.shape[1] * 630 / 1200)) // 2
    save("hero.jpg", cv2.resize(whole[cut:whole.shape[0] - cut], (1200, 630), interpolation=cv2.INTER_AREA), 88)
    # fila de pared de arriba, para estirarla detras del titular movil (sin costura)
    wall_row = cv2.GaussianBlur(np.median(mobile[2:10], axis=0).astype(np.uint8)[None], (0, 0), 6)
    cv2.imwrite(str(OUT / "pared-movil.png"), np.repeat(wall_row, 4, axis=0))
    print("wrote pared-movil.png")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    art = cv2.imread(str(SRC))
    assert art.shape[:2] == (1536, 1024), art.shape
    hero_scene(art)
    logo_lockup()
    bands(art)
    shop_thumbs()
    phone_shop()
    phone_opening()
    phone_fabrics()
    if SCENES:
        phone_pattern_scenes()
    hero_wings()


def bands(art):
    """Banda rosa del proceso y banda frambuesa del taller. Se guardan al doble de su
    tamano: en un monitor de escritorio se ven mas grandes que en el arte original y
    asi no las tiene que ampliar el navegador (que las deja borrosas)."""
    proc = flat_fill(clean(art[544:926].copy(), PROCESS_TEXT), PROCESS_CAPTIONS)
    # recortes por paso (sin la zona de titulo)
    save("paso-1.jpg", sharper(proc[100:292, 0:345], 2.0), 88)
    save("paso-2.jpg", sharper(proc[100:292, 345:690], 2.0), 88)
    save("paso-3.jpg", sharper(proc[10:292, 690:1024], 2.0), 88)
    work = clean(art[1342:1536].copy(), WORKSHOP_TEXT)
    save("taller.jpg", sharper(work, 2.0), 88)


def shop_thumbs():
    """Miniaturas del bloque «Tres formas de llevarte un CLOP» (una pieza y una plantilla)."""
    for name, src, box in (("via-piezas.jpg", "img/post-14.jpg", (.02, .30, .98, .80)),
                           ("via-transfers.jpg", "img/dtf/J044.jpg", (.04, .02, .96, .52))):
        im = Image.open(ROOT / src).convert("RGB")
        w, h = im.size
        im = im.crop((int(w * box[0]), int(h * box[1]), int(w * box[2]), int(h * box[3])))
        side = min(im.size)
        l, t = (im.width - side) // 2, (im.height - side) // 2
        im.crop((l, t, l + side, t + side)).resize((320, 320), Image.LANCZOS).save(
            OUT / name, quality=84, optimize=True, progressive=True)
        print("wrote", name)


WING = 0.30        # ancho de cada ala respecto al ancho de la escena (hero-movil.jpg)
WING_LAP = 48 / 1536   # lo que cada ala se monta sobre la escena, fundiendose con ella
WIDE_MASTER = ROOT / "design" / "hero-ancho.png"


def hero_wings():
    """La portada de escritorio va de borde a borde, pero la escena no puede crecer sin cortar el bolso
    (ocupa casi todo el alto). Asi que se prolonga hacia los lados con dos «alas» pintadas.

    Las alas salen de design/hero-ancho.png: la escena ampliada hacia los lados con un generador de
    imagenes (la misma pared y la misma mesa; a la izquierda se completa la pila de retales, a la
    derecha el jarron y las flores), ya encajada sobre la original por scripts/hero_master.py: mide
    2456 x 816 y la escena original ocupa las columnas 460 a 1996. El generador repinta tambien el centro, parecido pero no
    identico, asi que de esa imagen solo se usan los lados: cada ala lleva ademas una franja que se
    monta sobre el borde de la escena con transparencia progresiva, y el navegador funde una con otra.
    Salen:
      hero-ala-izq.webp / hero-ala-der.webp    las alas (con canal alfa en la franja de solape)
      hero-alas-pared.png                      el color de la pared, columna a columna, para subirla tras la barra
      hero-borde-izq.png / hero-borde-der.png  la columna lisa del extremo, para pantallas aun mas anchas
    Se ejecuta con `python scripts/build_arte.py wings`."""
    if not WIDE_MASTER.is_file():
        raise SystemExit(f"Falta {WIDE_MASTER.relative_to(ROOT)}: la escena ampliada de la que salen las alas.")
    wide = cv2.imread(str(WIDE_MASTER))
    scene = cv2.imread(str(OUT / "hero-movil.jpg"))
    H, W = scene.shape[:2]
    wing = int(W * WING)
    lap = int(round(W * WING_LAP))
    if wide.shape[:2] != (H, W + 2 * wing):
        wide = cv2.resize(wide, (W + 2 * wing, H), interpolation=cv2.INTER_LANCZOS4)
    ramp = (1 - np.cos(np.linspace(0, np.pi, lap))) / 2            # 0 -> 1
    tail = 36                                                       # el extremo exterior se alisa hacia una columna lisa

    def make(side):
        if side == "izq":
            rgb = wide[:, :wing + lap].astype(np.float32)           # [exterior ... borde de la escena | solape]
            alpha = np.concatenate([np.ones(wing, np.float32), 1 - ramp])
            flat = np.median(rgb[:, :12], axis=1)                   # (H, 3) columna lisa del extremo
            t = np.linspace(1, 0, tail)[None, :, None]              # 1 en el extremo exterior
            rgb[:, :tail] = flat[:, None] * t + rgb[:, :tail] * (1 - t)
        else:
            rgb = wide[:, W + wing - lap:].astype(np.float32)       # [solape | borde de la escena ... exterior]
            alpha = np.concatenate([ramp, np.ones(wing, np.float32)])
            flat = np.median(rgb[:, -12:], axis=1)
            t = np.linspace(0, 1, tail)[None, :, None]
            rgb[:, -tail:] = flat[:, None] * t + rgb[:, -tail:] * (1 - t)
        bgra = np.dstack([np.clip(rgb, 0, 255).astype(np.uint8), np.repeat((alpha * 255).round().astype(np.uint8)[None], H, axis=0)])
        return bgra, flat

    for side in ("izq", "der"):
        bgra, flat = make(side)
        Image.fromarray(cv2.cvtColor(bgra, cv2.COLOR_BGRA2RGBA)).save(OUT / f"hero-ala-{side}.webp", "WEBP", quality=86, method=6)
        strip = np.repeat(np.clip(flat, 0, 255).astype(np.uint8)[:, None], 2, axis=1)
        cv2.imwrite(str(OUT / f"hero-borde-{side}.png"), strip)
        print("wrote", f"hero-ala-{side}.webp", bgra.shape[1], "x", H, "| color de pared en el extremo:",
              "#%02X%02X%02X" % (int(flat[1][2]), int(flat[1][1]), int(flat[1][0])))
    # la pared, columna a columna, a lo ancho de [ala][escena][ala]: el centro es el de la escena real
    top = np.concatenate([wide[:3, :wing], scene[:3], wide[:3, W + wing:]], axis=1)
    top = cv2.resize(cv2.blur(top, (9, 1)), (top.shape[1] // 2, 4), interpolation=cv2.INTER_AREA)
    cv2.imwrite(str(OUT / "hero-alas-pared.png"), top)
    for old in ("hero-ala-izq.jpg", "hero-ala-der.jpg"):               # las alas reflejadas de la primera version
        (OUT / old).unlink(missing_ok=True)


def phone_shop():
    """Imagenes de las teselas de categorias que el movil muestra bajo la portada. Salen de fotos del
    catalogo; para cambiarlas basta con tocar las rutas y los recortes de aqui y volver a ejecutar
    `python scripts/build_arte.py phone`."""
    out = OUT / "m"
    out.mkdir(parents=True, exist_ok=True)

    def emit(name, im, widths, q=78):
        plain = im.copy()
        plain.thumbnail((max(widths), max(widths) * 4), Image.LANCZOS)
        plain.save(out / f"{name}.jpg", quality=80, optimize=True, progressive=True)   # para navegadores sin WebP
        for w in widths:
            small = im.copy()
            small.thumbnail((w, w * 4), Image.LANCZOS)
            small.save(out / f"{name}-{small.width}.webp", "WEBP", quality=q, method=6)
        print("wrote", name, im.size, widths)

    # tesela ancha «Coleccion»: el bolso «Rocio Chico» entre rosas, en apaisado (16:11)
    im = Image.open(ROOT / "img/post-14.jpg").convert("RGB")
    w, h = im.size
    top = int(h * .325)
    emit("tesela-coleccion", im.crop((0, top, w, top + round(w * 11 / 16))), (828, 1242))
    # tesela «Transfers»: la mariposa de la hoja J044 sobre blanco (en la pagina se funde con el color de la tesela)
    im = Image.open(ROOT / "img/dtf/J044-grande.jpg").convert("RGB")
    w, h = im.size
    emit("tesela-transfers", im.crop((int(w * .015), int(h * .008), int(w * .985), int(h * .492))), (480,), q=82)


MOCKUP = ROOT / "design" / "maqueta-movil-1-portada.png"


def phone_opening():
    """La portada del movil (pantallas de menos de 600 px), tal como la dibujo la duena en su maqueta
    (design/maqueta-movil-1-portada.png, 851 x 1847): pared calida con luz de ventana, la maquina de coser,
    el bolso, las margaritas y la colcha. De la maqueta se quita la interfaz (franja, logo, iconos, titular,
    botones, hilo de puntadas, puntos y flecha), que en la web es texto real, y se reconstruye la pared que
    habia detras. Aparte se recorta la cenefa de retales de abajo, con su borde ondulado transparente.
    Hace falta opencv-contrib (cv2.xphoto). `python scripts/build_arte.py portada`. Salen, en img/arte/m/:
      portada.webp / portada.jpg   la escena limpia, 851 x 1512
      banda.webp                   la cenefa, 851 x 173 con transparencia"""
    out_dir = OUT / "m"
    out_dir.mkdir(parents=True, exist_ok=True)
    im = cv2.imread(str(MOCKUP))
    assert im is not None and im.shape[:2] == (1847, 851), "falta la maqueta o no mide 851 x 1847"
    H, W = im.shape[:2]
    b, g, r = [im[..., i].astype(np.int16) for i in range(3)]
    lum = 0.114 * b + 0.587 * g + 0.299 * r
    # --- que es interfaz: tinta burdeos, texto oscuro, letras blancas y todo lo que destaque de la pared
    ui = np.zeros((H, W), bool)
    ui[178:796] = True
    mask = ui & (((r - g > 46) & (r - b > 30)) | (lum < 150) | ((lum > 247) & (r - b < 16)))
    wall = cv2.medianBlur(im, 41).astype(np.int16)
    zone = np.zeros((H, W), bool)
    zone[178:796, 112:] = True
    zone[178:330] = True
    mask |= zone & (np.abs(im.astype(np.int16) - wall).max(axis=2) > 13)       # las rayitas rosa palido del hilo
    mask[300:796, :112] = False                                                 # la planta del borde izquierdo es arte
    mask[686:782, 408:762] = True                                               # boton con borde, palido por dentro
    mask[690:778, 92:396] = True                                                # boton relleno
    mask[1574:1618, 372:478] = True                                             # puntos
    mask[1636:1696, 396:456] = True                                             # flecha
    mask = cv2.morphologyEx(mask.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    mask = cv2.dilate(mask, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))) > 0
    # --- la textura del yeso la da la reconstruccion (FSR); los tonos, un relleno suave desde los bordes
    fsr = im.copy()
    for y0, y1 in ((150, 830), (1540, 1730)):
        dst = im[y0:y1].copy()
        cv2.xphoto.inpaint(im[y0:y1].copy(), (~mask[y0:y1]).astype(np.uint8) * 255, dst, cv2.xphoto.INPAINT_FSR_BEST)
        fsr[y0:y1] = dst
    img, valid = im.astype(np.float32), (~mask).astype(np.float32)
    smooth = img.copy()
    for sigma in (5, 9, 16, 28, 48, 80, 140):
        wsum = cv2.GaussianBlur(valid, (0, 0), sigma)
        fill = cv2.GaussianBlur(smooth * valid[..., None], (0, 0), sigma) / np.maximum(wsum, 1e-4)[..., None]
        take = (valid < .5) & (wsum > .22)
        smooth[take] = fill[take]
        valid[take] = 1
    smooth = cv2.GaussianBlur(smooth, (0, 0), 6)
    fine = fsr.astype(np.float32) - cv2.GaussianBlur(fsr.astype(np.float32), (0, 0), 6)
    m = cv2.GaussianBlur(mask.astype(np.float32), (0, 0), 2.5)[..., None]
    clean = np.clip(img * (1 - m) + (smooth + fine) * m, 0, 255).round().astype(np.uint8)
    scene = Image.fromarray(cv2.cvtColor(clean[178:1690], cv2.COLOR_BGR2RGB))   # de debajo de la franja a encima de la cenefa
    scene.save(out_dir / "portada.webp", "WEBP", quality=86, method=6)
    scene.save(out_dir / "portada.jpg", quality=84, optimize=True, progressive=True)
    print("wrote portada.webp + portada.jpg", scene.size)
    # --- la cenefa: borde de arriba ondulado, medido columna a columna y suavizado
    from scipy.signal import savgol_filter
    y0 = 1672
    band = im[y0:].copy()
    lab = cv2.cvtColor(band, cv2.COLOR_BGR2LAB).astype(np.float32)
    dist = cv2.blur(np.linalg.norm(lab - np.median(lab[:12].reshape(-1, 3), axis=0), axis=2), (5, 5))
    dist[:34, 370:482] = 0                                                      # la flecha de encima no es tela
    edge = np.full(W, float(band.shape[0]))
    for x in range(W):
        ys = np.nonzero(np.convolve(dist[:, x] > 9, np.ones(10), "valid") >= 9)[0]
        if len(ys):
            edge[x] = ys[0]
    edge = savgol_filter(cv2.medianBlur(edge.astype(np.float32).reshape(1, -1), 5).ravel(), 121, 3) + 5
    alpha = np.clip((np.arange(band.shape[0])[:, None] - edge[None, :]) / 1.6 + .5, 0, 1)
    top = int(np.floor(edge.min())) - 2
    rgba = np.dstack([cv2.cvtColor(band, cv2.COLOR_BGR2RGB), (alpha * 255).round().astype(np.uint8)])[top:]
    Image.fromarray(rgba, "RGBA").save(out_dir / "banda.webp", "WEBP", quality=88, method=6)
    print("wrote banda.webp", rgba.shape[1], "x", rgba.shape[0])
    print("borde de la cenefa (para la linea de puntadas del HTML): M" + " L".join("%d %.1f" % (x, edge[x] - top) for x in list(range(0, W, 37)) + [W - 1]))


MOCKUP_PATTERNS = ROOT / "design" / "maqueta-movil-3-patrones.png"


def phone_fabrics():
    """Las telas dobladas que acompanan al titulo «Patrones PDF» en el movil, sacadas de la maqueta de la duena
    (design/maqueta-movil-3-patrones.png). Se quita lo dibujado encima (la aguja, el hilo de puntadas y el
    icono del libro, que en la web son un SVG y texto real): todo eso cae sobre el papel y nunca sobre la tela,
    asi que la tela se protege por su contorno y no por su color, que es el mismo granate. Despues el papel
    se vuelve transparente, para que las telas se posen sobre el papel de la pagina sea cual sea su tono.
    Hace falta opencv-contrib (cv2.xphoto). Sale img/arte/m/telas.webp (291 x 364, con transparencia).
    `python scripts/build_arte.py portada` la rehace junto con la portada."""
    im = cv2.imread(str(MOCKUP_PATTERNS))
    assert im is not None and im.shape[:2] == (1848, 851), "falta la maqueta de patrones o no mide 851 x 1848"
    crop = im[236:600, 560:851].copy()
    H, W = crop.shape[:2]
    b, g, r = [crop[..., i].astype(np.int16) for i in range(3)]
    ink = ((r - g > 40) & (g < 150)) | ((0.114 * b + 0.587 * g + 0.299 * r) < 110)
    cloth = np.zeros((H, W), np.uint8)
    cv2.fillPoly(cloth, [np.array([(291, 56), (252, 80), (120, 176), (112, 204), (80, 230), (78, 296), (190, 324), (291, 364)], np.int32)], 1)
    mask = cv2.dilate((ink & (cloth == 0)).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11))) > 0
    mask &= cv2.erode(cloth, np.ones((3, 3), np.uint8)) == 0
    dst = crop.copy()
    cv2.xphoto.inpaint(crop, (~mask).astype(np.uint8) * 255, dst, cv2.xphoto.INPAINT_FSR_BEST)
    m = cv2.GaussianBlur(mask.astype(np.float32), (0, 0), 1.5)[..., None]
    clean = (crop * (1 - m) + dst * m).astype(np.float32)
    # el color del papel, que cambia despacio, se estima donde solo hay papel y se lleva a blanco
    hsv = cv2.cvtColor(clean.astype(np.uint8), cv2.COLOR_BGR2HSV)
    valid = cv2.erode(((hsv[..., 2] > 235) & (hsv[..., 1] < 48)).astype(np.uint8), np.ones((5, 5), np.uint8)).astype(np.float32)
    field = clean.copy()
    for sigma in (12, 30, 70, 160):
        wsum = cv2.GaussianBlur(valid, (0, 0), sigma)
        est = cv2.GaussianBlur(field * valid[..., None], (0, 0), sigma) / np.maximum(wsum, 1e-4)[..., None]
        take = (valid < .5) & (wsum > .1)
        field[take] = est[take]
        valid[take] = 1
    norm = np.clip(clean / np.maximum(cv2.GaussianBlur(field, (0, 0), 25), 1), 0, 1)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    edge = np.clip(np.minimum.reduce([xx / 46, yy / 30, (H - 1 - yy) / 46]), 0, 1)[..., None]
    norm = 1 - (1 - norm) * edge                                      # hacia los bordes, solo papel
    # de «papel blanco» a transparencia: sobre blanco se ve igual; sobre el papel de la pagina, se funde con el
    alpha = 1 - norm.min(axis=2, keepdims=True)
    alpha = np.clip((alpha - .035) / .965, 0, 1)                       # el grano del papel no cuenta como tinta
    colour = np.clip((norm - (1 - alpha)) / np.maximum(alpha, 1e-3), 0, 1)
    rgba = np.dstack([cv2.cvtColor((colour * 255).round().astype(np.uint8), cv2.COLOR_BGR2RGB), (alpha[..., 0] * 255).round().astype(np.uint8)])
    Image.fromarray(rgba, "RGBA").save(OUT / "m" / "telas.webp", "WEBP", quality=90, method=6)
    print("wrote telas.webp", W, "x", H)


SCENES = sorted((ROOT / "design").glob("patron-escena-*.png"))
SCENE_AR = 9 / 20             # ancho : alto de la escena ya recortada (el hueco de la tarjeta es alto y estrecho)
SCENE_F = 0.70                # parte del ancho de la escena que ocupa el cuadernillo
SCENE_SIZE = (540, 1200)
SCENE_V = {}                  # n -> altura del centro del cuadernillo dentro del recorte (0.5 = en medio)
# En pantallas anchas la tarjeta tiene sitio para ensenar la habitacion: mismo cuadernillo, recorte mas abierto.
SCENE_WIDE_AR = 2 / 3
SCENE_WIDE_F = 0.60               # la portada mas grande (escena 4) mide el 60 % del ancho del original: asi caben las cuatro igual
SCENE_WIDE_SIZE = (720, 1080)
SCENE_WIDE_V = {}
# n -> las 4 esquinas de la portada, a ojo, donde el hallazgo automatico se equivoca (en la 1 se lleva el sillon
# de mimbre entero); refine_cover las ajusta luego al borde real del papel
COVER_HINTS = {1: [(223, 600), (681, 600), (681, 1240), (223, 1240)]}
# Lo que se le pidio al generador de imagenes (Codex con el plan de ChatGPT, nunca la API de pago), con las dos
# fotos de portada de design/maqueta-movil-3-patrones.png como referencia. Comun a todas las escenas:
SCENE_BRIEF = """A sewing-pattern booklet STANDING upright in a warm, cosy home, like the right reference photo
(propped against the back of a wicker chair, soft window light), as a mock-up template: thin stapled booklet, A4
portrait, plain matte cream-white cover COMPLETELY BLANK; camera straight from the front at the booklet's height,
cover an almost perfect upright rectangle, whole cover visible and unobstructed, centred, about half of the
picture's width, a quarter of the height or more of scene above and below; cover softly and evenly lit. Warm golden
late-afternoon light, shallow depth of field, gently painterly photographic look; honey wood, wicker, cream linen,
deep red, sage green, a little mustard. No text anywhere, no people. Very tall portrait, 1:2."""
SCENE_PLACES = {
    1: "wicker armchair beside a window; booklet on the seat against the woven backrest; houseplant leaves top "
       "left; two white sheets with faint pencil construction lines behind it on the right; folded patchwork quilt "
       "(deep red, sage green, cream florals) on the seat and over the front edge",
    2: "rustic honey-coloured sideboard against a cream plastered wall; dried flowers on the wall above; wicker "
       "basket with rolled fabrics at the left edge, jug with daisies at the right edge; two wooden spools and "
       "brass scissors in front; drawer with a round knob and a cream linen runner below",
    3: "wooden sewing table; booklet against a vintage black sewing machine with gold decoration, out of focus "
       "behind and above; jar of daisies at the left edge; red pincushion, spool of cream thread and a stack of "
       "folded fabrics in front; a strip of patchwork quilt over the table's edge below",
    4: "cosy bedroom; bed with a honey-coloured wooden headboard against a cream wall; booklet on the bed against "
       "two plump pillows (sage-green gingham, deep red with small cream flowers); patchwork quilt of star blocks "
       "in deep red, sage green and cream below; bedside lamp with a linen shade top left; daisies in a small jug "
       "on a bedside table at the right edge",
}


def order_quad(q):
    """Cuatro esquinas en el sentido del reloj empezando por arriba-izquierda."""
    q = np.asarray(q, np.float32).reshape(4, 2)
    c = q.mean(axis=0)
    q = np.array(sorted(q, key=lambda p: np.arctan2(p[1] - c[1], p[0] - c[0])), np.float32)
    return np.roll(q, -int(np.argmin(q.sum(axis=1))), axis=0)


def find_cover(img):
    """El cuadernillo en blanco de una escena: la mancha clara que ocupa el centro. Devuelve sus cuatro esquinas."""
    H, W = img.shape[:2]
    mask = np.full((H, W), cv2.GC_PR_BGD, np.uint8)
    mid = mask[int(H * .30):int(H * .70), int(W * .22):int(W * .78)]
    mid[:] = cv2.GC_PR_FGD
    mask[int(H * .42):int(H * .58), int(W * .38):int(W * .62)] = cv2.GC_FGD          # el centro es cuadernillo seguro
    mask[:int(H * .10)] = mask[int(H * .90):] = cv2.GC_BGD
    mask[:, :int(W * .05)] = mask[:, int(W * .95):] = cv2.GC_BGD
    bg, fg = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
    small = cv2.resize(img, (W // 2, H // 2), interpolation=cv2.INTER_AREA)
    m = cv2.resize(mask, (W // 2, H // 2), interpolation=cv2.INTER_NEAREST)
    cv2.grabCut(small, m, None, bg, fg, 6, cv2.GC_INIT_WITH_MASK)
    m = np.where((m == cv2.GC_FGD) | (m == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((9, 9), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    m = np.where(lab == lab[H // 4, W // 4], 255, 0).astype(np.uint8)                 # el trozo que contiene el centro
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    cnt = max(cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[0], key=cv2.contourArea)
    hull = cv2.convexHull(cnt)
    for eps in np.linspace(.01, .08, 15):                                            # se simplifica hasta quedar con 4 lados
        approx = cv2.approxPolyDP(hull, eps * cv2.arcLength(hull, True), True)
        if len(approx) == 4:
            return order_quad(approx.reshape(4, 2) * 2)
    return order_quad(cv2.boxPoints(cv2.minAreaRect(cnt)) * 2)


def refine_cover(img, quad, reach=14):
    """Ajusta cada lado de la portada al borde real del papel: a lo largo del lado se busca, en perpendicular, el
    salto de claridad mas fuerte (papel claro dentro, lo de detras fuera) y se traza una recta por esos puntos."""
    L = cv2.GaussianBlur(cv2.cvtColor(img, cv2.COLOR_BGR2LAB)[:, :, 0].astype(np.float32), (0, 0), 1.2)
    H, W = L.shape
    centre = quad.mean(axis=0)
    lines = []
    for i in range(4):
        p, q = quad[i], quad[(i + 1) % 4]
        d = (q - p) / np.linalg.norm(q - p)
        nrm = np.array([-d[1], d[0]], np.float32)
        if np.dot(centre - p, nrm) > 0:
            nrm = -nrm                                                               # la normal mira hacia fuera
        pts = []
        for t in np.linspace(.12, .88, 60):                                          # lejos de las esquinas
            base = p + (q - p) * t
            offs = np.arange(-reach, reach + 1, dtype=np.float32)
            xs = np.clip(base[0] + offs * nrm[0], 0, W - 1).astype(np.float32)
            ys = np.clip(base[1] + offs * nrm[1], 0, H - 1).astype(np.float32)
            prof = cv2.remap(L, xs.reshape(1, -1), ys.reshape(1, -1), cv2.INTER_LINEAR).ravel()
            drop = prof[:-3] - prof[3:]                                              # dentro claro -> fuera oscuro
            k = int(np.argmax(drop))
            if drop[k] > 6:
                pts.append(base + (offs[k] + 1.5) * nrm)
        if len(pts) < 20:                                                            # lado sin borde claro: se deja como venia
            lines.append((p, d))
            continue
        pts = np.array(pts, np.float32)
        for _ in range(3):                                                           # recta robusta: se quitan los puntos que se salen
            vx, vy, x0, y0 = cv2.fitLine(pts, cv2.DIST_HUBER, 0, .01, .01).ravel()
            dist = np.abs((pts[:, 0] - x0) * vy - (pts[:, 1] - y0) * vx)
            keep = dist <= max(1.5, np.percentile(dist, 75))
            if keep.all():
                break
            pts = pts[keep]
        lines.append((np.array([x0, y0], np.float32), np.array([vx, vy], np.float32)))
    out = []
    for i in range(4):                                                               # cada esquina, donde se cruzan dos lados
        (p1, d1), (p2, d2) = lines[i - 1], lines[i]
        A = np.array([d1, -d2], np.float32).T
        t = np.linalg.solve(A, p2 - p1)
        out.append(p1 + t[0] * d1)
    return order_quad(out)


def phone_pattern_scenes(paths=None, out_dir=None, check=None, wide_dir=None):
    """Fotos de ambiente para las portadas de los patrones: design/patron-escena-N.png, pintadas con el generador
    de imagenes (un cuadernillo en blanco, de pie, en casa; ver SCENE_BRIEF). La web escribe encima el logo, el
    nombre del patron y su bloque, asi que aqui se localiza la portada en blanco, se endereza lo justo para que
    sea un rectangulo girado (la perspectiva no la sabe seguir el CSS), se recorta la escena alrededor del
    cuadernillo, siempre con la misma forma y el cuadernillo del mismo tamano, y se anota donde cae.
    Cada escena sale dos veces: alta y estrecha para el movil (img/arte/m/patron-escena-N.webp) y mas abierta,
    con mas habitacion alrededor, para pantallas anchas (img/arte/patron-escena-N.webp). Por pantalla salen las
    variables CSS de cada portada en cada recorte.
    `python scripts/build_arte.py escenas`."""
    paths = SCENES if paths is None else paths
    out_dir = (OUT / "m") if out_dir is None else out_dir
    wide_dir = OUT if wide_dir is None else wide_dir
    if not paths:
        raise SystemExit("No hay escenas en design/patron-escena-*.png")
    found = {}
    for path in paths:
        n = int(path.stem.rsplit("-", 1)[1])
        img = cv2.imread(str(path))
        H, W = img.shape[:2]
        quad = order_quad(COVER_HINTS[n]) if n in COVER_HINTS else find_cover(img)
        quad = refine_cover(img, quad)
        (cx, cy), (w, h), ang = cv2.minAreaRect(quad)
        if w > h:                                                  # minAreaRect elige el lado que quiere: se deja en vertical
            w, h, ang = h, w, ang - 90
        ang = (ang + 45) % 90 - 45
        rect = order_quad(cv2.boxPoints(((cx, cy), (w, h), ang)))
        M = cv2.getPerspectiveTransform(quad, rect)
        flat = cv2.warpPerspective(img, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)

        def crop(folder, ar, f, size, v, label):
            tw = w / f                                             # recorte: el cuadernillo siempre ocupa lo mismo
            th = tw / ar
            if tw > W or th > H:
                k = min(W / tw, H / th)
                print("  aviso: la escena %d se queda corta alrededor del cuadernillo (%.0f%% de lo pedido)" % (n, 100 * k))
                tw, th = tw * k, tw * k / ar
            tw, th = int(round(tw)), int(round(th))
            x0 = int(round(np.clip(cx - tw / 2, 0, W - tw)))
            y0 = int(round(np.clip(cy - th * v, 0, H - th)))
            out = cv2.resize(flat[y0:y0 + th, x0:x0 + tw], size, interpolation=cv2.INTER_AREA)
            folder.mkdir(parents=True, exist_ok=True)
            Image.fromarray(cv2.cvtColor(out, cv2.COLOR_BGR2RGB)).save(folder / f"patron-escena-{n}.webp", "WEBP", quality=84, method=6)
            css = "--cx:%.2f%%;--cy:%.2f%%;--cw:%.2f%%;--ch:%.2f%%;--rot:%.2fdeg" % (100 * (cx - x0) / tw, 100 * (cy - y0) / th, 100 * w / tw, 100 * h / th, ang)
            print("wrote %spatron-escena-%d.webp %s de %dx%d | portada %s | enderezado: hasta %.0f px"
                  % (label, n, size, W, H, css, float(np.abs(quad - rect).max())))
            return (x0, y0, tw, th), css

        box, css = crop(out_dir, SCENE_AR, SCENE_F, SCENE_SIZE, SCENE_V.get(n, .5), "m/")
        wide_box, wide_css = crop(wide_dir, SCENE_WIDE_AR, SCENE_WIDE_F, SCENE_WIDE_SIZE, SCENE_WIDE_V.get(n, .5), "")
        found[n] = {"quad": quad, "rect": rect, "crop": box, "css": css, "wide": {"crop": wide_box, "css": wide_css}}
        if check is not None:                                      # para mirar a ojo donde se ha puesto la portada
            dbg = img.copy()
            cv2.polylines(dbg, [quad.astype(np.int32)], True, (0, 0, 255), 2)
            for (x0, y0, tw, th), colour in ((box, (255, 160, 0)), (wide_box, (0, 200, 0))):
                cv2.rectangle(dbg, (x0, y0), (x0 + tw, y0 + th), colour, 2)
            cv2.imwrite(str(check / f"comprobar-escena-{n}.jpg"), dbg)
    return found


if __name__ == "__main__":
    import sys
    if "bands" in sys.argv[1:]:        # solo las dos bandas, sin rehacer la portada
        bands(cv2.imread(str(SRC)))
    elif "thumbs" in sys.argv[1:]:
        shop_thumbs()
    elif "phone" in sys.argv[1:]:      # solo las teselas del movil
        phone_shop()
    elif "wings" in sys.argv[1:]:      # solo las alas de la portada de escritorio
        hero_wings()
    elif "escenas" in sys.argv[1:]:    # solo las fotos de ambiente de los patrones
        phone_pattern_scenes()
    elif "portada" in sys.argv[1:]:    # solo el arte del movil, sacado de las maquetas
        phone_opening()
        phone_fabrics()
    elif "hero" in sys.argv[1:]:       # solo la portada por capas, y las alas que salen de ella
        hero_scene(cv2.imread(str(SRC)))
        hero_wings()
    else:
        main()
