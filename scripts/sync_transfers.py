#!/usr/bin/env python3
"""Catalogo de transfers DTF: de la hoja de calculo a index.html.

  python scripts/sync_transfers.py                      regenera index.html desde _data/transfers.json
  python scripts/sync_transfers.py --import hoja.xlsx   vuelve a leer la hoja y despues regenera

La hoja (pestana unica) lleva una fila por plantilla con las columnas
SKU, Categoria, Nombre, Titulo corto, Precio, Unidad, Descripcion corta,
Descripcion completa, Tejidos, Archivo de imagen, Enlace WhatsApp y Estado.

Imagenes: se buscan en img/dtf/ por referencia (JN021.jpg / .png / .webp) o
con el nombre de archivo de la hoja. Si falta, esa plantilla no se publica
(sigue en el JSON) hasta que haya imagen, y el script lo avisa.

Los textos en ingles (name_en, desc_en, category_en) viven solo en el JSON;
al reimportar se conservan por referencia.
"""
import html
import json
import re
import sys
import zipfile
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
INDEX_PATH = ROOT / "index.html"
JSON_PATH = ROOT / "_data" / "transfers.json"
IMG_DIR = ROOT / "img" / "dtf"
SITE = "https://www.cloppatchwork.com/"
# Numero de pedidos por WhatsApp: el que la duena publica en Instagram (decision suya, 2026-12-03).
# Manda este valor y no el enlace de la hoja de calculo, que traia otro numero.
WHATSAPP = "34686422232"

CARDS_START = "<!-- CLOP:DTF-START -->"
CARDS_END = "<!-- CLOP:DTF-END -->"
LD_START = "<!-- CLOP:DTF-LD-START -->"
LD_END = "<!-- CLOP:DTF-LD-END -->"

COLUMNS = ["sku", "category", "full_name", "name", "price", "unit", "desc",
           "desc_full", "fabrics", "image_file", "whatsapp", "status"]
KEEP_EN = ("name_en", "desc_en", "category_en")


def log(msg):
    print(msg)


def esc(text):
    return html.escape(str(text), quote=False)


def esc_attr(text):
    return html.escape(str(text), quote=True)


# ---------------------------------------------------------------- hoja

def read_xlsx(path):
    """Lee la primera pestana de un .xlsx solo con la biblioteca estandar."""
    with zipfile.ZipFile(path) as z:
        shared = []
        if "xl/sharedStrings.xml" in z.namelist():
            xml = z.read("xl/sharedStrings.xml").decode("utf-8")
            for si in re.findall(r"<si>(.*?)</si>", xml, re.S):
                shared.append(html.unescape("".join(re.findall(r"<t[^>]*>(.*?)</t>", si, re.S))))
        sheet = z.read("xl/worksheets/sheet1.xml").decode("utf-8")
    rows = []
    for row in re.findall(r"<row[^>]*>(.*?)</row>", sheet, re.S):
        cells = {}
        for col, attrs, body in re.findall(r'<c r="([A-Z]+)\d+"([^>]*?)(?:/>|>(.*?)</c>)', row, re.S):
            value = re.search(r"<v>(.*?)</v>", body or "", re.S)
            if value:
                text = html.unescape(value.group(1))
                if 't="s"' in attrs:
                    text = shared[int(text)]
            else:
                text = html.unescape("".join(re.findall(r"<t[^>]*>(.*?)</t>", body or "", re.S)))
            cells[col] = text.strip()
        rows.append(cells)
    return rows


def import_sheet(path):
    rows = read_xlsx(path)[1:]  # sin la cabecera
    old = {}
    if JSON_PATH.is_file():
        old = {r["sku"]: r for r in json.loads(JSON_PATH.read_text(encoding="utf-8"))}
    records = []
    for cells in rows:
        rec = {key: cells.get(chr(ord("A") + i), "") for i, key in enumerate(COLUMNS)}
        if not rec["sku"]:
            continue
        rec["price"] = float(rec["price"].replace(",", ".") or 0)
        for key in KEEP_EN:
            if old.get(rec["sku"], {}).get(key):
                rec[key] = old[rec["sku"]][key]
        records.append(rec)
    JSON_PATH.write_text(json.dumps(records, ensure_ascii=False, indent=2) + "\n",
                         encoding="utf-8", newline="\n")
    log(f"Hoja leida: {len(records)} plantillas -> {JSON_PATH.relative_to(ROOT)}")
    return records


# ---------------------------------------------------------------- tarjetas

def find_image(rec):
    stems = [rec["sku"], Path(rec.get("image_file") or "x").stem]
    for stem in stems:
        for ext in (".webp", ".jpg", ".jpeg", ".png"):
            path = IMG_DIR / (stem + ext)
            if path.is_file():
                return "img/dtf/" + path.name
    return None


WEBP_WIDTHS = (480, 600)   # las genera scripts/build_dtf.py en img/dtf/mini/
# lo que ocupa una tarjeta en pantalla: dos columnas en el movil, tres en tablet, tres y cuatro en escritorio
CARD_SIZES = "(max-width:599px) calc(45vw - 10px), (max-width:820px) calc(30vw - 13px), (max-width:1100px) calc(28vw - 19px), 256px"


def webp_srcset(image):
    """srcset con las versiones WebP ligeras de la tarjeta, si build_dtf.py las ha generado."""
    stem = Path(image).stem
    return ", ".join(f"img/dtf/mini/{stem}-{w}.webp {w}w" for w in WEBP_WIDTHS
                     if (IMG_DIR / "mini" / f"{stem}-{w}.webp").is_file())


def price_text(price, lang="es"):
    if lang == "en":
        return f"€{price:.2f}"
    return f"{price:.2f}".replace(".", ",") + " €"


def order_link(rec):
    """El mensaje de WhatsApp se compone con la referencia de la columna SKU,
    para que lo que ve la clienta y lo que llega al taller coincidan."""
    text = (f"¡Hola! Quiero pedir la plantilla Transfer DTF Ref. {rec['sku']} "
            f"({rec['name']}) - {price_text(rec['price'])}")
    return f"https://wa.me/{WHATSAPP}?text={quote(text, safe='')}"


def en(rec, key):
    value = rec.get(key + "_en")
    return f' data-en="{esc_attr(value)}"' if value else ""


def render_card(rec):
    image = find_image(rec)
    available = rec["status"].strip().lower() == "disponible"
    if image:
        big = image[:-4] + "-grande.jpg"
        full = f' data-full="{esc_attr(big)}"' if (ROOT / big).is_file() else ""
        img = (f'<img src="{esc_attr(image)}"{full} alt="Plantilla transfer DTF {esc_attr(rec["name"])}: {esc_attr(rec["desc"])}"'
               ' loading="lazy" decoding="async" width="600" height="849">')
        webp = webp_srcset(image)
        if webp:   # el movil descarga la version WebP; los navegadores sin WebP siguen con el <img>
            img = f'<picture><source type="image/webp" srcset="{esc_attr(webp)}" sizes="{CARD_SIZES}">{img}</picture>'
        art = ('<button class="transfer-art" type="button" aria-haspopup="dialog">'
               f'{img}'
               '<span class="photo-action" data-i18n="dtf-zoom">Ampliar</span></button>')
    else:
        art = ('<div class="transfer-art"><span class="transfer-pending" aria-hidden="true"'
               f'{en(rec, "name")}>{esc(rec["name"])}</span></div>')
    price = (f'<strong><span data-en="{esc_attr(price_text(rec["price"], "en"))}">{esc(price_text(rec["price"]))}</span>'
             f' <small data-i18n="dtf-unit">por plantilla</small></strong>')
    if available:
        action = (f'<a class="pill pill-sm pill-line" href="{esc_attr(order_link(rec))}">'
                  '<span data-i18n="dtf-order">Pedir</span> <span class="pay-mark wa-mark">WhatsApp</span>'
                  f'<span class="sr-only"{en(rec, "name")}>{esc(rec["name"])}</span></a>')
    else:
        action = f'<span class="transfer-out">{esc(rec["status"])}</span>'
    return (
        # data-*: los lee clop.js para el pedido de varias plantillas en un solo mensaje
        f'        <article class="transfer reveal" data-sku="{esc_attr(rec["sku"])}" data-name="{esc_attr(rec["name"])}"'
        f' data-price="{rec["price"]:.2f}"{" data-available" if available else ""}>\n'
        f'          {art}\n'
        f'          <p class="status">Ref. {esc(rec["sku"])}</p>\n'
        f'          <h4{en(rec, "name")}>{esc(rec["name"])}</h4>\n'
        f'          <p class="transfer-desc"{en(rec, "desc")}>{esc(rec["desc"])}</p>\n'
        f'          <div class="pattern-price">{price}{action}</div>\n'
        '        </article>'
    )


def published(records):
    """Solo se publican las plantillas con imagen: una tarjeta sin foto no se puede elegir."""
    return [rec for rec in records if find_image(rec)]


def render_cards(records):
    groups = []
    for rec in published(records):
        if not groups or groups[-1][0]["category"] != rec["category"]:
            groups.append([])
        groups[-1].append(rec)
    out = []
    for group in groups:
        first = group[0]
        count_es = f"{len(group)} plantillas"
        count_en = f"{len(group)} sheets"
        out.append(
            '      <div class="transfer-group">\n'
            '        <div class="transfer-group-head reveal">\n'
            f'          <h3{en(first, "category")}>{esc(first["category"])}</h3>\n'
            f'          <span class="count" data-en="{count_en}">{count_es}</span>\n'
            '        </div>\n'
            '        <div class="transfer-grid">\n'
            + "\n".join(render_card(rec) for rec in group) + "\n"
            '        </div>\n'
            '      </div>'
        )
    return "\n".join(out)


def render_jsonld(records):
    items = []
    for i, rec in enumerate(published(records), 1):
        image = find_image(rec)
        product = {
            "@type": "Product",
            "position": i,
            "name": f"Transfer DTF {rec['name']}",
            "sku": rec["sku"],
            "category": rec["category"],
            "description": rec["desc_full"] or rec["desc"],
            "brand": {"@type": "Brand", "name": "CLOP Patchwork"},
            "offers": {
                "@type": "Offer",
                "price": f"{rec['price']:.2f}",
                "priceCurrency": "EUR",
                "availability": "https://schema.org/" + (
                    "InStock" if rec["status"].strip().lower() == "disponible" else "OutOfStock"),
                "url": SITE + "#transfers",
            },
        }
        if image:
            product["image"] = SITE + image
        items.append(product)
    data = {"@context": "https://schema.org", "@type": "ItemList",
            "name": "Plantillas transfer DTF textil", "itemListElement": items}
    return ('<script type="application/ld+json">\n'
            + json.dumps(data, ensure_ascii=False, indent=1) + "\n</script>")


# ---------------------------------------------------------------- main

def inject(text, start, end, content):
    i = text.index(start) + len(start)
    j = text.index(end)
    return text[:i] + "\n" + content + "\n" + text[j:]


def main():
    if "--import" in sys.argv:
        records = import_sheet(sys.argv[sys.argv.index("--import") + 1])
    else:
        records = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    text = INDEX_PATH.read_text(encoding="utf-8")
    new = inject(text, CARDS_START, CARDS_END, render_cards(records))
    new = inject(new, LD_START, LD_END, render_jsonld(records))
    if new != text:
        with open(INDEX_PATH, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(new)
    missing = [r["sku"] for r in records if not find_image(r)]
    log(f"Transfers: {len(records) - len(missing)} publicadas de {len(records)}; index.html {'actualizado' if new != text else 'sin cambios'}")
    if missing:
        log(f"Sin imagen en img/dtf/, no se publican ({len(missing)}): {', '.join(missing)}")


if __name__ == "__main__":
    main()
