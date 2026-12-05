#!/usr/bin/env python3
"""Pictures of the wide-screen (PC) layout, cut from three generated masters in design/.

Phones and computers share the same pictures: the PC opening is the phone's opening picture
(img/arte/m/portada.jpg) repainted wider, and the banners and side pictures are cuts of the same masters.

  design/pc-portada.png          the earlier opening scene, 2:1, still the source of the contact flowers (generated from the phone's portada, OpenAI Images API, 2026-12-05)
  design/pc-portada-colcha.png   the opening with the quilt hanging across the bottom, 3:2, flat blue under its hem (Codex, 2026-12-05)
  design/movil-portada-colcha.png the same opening for phones, 1:2, flat blue under the hem (Codex, 2026-12-05)
  design/pc-banner-coleccion-estante.png  pieces of the collection on a shelf, for the Colección banner (Codex, 2026-12-05)
  design/banda-encargo.png, design/banda-transfers.png   deep pink bands with sewing things / a printed fabric at the right (Codex, 2026-12-05)
  design/pc-banner-coleccion.png the same objects arranged for the Colección banner, 3:1
  design/pc-banner-patrones.png  fabrics, basket and sewing things on the table, 3:1
  design/pc-sobre-manos.png      hands sewing a quilt, 3:2
  design/pc-tesela-patrones.png  sewn quilt blocks on the table, 3:2, for the Patrones tile
  design/pc-banda.png            a strip of patchwork panels, for the border at the foot of the PC opening

  python scripts/build_pc_arte.py                      writes img/arte/*.webp and img/arte/m/telas.webp
  python scripts/build_pc_arte.py OUT_DIR [SRC_DIR]    writes somewhere else / reads the masters from somewhere else
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "img" / "arte"
SRC = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "design"
LIGHT = 1.0                    # how strong the window light and its shadows are on the page's wall
PALE = .60                     # how much paler than the opening's wall the wall of the page is
FLAT = (0xF8, 0xDF, 0xBC)      # the wall colour the banners melt into on their left (also in css: --banner-wall)


def save(im, name, width, q=82):
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    f = OUT / name
    f.parent.mkdir(parents=True, exist_ok=True)
    im.save(f, "WEBP", quality=q, method=6)
    print("wrote %s %dx%d %d KB" % (name, im.width, im.height, f.stat().st_size // 1024))


def melt_left(im, upto):
    """Fade the left part of a banner (0..upto of its width) into the flat wall colour."""
    a = np.asarray(im.convert("RGB"), dtype=np.float32)
    w = a.shape[1]
    t = np.clip(np.arange(w) / (upto * w), 0, 1)
    t = (t * t * (3 - 2 * t))[None, :, None]
    return Image.fromarray((a * t + np.array(FLAT, np.float32) * (1 - t)).round().astype(np.uint8))


def matte(im, shadow=(74, 38, 18), strength=.30, drop=.012, blur=.014):
    """Blue-key cut-out for the opening pictures whose quilt hangs over the page: everything under the quilt's hem
    was painted flat blue; it becomes transparent, with a soft shadow of the hem. Returns the RGBA picture cropped
    just under the hem, and the row where the hem's highest point is."""
    from PIL import ImageFilter
    a = np.asarray(im.convert("RGB"), dtype=np.float32)
    k = a[..., 2] - np.maximum(a[..., 0], a[..., 1])                  # how blue: 255 on the key, negative on fabric
    al = 1 - np.clip(k / 190, 0, 1)
    H = al.shape[0]
    al[: int(H * .5)] = 1                                             # the key is only ever at the bottom
    al = np.asarray(Image.fromarray((al * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.7)), dtype=np.float32) / 255
    t = np.clip(al, .08, 1)[..., None]                                # take the blue out of the half-covered pixels
    rgb = np.clip((a - (1 - t) * np.array([0, 0, 255], np.float32)) / t, 0, 255)
    for n in (3, 6):                                                  # the hem's last pixels take the fabric colour just above them
        up = np.roll(rgb, n, axis=0); upa = np.roll(al, n, axis=0)
        fix = (al < .995) & (upa > al)
        rgb[fix] = up[fix]; al2 = np.where(fix, np.maximum(al, 0), al)
    rgb[..., 2] = np.where(al < .995, np.minimum(rgb[..., 2], np.maximum(rgb[..., 0], rgb[..., 1]) * .9), rgb[..., 2])
    d = max(2, round(H * drop))
    sh = np.zeros_like(al); sh[d:] = al[:-d]
    sh = np.asarray(Image.fromarray((sh * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(H * blur)), dtype=np.float32) / 255 * strength
    oa = al + sh * (1 - al)
    orgb = (rgb * al[..., None] + np.array(shadow, np.float32) * (sh * (1 - al))[..., None]) / np.clip(oa, 1e-4, 1)[..., None]
    out = Image.fromarray(np.dstack([np.clip(orgb, 0, 255), oa * 255]).astype(np.uint8), "RGBA")
    top = int(np.where((al < .5).any(axis=1))[0][0])
    bottom = int(np.where((oa > .02).any(axis=1))[0][-1]) + 2
    return out.crop((0, 0, out.width, min(H, bottom))), top


def ramp(n, a, b):
    """0 up to a, 1 from b on (fractions of n), smooth in between."""
    t = np.clip((np.arange(n) / max(1, n - 1) - a) / max(1e-6, b - a), 0, 1)
    return t * t * (3 - 2 * t)


def melt(im, left=None, top=None, bottom=None, right=None):
    """The picture with its edges faded to nothing, so that it melts into the wall of the page behind it."""
    im = im.convert("RGB"); w, h = im.size
    ax = ramp(w, *left) if left else np.ones(w)
    if right: ax = ax * ramp(w, *right)[::-1]
    ay = np.ones(h)
    if top: ay *= ramp(h, *top)
    if bottom: ay *= ramp(h, *bottom)[::-1]
    out = im.convert("RGBA"); out.putalpha(Image.fromarray((np.outer(ay, ax) * 255).astype(np.uint8)))
    return out


def towall(im, box, flat):
    """Brings the wall of a picture to the paler wall colour of the page (`flat`), leaving everything that is not wall
    as it is. `box` is a patch of plain wall in the picture; wall is whatever has that patch's hue, lit or in shadow."""
    a = np.asarray(im.convert("RGB"), dtype=np.float32)
    ref = np.median(np.asarray(im.convert("RGB").crop(box), dtype=np.float32).reshape(-1, 3), axis=0)
    chroma = a / np.clip(a.sum(axis=2, keepdims=True), 1, None)
    d = np.linalg.norm(chroma - ref / ref.sum(), axis=2)
    w = np.clip(1 - d / .034, 0, 1)
    w = np.asarray(Image.fromarray((w * 255).astype(np.uint8)).filter(__import__("PIL.ImageFilter", fromlist=["x"]).GaussianBlur(1.2)), dtype=np.float32)[..., None] / 255
    return Image.fromarray(np.clip(a * (1 + (np.asarray(flat, np.float32) / ref - 1) * w), 0, 255).round().astype(np.uint8))


SQUASH = (2048 / 388) / 3      # the two generated bands were painted 3:1 and saved 2048x388: flattened by this much
BANDS = {"banda-encargo": (1200, 40), "banda-transfers": (1000, 22)}   # where the things start (x), first row kept (y)


def unsquash(im, x0, y0, s=.70):
    """Give a flattened band its true proportions back and keep its 2048x388 shape. The part with the things
    (x0 to the right edge) is drawn at one scale in both directions (s across, s * SQUASH down), anchored to the
    right edge; the plain pink on its left, with the stitched line, takes the same scale down and fills the
    width that is left, so the line meets itself at the join. Rows y0.. of the band are kept."""
    W, H = im.size
    vy = s * SQUASH
    join = W - (W - x0) * s
    right = im.transform((W, H), Image.AFFINE, (1 / s, 0, W * (1 - 1 / s), 0, 1 / vy, y0), Image.BICUBIC)
    left = im.transform((W, H), Image.AFFINE, (x0 / join, 0, 0, 0, 1 / vy, y0), Image.BICUBIC)
    t = np.clip((np.arange(W) - (join - 30)) / 60, 0, 1)[None, :, None]
    out = np.asarray(left, np.float32) * (1 - t) + np.asarray(right, np.float32) * t
    return Image.fromarray(out.round().astype(np.uint8))


def bands(ref_file):
    """The two generated deep pink bands, at true proportions, their pink brought to the workshop band's pink."""
    ref = np.median(np.asarray(Image.open(ref_file).convert("RGB").crop((200, 60, 1100, 200)), dtype=np.float32).reshape(-1, 3), axis=0)
    for name, (x0, y0) in BANDS.items():
        b = unsquash(Image.open(SRC / (name + ".png")).convert("RGB").resize((2048, 388), Image.LANCZOS), x0, y0)
        towall(b, (200, 60, 1100, 200), ref).save(OUT / (name + ".jpg"), quality=88)
        print("wrote %s.jpg" % name)


def main():
    hero = Image.open(SRC / "pc-portada.png").convert("RGB")           # 2560x1280
    W, H = hero.size
    # the opening: the quilt hangs over the front of the table and its hem over the page (owner's mock-up
    # design/maqueta-pc-6-transicion.png). css/clop.css needs the two numbers printed here (--hang).
    cut, top = matte(Image.open(SRC / "pc-portada-colcha.png"))
    save(cut, "hero-pc.webp", 1920, 86)
    print("   hero-pc: height/width %.4f, hanging part %.4f of the height" % (cut.height / cut.width, (cut.height - top) / cut.height))
    # the picture a shared link shows (og:image, 1200x630): the same opening, cut above the flat blue so the quilt runs out of the frame
    share = Image.open(SRC / "pc-portada-colcha.png").convert("RGB")
    sh = round(share.width * 630 / 1200)
    share.crop((0, 96, share.width, 96 + sh)).resize((1200, 630), Image.LANCZOS).save(OUT / "compartir.jpg", quality=86, optimize=True, progressive=True)
    # the same opening for phones: its own tall picture of the same scene
    cut, top = matte(Image.open(SRC / "movil-portada-colcha.png"))     # 887x1774
    save(cut, "m/portada.webp", 887, 86)
    flat = Image.new("RGBA", cut.size, (0xFB, 0xE2, 0xC0, 255)); flat.alpha_composite(cut)
    flat.convert("RGB").save(OUT / "m" / "portada.jpg", quality=84)    # for browsers without WebP: the page colour under the hem
    print("   m/portada: %dx%d, height/width %.4f, hanging part %.4f of the height" % (cut.width, cut.height, cut.height / cut.width, (cut.height - top) / cut.height))

    # Colección banner: its own fuller arrangement of the same scene, 3:1
    # the wall of the whole page: the plaster wall of the opening with its window light, on a paler base, fading to
    # the flat wall colour on the right (css: body::before and --cream)
    wall = np.asarray(Image.open(SRC / "pc-portada-colcha.png").convert("RGB").crop((0, 0, 1000, 620)), dtype=np.float32)   # above the things on the table
    plain = np.median(wall[:, 930:].reshape(-1, 3), axis=0)            # the wall where no window light falls
    flat = (plain * (1 - PALE) + np.array((0xFB, 0xE2, 0xC0), np.float32) * PALE).round()
    t = ramp(1000, .58, .98)[None, :, None]
    lit = np.clip(flat + (wall - plain) * LIGHT, 0, 255)               # the light and the shadows, laid on the paler base
    lit = lit * (1 - t) + flat * t
    # the climbing leaves at the left become their own layer so the page can sway them; the wall behind them is
    # filled from the plaster around (a wide blur of the wall without the leaves)
    from PIL import ImageFilter
    green = np.clip((lit[..., 1] - lit[..., 0] + 34) / 26, 0, 1) * np.clip((228 - lit[..., 0]) / 24, 0, 1); green[:, 130:] = 0   # green and not a patch of light
    a = Image.fromarray((green * 255).astype(np.uint8))
    soft = np.asarray(a.filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255
    hole = np.asarray(a.filter(ImageFilter.MaxFilter(21)).filter(ImageFilter.GaussianBlur(5)), np.float32)[..., None] / 255
    keep = 1 - np.clip(hole * 3, 0, 1)
    import cv2
    num = cv2.GaussianBlur((lit * keep).astype(np.float32), (0, 0), 26)      # in float: no banding
    den = cv2.GaussianBlur(keep.astype(np.float32), (0, 0), 26)
    den = den[..., None] if den.ndim == 2 else den
    fill = num / np.maximum(den, 1e-4)
    bare = lit * (1 - np.clip(hole * 3, 0, 1)) + fill * np.clip(hole * 3, 0, 1)
    save(Image.fromarray(np.clip(bare, 0, 255).round().astype(np.uint8)), "pared-luz.webp", 1000, 92)
    # the same wall with the window light stronger: the page fades it in and out over the first, in place
    d = bare - flat
    save(Image.fromarray(np.clip(flat + np.where(d > 0, d * 1.5, d * 1.2), 0, 255).round().astype(np.uint8)), "pared-luz-b.webp", 1000, 92)
    leaves = np.dstack([np.clip(lit, 0, 255), soft[..., None] * 255]).round().astype(np.uint8)[:, :130]
    save(Image.fromarray(leaves, "RGBA"), "pared-hojas.webp", 130, 90)
    print("   pared-luz: flat wall colour #%02X%02X%02X" % tuple(int(v) for v in flat))

    # Contact: the jug of flowers from the same scene
    save(melt(towall(hero.crop((round(.815 * W), round(.14 * H), W, round(.93 * H))), (10, 10, 140, 120), flat), right=(0, .45), bottom=(0, .09), top=(0, .34)), "contacto-flores.webp", 640, 86)   # melts into the page's wall

    # (the earlier Colección banner, design/pc-banner-coleccion.png, repeated the opening's scene and is no longer used)
    # Colección banner: pieces of the collection on a shelf; its left, top and bottom melt into the page's wall
    save(melt(towall(Image.open(SRC / "pc-banner-coleccion-estante.png"), (1500, 20, 2100, 110), flat), left=(.22, .50), top=(.02, .17), bottom=(.02, .15)), "banner-coleccion.webp", 2172, 86)


    pat = Image.open(SRC / "pc-banner-patrones.png").convert("RGB")    # 2880x960
    save(melt(towall(pat.crop((0, 0, pat.width, round(pat.height * .955))), (1300, 20, 1700, 90), flat), left=(.30, .56), top=(0, .16)), "banner-patrones.webp", 2560, 86)   # its left and top melt into the page's wall

    # the same fabrics for the phone's Patrones heading: a cut-out that fades into the page
    pw, ph = pat.size
    cw = round(ph * 291 / 364)
    cut = pat.crop((pw - cw, 0, pw, ph)).convert("RGBA")
    yy, xx = np.mgrid[0:ph, 0:cw].astype(np.float32)
    ax = np.clip(xx / (cw * .5), 0, 1)
    ay = np.clip(yy / (ph * .22), 0, 1) * np.clip((ph - yy) / (ph * .2), 0, 1)
    s = lambda v: v * v * (3 - 2 * v)
    cut.putalpha(Image.fromarray((s(ax) * s(ay) * 255).astype(np.uint8)))
    save(cut, "m/telas.webp", 582, 84)

    save(Image.open(SRC / "pc-sobre-manos.png").convert("RGB"), "sobre-manos.webp", 1400)

    # the Patrones tile under the opening: sewn quilt blocks on the table (same photo on phones and wide screens)
    t = Image.open(SRC / "pc-tesela-patrones.png").convert("RGB").resize((900, 600), Image.LANCZOS)
    save(t, "tesela-patrones.webp", 900)
    t.save(OUT / "tesela-patrones.jpg", quality=84)

    # the patchwork border at the foot of the opening, for wide screens: a slice of the strip with the same wavy
    # top edge as the phone's border (the stitched line drawn over it is the path in index.html, .hm-band)
    strip = Image.open(SRC / "pc-banda.png").convert("RGB")           # 2880x960
    bw, bh = strip.width, round(strip.width * .09)
    band = strip.crop((0, 350, bw, 350 + bh)).convert("RGBA")
    pts = [(0, 4), (37, 11), (74, 22), (111, 34.5), (148, 46), (185, 56), (222, 64), (259, 70), (296, 74.5), (333, 77), (370, 77.5),
           (407, 75.5), (444, 72), (481, 67), (518, 61), (555, 55.5), (592, 50), (629, 45.5), (666, 39), (703, 29), (740, 17.5),
           (777, 4.5), (814, -6), (851, -6)]
    xs = np.arange(bw) * 851 / (bw - 1)
    edge = (np.interp(xs, [q[0] for q in pts], [q[1] for q in pts]) + 5) / 173 * bh      # 5 units under the stitched line
    yy = np.arange(bh, dtype=np.float32)[:, None]
    band.putalpha(Image.fromarray((np.clip((yy - edge[None, :]) / 1.5, 0, 1) * 255).astype(np.uint8)))
    save(band, "banda-pc.webp", 2880, 84)

    # two more deep pink bands in the manner of "Del taller a tus manos" (img/arte/taller.jpg): custom orders and
    # transfers. Their pink is brought to the workshop band's pink.
    bands(OUT / "taller.jpg")


if __name__ == "__main__":
    if "--bands" in sys.argv:          # only the two bands:  python scripts/build_pc_arte.py --bands
        OUT, SRC = ROOT / "img" / "arte", ROOT / "design"
        bands(OUT / "taller.jpg")
    else:
        main()
