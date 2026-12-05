#!/usr/bin/env python3
"""Pinta la franja «Lo último en Instagram» con los 6 posts mas recientes.

Lee scripts/clop_posts.json (refrescalo antes con ig_fetch.py), guarda cada
miniatura en img/ig/<shortcode>.jpg (las URLs de Instagram caducan, asi que la
web nunca las enlaza directamente) y reescribe el bloque entre
CLOP:IG-START y CLOP:IG-END de index.html.

Run:  python scripts/ig_fetch.py && python scripts/ig_feed.py
"""
import html
import json
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
POSTS = ROOT / "scripts" / "clop_posts.json"
INDEX = ROOT / "index.html"
IMG = ROOT / "img" / "ig"
START, END = "<!-- CLOP:IG-START -->", "<!-- CLOP:IG-END -->"
COUNT = 6


def first_line(caption):
    text = (caption or "").split("\n")[0]
    text = re.sub(r"#\S+", "", text)
    text = re.sub(r"[^\w\s¡!¿?.,;:«»()'\"áéíóúüñÁÉÍÓÚÜÑ-]", "", text).strip()
    return text[:110] or "Publicación de CLOP en Instagram"


def fetch(url, dest):
    req = urllib.request.Request(url, headers={"user-agent": "Mozilla/5.0"})
    data = urllib.request.urlopen(req, timeout=30).read()
    if data[:3] != b"\xff\xd8\xff":
        raise ValueError("not a JPEG")
    dest.write_bytes(data)


def main():
    posts = json.loads(POSTS.read_text(encoding="utf-8"))[:COUNT]
    IMG.mkdir(parents=True, exist_ok=True)
    tiles = []
    for p in posts:
        dest = IMG / f"{p['shortcode']}.jpg"
        if not dest.is_file():
            url = p.get("image") or p.get("thumbnail")
            try:
                fetch(url, dest)
                print("downloaded", dest.name)
            except Exception as exc:  # una miniatura que falla no rompe la franja
                print("skip", p["shortcode"], exc)
                continue
        label = html.escape(first_line(p.get("caption")), quote=True)
        tiles.append(
            f'        <a class="ig-tile" lang="es" href="{html.escape(p["url"], quote=True)}">'
            f'<img src="img/ig/{dest.name}" alt="{label}" loading="lazy" decoding="async" width="640" height="640">'
            f'<span class="ig-caption" aria-hidden="true">{label}</span></a>'
        )
    text = INDEX.read_text(encoding="utf-8")
    i, j = text.index(START) + len(START), text.index(END)
    text = text[:i] + "\n" + "\n".join(tiles) + "\n" + text[j:]
    INDEX.write_text(text, encoding="utf-8", newline="\n")
    print(f"{len(tiles)} posts in the Instagram strip")


if __name__ == "__main__":
    main()
