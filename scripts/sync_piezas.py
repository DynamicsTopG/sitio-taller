#!/usr/bin/env python3
"""Sincroniza las piezas del formulario de Google con la web.

Lee el CSV publicado de la hoja de respuestas (variable SHEET_CSV_URL),
descarga las fotos nuevas de Google Drive, las procesa con Pillow y
regenera por completo:

  - _data/piezas.json  (registro de datos, artefacto generado)
  - index.html         (tarjetas entre CLOP:PIEZAS-START/END y
                        JSON-LD entre CLOP:PIEZAS-LD-START/END)

La hoja de calculo es la unica fuente de verdad: todo lo generado se
reescribe entero en cada ejecucion. No editar a mano ni el JSON ni los
bloques marcados de index.html.

SHEET_CSV_URL puede ser una URL https o la ruta de un CSV local (pruebas
y migracion). Las celdas de foto aceptan o bien un enlace de Drive del
formulario o bien una ruta relativa del repositorio (p. ej. img/post-01.jpg),
que se usa tal cual sin descargar nada.
"""

import csv
import html
import io
import json
import os
import re
import sys
import unicodedata
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX_PATH = ROOT / "index.html"
JSON_PATH = ROOT / "_data" / "piezas.json"
IMG_DIR = ROOT / "img" / "piezas"

SITE_URL = "https://www.cloppatchwork.com/"

CARDS_START = "<!-- CLOP:PIEZAS-START -->"
CARDS_END = "<!-- CLOP:PIEZAS-END -->"
LD_START = "<!-- CLOP:PIEZAS-LD-START -->"
LD_END = "<!-- CLOP:PIEZAS-LD-END -->"

MAX_SIDE = 1600
JPEG_QUALITY = 82
MINI_DIR = IMG_DIR / "mini"      # fotos ligeras para las tarjetas; la ventana de detalle carga la original
MINI_WIDTH = 720

# Estado -> (clase del chip, clave i18n del chip)
STATUS_MAP = {
    "pieza única": ("chip-ok", "chip-uni"),
    "pieza unica": ("chip-ok", "chip-uni"),
    "por encargo": ("chip-warn", "chip-ord"),
    "vendido": ("chip-last", "chip-sold"),
    "vendidos": ("chip-last", "chip-sold"),
}

TS_FORMATS = (
    "%d/%m/%Y %H:%M:%S",
    "%d/%m/%Y %H:%M",
    "%m/%d/%Y %H:%M:%S",
    "%Y-%m-%d %H:%M:%S",
)


def log(msg):
    print(msg, flush=True)


def die(msg):
    print(f"ERROR: {msg}", file=sys.stderr, flush=True)
    sys.exit(1)


# ---------------------------------------------------------------- CSV

def fetch_csv(url):
    """Devuelve el texto CSV. Cualquier fallo es fatal: no se publica nada."""
    if not url.lower().startswith("http"):
        path = Path(url)
        if not path.is_file():
            die(f"CSV local no encontrado: {url}")
        return path.read_text(encoding="utf-8-sig")
    import requests
    resp = requests.get(url, timeout=60)
    if resp.status_code != 200:
        die(f"El CSV respondio {resp.status_code}")
    ctype = resp.headers.get("Content-Type", "")
    if "html" in ctype.lower():
        die("La URL del CSV devolvio HTML; revisa el enlace de 'Publicar en la web'")
    resp.encoding = "utf-8"
    return resp.text


def resolve_columns(fieldnames):
    """Mapea encabezados de la hoja (español, con posibles retoques) a claves."""
    norm = {h: (h or "").strip().lower() for h in fieldnames}

    def find(pred):
        for original, lowered in norm.items():
            if pred(lowered):
                return original
        return None

    cols = {
        "timestamp": find(lambda h: h.startswith("marca temporal") or h.startswith("timestamp")),
        "name": find(lambda h: h.startswith("nombre de la pieza")),
        "description": find(lambda h: h == "descripción" or h == "descripcion"),
        "photo": find(lambda h: h.startswith("foto")),
        "alt": find(lambda h: h.startswith("descripción de la foto") or h.startswith("descripcion de la foto")),
        "status": find(lambda h: h == "estado"),
        "price": find(lambda h: h.startswith("precio")),
        "instagram": find(lambda h: h.startswith("enlace")),
        "hide": find(lambda h: h == "ocultar"),
        "order": find(lambda h: h == "orden"),
        "name_en": find(lambda h: h in ("nombre en", "name en")),
        "description_en": find(lambda h: h in ("descripción en", "descripcion en")),
    }
    required = ["timestamp", "name", "description", "photo", "alt", "status"]
    missing = [k for k in required if cols[k] is None]
    if missing:
        die(f"Faltan columnas en el CSV: {missing}. Encabezados: {fieldnames}")
    return cols


def parse_timestamp(raw):
    raw = (raw or "").strip()
    for fmt in TS_FORMATS:
        try:
            return datetime.strptime(raw, fmt)
        except ValueError:
            pass
    try:
        return datetime.fromisoformat(raw)
    except ValueError:
        return None


# ---------------------------------------------------------------- datos

def slugify(name):
    s = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s).strip("-").lower()
    return s or "pieza"


def normalize_price(raw):
    raw = (raw or "").replace("€", "").replace("EUR", "").strip()
    if not raw:
        return None
    if not re.fullmatch(r"\d{1,5}([.,]\d{1,2})?", raw):
        log(f"  aviso: precio no reconocido «{raw}», se omite")
        return None
    value = float(raw.replace(",", "."))
    return f"{value:.2f}".replace(".", ",") + " €"


def normalize_instagram(raw):
    raw = (raw or "").strip()
    if not raw:
        return None
    if not re.match(r"https?://(www\.)?instagram\.com/", raw):
        log(f"  aviso: enlace no es de instagram.com «{raw}», se omite")
        return None
    return raw


def extract_drive_ids(cell):
    return re.findall(r"[-\w]{25,}", cell or "")


# ---------------------------------------------------------------- Drive

def download_drive_file(file_id):
    """Descarga un archivo de Drive publico. Gestiona el interstitial de confirmacion."""
    import requests
    session = requests.Session()
    urls = [
        f"https://drive.usercontent.google.com/download?id={file_id}&export=download",
        f"https://drive.google.com/uc?export=download&id={file_id}",
    ]
    for url in urls:
        resp = session.get(url, timeout=120)
        if resp.status_code != 200:
            continue
        ctype = resp.headers.get("Content-Type", "").lower()
        if "text/html" in ctype:
            m = re.search(r'name="confirm"\s+value="([^"]+)"', resp.text) or \
                re.search(r"confirm=([0-9A-Za-z_-]+)", resp.text)
            if not m:
                continue
            resp = session.get(f"{url}&confirm={m.group(1)}", timeout=120)
            if resp.status_code != 200 or "text/html" in resp.headers.get("Content-Type", "").lower():
                continue
        return resp.content
    return None


def process_image(raw_bytes, dest_path):
    """Endereza, reduce y comprime. Devuelve True si el archivo cambio."""
    from PIL import Image, ImageOps
    try:
        img = Image.open(io.BytesIO(raw_bytes))
        img.load()
    except Exception as exc:
        log(f"  aviso: los bytes descargados no son una imagen valida ({exc})")
        return None
    img = ImageOps.exif_transpose(img)
    img = img.convert("RGB")
    if max(img.size) > MAX_SIDE:
        img.thumbnail((MAX_SIDE, MAX_SIDE), Image.LANCZOS)
    buf = io.BytesIO()
    img.save(buf, "JPEG", quality=JPEG_QUALITY, optimize=True, progressive=True)
    new_bytes = buf.getvalue()
    if dest_path.is_file() and dest_path.read_bytes() == new_bytes:
        return False
    dest_path.parent.mkdir(parents=True, exist_ok=True)
    dest_path.write_bytes(new_bytes)
    return True


# ---------------------------------------------------------------- registro

def build_records(rows, cols):
    """Filtra, deduplica por slug (gana la fila mas reciente) y construye registros."""
    survivors = []
    for idx, row in enumerate(rows, start=2):  # fila 1 = encabezados
        name = (row.get(cols["name"]) or "").strip()
        desc = (row.get(cols["description"]) or "").strip()
        photo = (row.get(cols["photo"]) or "").strip()
        if not name or not desc or not photo:
            log(f"  fila {idx}: incompleta (nombre/descripcion/foto), se omite")
            continue
        hide = (row.get(cols["hide"]) or "").strip().lower() if cols["hide"] else ""
        if hide in ("si", "sí"):
            log(f"  fila {idx}: oculta ({name})")
            continue
        ts = parse_timestamp(row.get(cols["timestamp"]))
        survivors.append({"idx": idx, "ts": ts, "row": row, "name": name})

    # slugs deterministas; colisiones de piezas distintas -> sufijo en orden temporal
    survivors.sort(key=lambda r: (r["ts"] or datetime.min, r["idx"]))
    slug_by_name = {}
    taken = {}
    for r in survivors:
        if r["name"] in slug_by_name:
            r["slug"] = slug_by_name[r["name"]]
            continue
        base = slugify(r["name"])
        slug, n = base, 1
        while slug in taken and taken[slug] != r["name"]:
            n += 1
            slug = f"{base}-{n}"
            log(f"  aviso: slug duplicado «{base}» -> «{slug}» ({r['name']})")
        slug_by_name[r["name"]] = slug
        taken[slug] = r["name"]
        r["slug"] = slug

    # ultima fila por slug = version vigente (reenvio del formulario = edicion)
    latest = {}
    for r in survivors:
        latest[r["slug"]] = r

    records = []
    images_downloaded = 0
    for r in latest.values():
        row, slug = r["row"], r["slug"]
        photo_cell = (row.get(cols["photo"]) or "").strip()

        if photo_cell.startswith("img/"):
            image_path = photo_cell            # ruta del repo: se usa tal cual
            if not (ROOT / image_path).is_file():
                log(f"  aviso: {image_path} no existe en el repo ({r['name']})")
        else:
            ids = extract_drive_ids(photo_cell)
            if not ids:
                log(f"  fila {r['idx']}: celda de foto sin ID de Drive, se omite ({r['name']})")
                continue
            dest = IMG_DIR / f"{slug}.jpg"
            raw = download_drive_file(ids[0])
            if raw is None:
                if dest.is_file():
                    log(f"  aviso: no se pudo descargar la foto de «{r['name']}», se conserva la anterior")
                else:
                    log(f"  fila {r['idx']}: no se pudo descargar la foto, se omite ({r['name']})")
                    continue
            else:
                changed = process_image(raw, dest)
                if changed is None:
                    if not dest.is_file():
                        log(f"  fila {r['idx']}: la foto no es una imagen valida, se omite ({r['name']})")
                        continue
                elif changed:
                    images_downloaded += 1
            image_path = f"img/piezas/{slug}.jpg"

        status = (row.get(cols["status"]) or "").strip()
        if status.lower() not in STATUS_MAP:
            log(f"  aviso: estado desconocido «{status}» en «{r['name']}», se muestra como pieza unica")

        order_raw = (row.get(cols["order"]) or "").strip() if cols["order"] else ""
        order = int(order_raw) if order_raw.isdigit() else None

        records.append({
            "submitted": r["ts"].isoformat() if r["ts"] else None,
            "name": r["name"],
            "slug": slug,
            "description": (row.get(cols["description"]) or "").strip(),
            "image": image_path,
            "alt": (row.get(cols["alt"]) or "").strip(),
            "status": status or "Pieza única",
            "price": normalize_price(row.get(cols["price"]) if cols["price"] else ""),
            "instagram": normalize_instagram(row.get(cols["instagram"]) if cols["instagram"] else ""),
            "order": order,
            "name_en": (row.get(cols["name_en"]) or "").strip() or None if cols["name_en"] else None,
            "description_en": (row.get(cols["description_en"]) or "").strip() or None if cols["description_en"] else None,
        })

    # orden de aparicion: Orden asc primero, resto por fecha desc (nuevo arriba)
    with_order = sorted([x for x in records if x["order"] is not None], key=lambda x: x["order"])
    without = sorted([x for x in records if x["order"] is None],
                     key=lambda x: x["submitted"] or "", reverse=True)
    return with_order + without, images_downloaded


# ---------------------------------------------------------------- render

def sin_rayas(text):
    """La web no lleva rayas largas (decision de la duena, 2026-12-05): un inciso entre rayas pasa a ir
    entre comas y una raya suelta pasa a coma. Se aplica a nombres y descripciones al generar la pagina."""
    raya = "\u2014"
    if not text or raya not in text:
        return text
    hueco = r"\s*"
    inciso = hueco + raya + hueco + "([^" + raya + "]+?)" + hueco + raya + hueco
    text = re.sub(inciso + r"(?=[.,;:!?)]|$)", lambda m: ", " + m.group(1), text)   # inciso al final de la frase
    text = re.sub(inciso, lambda m: ", " + m.group(1) + ", ", text)                 # inciso en medio
    text = re.sub(hueco + raya + hueco, ", ", text)                                 # raya suelta
    return re.sub(r",\s*,", ",", text).strip()


def limpiar(records):
    for rec in records:
        for key in ("name", "description", "name_en", "description_en"):
            if rec.get(key):
                rec[key] = sin_rayas(rec[key])
    return records


def esc(text):
    return html.escape(text, quote=False)


def esc_attr(text):
    return html.escape(text, quote=True)


STATUS_SLUG = {"chip-uni": "unica", "chip-ord": "encargo", "chip-sold": "vendido"}


def card_image(image_path):
    """Version ligera de la foto para la tarjeta (MINI_WIDTH px de ancho). Las fotos de
    Instagram llegan a 1440 px: en la rejilla sobran y pesan; en la ventana de detalle
    si se usan enteras (atributo data-full). Si algo falla se usa la original."""
    src = ROOT / image_path
    dest = MINI_DIR / (Path(image_path).stem + ".jpg")
    try:
        from PIL import Image
        if not dest.is_file() or dest.stat().st_mtime < src.stat().st_mtime:
            with Image.open(src) as im:
                if im.width <= MINI_WIDTH * 1.15:
                    return image_path
                im = im.convert("RGB")
                im.thumbnail((MINI_WIDTH, MINI_WIDTH * 4))
                MINI_DIR.mkdir(parents=True, exist_ok=True)
                im.save(dest, "JPEG", quality=78, optimize=True, progressive=True)
        return dest.relative_to(ROOT).as_posix()
    except Exception as exc:
        log(f"  aviso: sin miniatura para {image_path} ({exc})")
        return image_path


WEBP_WIDTHS = (480, 600, 720)   # versiones WebP de cada tarjeta: movil, movil de pantalla muy densa y escritorio
# lo que ocupa una tarjeta en pantalla: dos columnas en el movil, tres en tablet, dos y tres en escritorio
CARD_SIZES = "(max-width:599px) calc(45vw - 10px), (max-width:820px) calc(30vw - 13px), (max-width:1100px) calc(42vw - 16px), 352px"


def card_webp(image_path):
    """srcset con las versiones WebP de la foto de la tarjeta, para <picture>. En un movil
    pesan menos de la mitad que el JPEG; los navegadores sin WebP siguen con el <img>.
    Cadena vacia si no se pudieron generar."""
    src = ROOT / image_path
    parts, seen = [], set()
    try:
        from PIL import Image
        for width in WEBP_WIDTHS:
            dest = MINI_DIR / f"{Path(image_path).stem}-{width}.webp"
            if not dest.is_file() or dest.stat().st_mtime < src.stat().st_mtime:
                with Image.open(src) as im:
                    im = im.convert("RGB")
                    im.thumbnail((width, width * 4), Image.LANCZOS)
                    MINI_DIR.mkdir(parents=True, exist_ok=True)
                    im.save(dest, "WEBP", quality=76 if width > 500 else 74, method=6)
            with Image.open(dest) as made:
                real = made.width
            if real not in seen:   # si la original era mas estrecha, las dos versiones miden lo mismo
                seen.add(real)
                parts.append(f"{dest.relative_to(ROOT).as_posix()} {real}w")
    except Exception as exc:
        log(f"  aviso: sin WebP para {image_path} ({exc})")
        return ""
    return ", ".join(parts)


# Tipo de pieza, para las fichas «Bolsos / Accesorios / Otros» del movil. Sale de la primera palabra del nombre;
# si algun dia la hoja trae una columna de categoria (rec["category"]), manda ella. Lo que no encaje va a «otros».
CATEGORIES = (
    ("bolsos", ("bolso", "bolsos", "bolsa", "bolsas", "bolsito", "bolsitos", "bandolera", "bandoleras", "mochila", "mochilas", "tote")),
    ("accesorios", ("neceser", "neceseres", "funda", "fundas", "organizador", "organizadores", "cesta", "cestas", "monedero",
                    "monederos", "estuche", "estuches", "cartera", "carteras", "llavero", "llaveros")),
)
HEART = ('<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true">'
         '<path d="M12 20.3s-7.4-4.5-7.4-10A4.2 4.2 0 0 1 12 7.7a4.2 4.2 0 0 1 7.4 2.6c0 5.5-7.4 10-7.4 10z"/></svg>')
BAG = ('<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true">'
       '<path class="i-bag" d="M5.6 8.6h12.8l-.9 11.2H6.5zM9 8.6V7.2a3 3 0 0 1 6 0v1.4"/><path class="i-ok" d="M6.5 12.6l3.8 3.8 7.2-7.8"/></svg>')


def category(rec):
    explicit = (rec.get("category") or "").strip().lower()
    if explicit in ("bolsos", "accesorios", "otros"):
        return explicit
    first = re.split(r'[\s\u00ab"]', rec["name"].strip().lower(), maxsplit=1)[0]
    for slug, words in CATEGORIES:
        if first in words:
            return slug
    return "otros"


def render_card(rec):
    """Tarjeta del catalogo. La ventana de detalle lee sus datos de la propia
    tarjeta (descripcion oculta y data-post), asi que listado y detalle salen
    siempre del mismo registro. El corazon (favoritas) y la cesta (anadir al pedido)
    los maneja js/clop.js y solo se ven en el movil; el estado va dos veces, como
    etiqueta sobre la foto (movil) y junto al precio (resto): el CSS ensena una."""
    _, chip_key = STATUS_MAP.get(rec["status"].lower(), ("chip-ok", "chip-uni"))
    en_name = f' data-en="{esc_attr(rec["name_en"])}"' if rec.get("name_en") else ""
    en_desc = f' data-en="{esc_attr(rec["description_en"])}"' if rec.get("description_en") else ""
    post = f' data-post="{esc_attr(rec["instagram"])}"' if rec.get("instagram") else ""
    focus = f' style="object-position:{esc_attr(rec["focus"])}"' if rec.get("focus") else ""
    if rec.get("price"):
        price = f'<span class="price">{esc(rec["price"])}</span>'
    elif chip_key == "chip-sold":
        price = ""
    else:
        # sin precio en la hoja = «a consultar»: se dice en la tarjeta para que nadie tenga que adivinarlo
        price = '<span class="price price-ask" data-i18n="ask-price">Precio a consultar</span>'
    mini = card_image(rec["image"])
    full = f' data-full="{esc_attr(rec["image"])}"' if mini != rec["image"] else ""
    img = (f'<img src="{esc_attr(mini)}"{full} alt="{esc_attr(rec["alt"])}"'
           f' loading="lazy" decoding="async" width="640" height="640"{focus}>')
    webp = card_webp(rec["image"])
    if webp:
        img = f'<picture><source type="image/webp" srcset="{esc_attr(webp)}" sizes="{CARD_SIZES}">{img}</picture>'
    return (
        f'        <article class="product reveal" data-status="{STATUS_SLUG[chip_key]}" data-cat="{category(rec)}"'
        f' data-slug="{esc_attr(rec["slug"])}"{post}>\n'
        '          <button class="product-photo" type="button" tabindex="-1" aria-haspopup="dialog">\n'
        f'            {img}\n'
        f'            <span class="status-pill"><b class="dot dot-{STATUS_SLUG[chip_key]}"></b>'
        f'<span data-i18n="{chip_key}">{esc(rec["status"])}</span></span>\n'
        '            <span class="photo-action" data-i18n="see-piece">Ver pieza</span>\n'
        '          </button>\n'
        f'          <button class="fav" type="button" aria-pressed="false">{HEART}</button>\n'
        '          <div class="product-title">\n'
        f'            <h3{en_name}>{esc(rec["name"])}</h3>\n'
        '            <button class="text-link" type="button" aria-haspopup="dialog">'
        '<span data-i18n="see-piece">Ver pieza</span> <span aria-hidden="true">↗</span></button>\n'
        '          </div>\n'
        f'          <p class="status"><span data-i18n="{chip_key}">{esc(rec["status"])}</span>{price}</p>\n'
        f'          <button class="bag" type="button" aria-pressed="false">{BAG}</button>\n'
        f'          <p class="product-desc" hidden{en_desc}>{esc(rec["description"])}</p>\n'
        '        </article>'
    )


def render_cards(records):
    return "\n\n".join(render_card(r) for r in records)


def render_jsonld(records):
    items = []
    for pos, rec in enumerate(records, start=1):
        product = {
            "@type": "Product",
            "position": pos,
            "name": f"{rec['name']} · patchwork hecho a mano",
            "description": rec["description"],
            "image": SITE_URL + rec["image"],
            "url": rec["instagram"] or (SITE_URL + "#coleccion"),
            "brand": {"@type": "Brand", "name": "CLOP Patchwork"},
        }
        if rec["price"]:
            product["offers"] = {
                "@type": "Offer",
                "price": rec["price"].replace(",", ".").replace(" €", ""),
                "priceCurrency": "EUR",
                "availability": "https://schema.org/InStock"
                if rec["status"].lower() not in ("vendido", "vendidos")
                else "https://schema.org/SoldOut",
                "url": SITE_URL + "#coleccion",
            }
        items.append(product)
    data = {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": "Colección de piezas de patchwork",
        "itemListElement": items,
    }
    body = json.dumps(data, ensure_ascii=False, indent=1)
    return f'<script type="application/ld+json">\n{body}\n</script>'


def inject(text, start, end, content):
    i = text.index(start) + len(start)
    j = text.index(end)
    return text[:i] + "\n" + content + "\n" + text[j:]


def write_if_changed(path, content):
    if path.is_file() and path.read_text(encoding="utf-8") == content:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(content)
    return True


# ---------------------------------------------------------------- main

def render_only():
    """--from-json: regenera index.html desde _data/piezas.json sin leer la hoja.
    Sirve mientras la hoja no este conectada (SHEET_CSV_URL vacio)."""
    records = limpiar(json.loads(JSON_PATH.read_text(encoding="utf-8")))
    index_text = INDEX_PATH.read_text(encoding="utf-8")
    index_text = inject(index_text, CARDS_START, CARDS_END, render_cards(records))
    index_text = inject(index_text, LD_START, LD_END, render_jsonld(records))
    changed = write_if_changed(INDEX_PATH, index_text)
    log(f"Piezas: {len(records)}; index.html {'actualizado' if changed else 'sin cambios'}")


def main():
    if "--from-json" in sys.argv:
        return render_only()
    url = os.environ.get("SHEET_CSV_URL", "").strip()
    if not url:
        die("Falta la variable SHEET_CSV_URL")

    text = fetch_csv(url)
    reader = csv.DictReader(io.StringIO(text))
    if not reader.fieldnames:
        die("El CSV no tiene encabezados")
    cols = resolve_columns(reader.fieldnames)
    rows = list(reader)

    # guardia: un CSV vacio jamas debe borrar una coleccion existente
    if not rows:
        existing = []
        if JSON_PATH.is_file():
            existing = json.loads(JSON_PATH.read_text(encoding="utf-8"))
        if existing:
            die("El CSV llego vacio pero la coleccion actual tiene piezas; se aborta")

    records, downloaded = build_records(rows, cols)
    records = limpiar(records)      # sin rayas largas tambien cuando el texto llega de la hoja
    if not records and JSON_PATH.is_file() and json.loads(JSON_PATH.read_text(encoding="utf-8")):
        die("Ninguna fila valida pero la coleccion actual tiene piezas; se aborta")

    json_text = json.dumps(records, ensure_ascii=False, indent=2) + "\n"
    json_changed = write_if_changed(JSON_PATH, json_text)

    index_text = INDEX_PATH.read_text(encoding="utf-8")
    for marker in (CARDS_START, CARDS_END, LD_START, LD_END):
        if marker not in index_text:
            die(f"Marcador {marker} no encontrado en index.html")
    index_text = inject(index_text, CARDS_START, CARDS_END, render_cards(records))
    index_text = inject(index_text, LD_START, LD_END, render_jsonld(records))
    index_changed = write_if_changed(INDEX_PATH, index_text)

    log(f"Piezas publicadas: {len(records)}")
    log(f"Imagenes nuevas o cambiadas: {downloaded}")
    log(f"piezas.json {'actualizado' if json_changed else 'sin cambios'}; "
        f"index.html {'actualizado' if index_changed else 'sin cambios'}")


if __name__ == "__main__":
    main()
