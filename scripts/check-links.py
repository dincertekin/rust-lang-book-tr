#!/usr/bin/env python3
"""Derlenmiş kitapta kırık iç linkleri ve #anchor'ları bulur.

mdbook, var olmayan bir başlığa (#anchor) giden linkler için uyarı vermez.
Başlıklar çevrildiğinde id'ler değiştiği için bu kontrol gerekli.

Kullanım:  mdbook build && python3 scripts/check-links.py
Hata varsa 1 ile çıkar.
"""

import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent / "dist" / "rust-lang-book"
SKIP = {"print.html", "toc.html", "404.html"}


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []
        self.in_main = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.add(a["id"])
        if tag == "a" and a.get("name"):
            self.ids.add(a["name"])
        if tag == "main":
            self.in_main += 1
        if tag == "a" and self.in_main and a.get("href"):
            self.links.append((a["href"], self.getpos()[0]))

    def handle_endtag(self, tag):
        if tag == "main":
            self.in_main -= 1


def main():
    if not ROOT.is_dir():
        sys.exit(f"{ROOT} yok; önce `mdbook build` çalıştırın.")

    pages = {}
    for f in ROOT.rglob("*.html"):
        p = Page()
        p.feed(f.read_text(encoding="utf-8"))
        pages[f.relative_to(ROOT).as_posix()] = p

    errors = []
    for name, page in sorted(pages.items()):
        if name in SKIP:
            continue
        for href, line in page.links:
            u = urlsplit(href)
            if u.scheme or u.netloc or href.startswith(("mailto:", "/")):
                continue
            target = name if not u.path else (
                (Path(name).parent / unquote(u.path)).as_posix())
            target = str(Path(target)).replace("\\", "/")
            if target not in pages:
                if not (ROOT / target).exists():
                    errors.append(f"{name}:{line}: dosya yok: {href}")
                continue
            frag = unquote(u.fragment)
            if frag and frag not in pages[target].ids:
                errors.append(f"{name}:{line}: anchor yok: {href}")

    for e in errors:
        print(e)
    print(f"{len(pages)} sayfa tarandı, {len(errors)} kırık link.")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
