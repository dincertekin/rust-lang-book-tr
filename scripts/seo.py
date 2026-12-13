#!/usr/bin/env python3
"""`mdbook build` çıktısına SEO etiketleri ekler ve sitemap.xml üretir.

- Çevrilmiş sayfalara (translated.txt) canonical, sayfaya özel description,
  Open Graph/Twitter etiketleri ve İngilizce orijinale hreflang eklenir;
  bu sayfalar sitemap.xml'e girer.
- Henüz çevrilmemiş (İngilizce) sayfalar `noindex, follow` alır: bunlar
  doc.rust-lang.org'daki orijinalin kopyasıdır ve indekslenmemeleri gerekir.
- 404 ve yönlendirme sayfaları indekslenmez.

Kullanım:  mdbook build && python3 scripts/seo.py
"""

import html
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
OUT = REPO / "dist" / "rust-lang-book"
SITE = "https://dincertekin.com/rust-lang-book/"
UPSTREAM = "https://doc.rust-lang.org/stable/book/"
SITE_NAME = "Rust Programlama Dili"
HOME_TITLE = "Rust Programlama Dili: Türkçe Rust Kitabı"
SKIP = {"print.html", "toc.html"}


def read_list(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    return {l.strip() for l in lines if l.strip() and not l.startswith("#")}


def book_description():
    m = re.search(r'^description\s*=\s*"(.*)"', (REPO / "book.toml").read_text(
        encoding="utf-8"), re.M)
    return m.group(1) if m else ""


def first_chapter():
    m = re.search(r"\]\(([^)]+\.md)\)", (REPO / "src" / "SUMMARY.md").read_text(
        encoding="utf-8"))
    return m.group(1)


class FirstParagraph(HTMLParser):
    """<main> içindeki ilk anlamlı paragrafın düz metni."""

    def __init__(self):
        super().__init__()
        self.depth_main = 0
        self.in_p = False
        self.parts = []
        self.done = False

    def handle_starttag(self, tag, attrs):
        if tag == "main":
            self.depth_main += 1
        elif tag == "p" and self.depth_main and not self.done:
            self.in_p, self.parts = True, []

    def handle_endtag(self, tag):
        if tag == "main":
            self.depth_main -= 1
        elif tag == "p" and self.in_p:
            self.in_p = False
            if len(" ".join(self.parts).split()) >= 8:
                self.done = True

    def handle_data(self, data):
        if self.in_p and not self.done:
            self.parts.append(data)

    def text(self):
        return re.sub(r"\s+", " ", "".join(self.parts)).strip() if self.done else ""


def shorten(text, limit=155):
    if len(text) <= limit:
        return text
    cut = text[:limit].rsplit(" ", 1)[0].rstrip(",.;:")
    return cut + "…"


def tag(_tag, **attrs):
    a = " ".join(f'{k.replace("_", ":")}="{html.escape(v, quote=True)}"'
                 for k, v in attrs.items())
    return f"<{_tag} {a}>"


def page_url(name, home):
    if name in ("index.html", home):
        return SITE
    return SITE + name.removesuffix(".html")


def main():
    if not OUT.is_dir():
        sys.exit(f"{OUT} yok; önce `mdbook build` çalıştırın.")

    translated = {p.removesuffix(".md") + ".html"
                  for p in read_list(REPO / "translated.txt")}
    home = first_chapter().removesuffix(".md") + ".html"
    translated.add("index.html")  # ilk bölümün kopyası
    default_desc = book_description()

    sitemap = []
    for f in sorted(OUT.glob("*.html")):
        name = f.name
        if name in SKIP:
            continue
        doc = f.read_text(encoding="utf-8")
        if "<title>Redirecting...</title>" in doc:
            continue  # book.toml [output.html.redirect] sayfaları

        head = []
        if name == "404.html":
            doc = doc.replace("<title>Page not found - ",
                              "<title>Sayfa bulunamadı - ", 1)
        if name == "404.html" or name not in translated:
            head.append(tag("meta", name="robots", content="noindex, follow"))
        else:
            url = page_url(name, home)
            is_home = url == SITE
            if is_home:
                doc = re.sub(r"<title>.*?</title>",
                             f"<title>{html.escape(HOME_TITLE)}</title>", doc,
                             count=1, flags=re.S)
            title = html.unescape(re.search(r"<title>(.*?)</title>", doc,
                                            re.S).group(1)).strip()
            p = FirstParagraph()
            p.feed(doc)
            desc = default_desc if is_home else (shorten(p.text()) or default_desc)

            doc = re.sub(r'<meta name="description" content="[^"]*">',
                         tag("meta", name="description", content=desc), doc,
                         count=1)
            head += [
                tag("link", rel="canonical", href=url),
                tag("meta", property="og:type", content="book" if is_home else "article"),
                tag("meta", property="og:site_name", content=SITE_NAME),
                tag("meta", property="og:locale", content="tr_TR"),
                tag("meta", property="og:title", content=title),
                tag("meta", property="og:description", content=desc),
                tag("meta", property="og:url", content=url),
                tag("meta", name="twitter:card", content="summary"),
            ]
            # Upstream'de karşılığı olan sayfalar için dil alternatifleri.
            if not is_home and name != "404.html" and \
                    (REPO / "src" / name.replace(".html", ".md")).exists():
                head += [
                    tag("link", rel="alternate", hreflang="tr", href=url),
                    tag("link", rel="alternate", hreflang="en", href=UPSTREAM + name),
                ]
            if is_home:
                data = {
                    "@context": "https://schema.org",
                    "@type": "Book",
                    "name": SITE_NAME,
                    "alternateName": "The Rust Programming Language (Türkçe çeviri)",
                    "inLanguage": "tr",
                    "url": SITE,
                    "description": desc,
                    "author": [{"@type": "Person", "name": n} for n in
                               ("Steve Klabnik", "Carol Nichols", "Chris Krycho")],
                    "translator": {"@type": "Person", "name": "Dinçer Tekin",
                                   "url": "https://dincertekin.com/"},
                    "translationOfWork": {"@type": "Book",
                                          "name": "The Rust Programming Language",
                                          "inLanguage": "en", "url": UPSTREAM},
                    "license": "https://opensource.org/licenses/MIT",
                }
                head.append('<script type="application/ld+json">'
                            + json.dumps(data, ensure_ascii=False) + "</script>")
            if url not in sitemap:
                sitemap.append(url)

        doc = doc.replace("</head>", "\n".join(head) + "\n</head>", 1)
        f.write_text(doc, encoding="utf-8")

    xml = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    xml += [f"  <url><loc>{html.escape(u)}</loc></url>" for u in sitemap]
    xml.append("</urlset>")
    (OUT / "sitemap.xml").write_text("\n".join(xml) + "\n", encoding="utf-8")
    print(f"{len(sitemap)} sayfa sitemap.xml'e eklendi; "
          f"diğer sayfalar noindex.")


if __name__ == "__main__":
    main()
