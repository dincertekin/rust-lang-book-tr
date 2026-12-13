#!/usr/bin/env python3
"""`mdbook build` çıktısını yayına hazırlar.

1. Henüz çevrilmemiş (SUMMARY.md'de olmadığı için derlenmeyen) bir sayfaya
   giden linkleri doc.rust-lang.org'daki İngilizce orijinale yönlendirir.
2. Sayfalara canonical, sayfaya özel description, Open Graph/Twitter ve
   İngilizce orijinale hreflang etiketleri ekler; ana sayfaya JSON-LD ekler.
3. sitemap.xml üretir. 404 sayfası indekslenmez.
4. mdbook arayüzündeki İngilizce metinleri (klavye kısayolları, arama,
   temalar, gezinme ve kod düğmeleri) Türkçeye çevirir (UI_TR).
5. Kenar çubuğunda aktif sayfanın işaretlenmesini düzeltir: Cloudflare
   `x.html` adresini `x`'e yönlendirdiği için mdbook'un birebir URL
   karşılaştırması hiç eşleşmiyordu.

Kullanım:  mdbook build && python3 scripts/postprocess.py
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
MARKER = "<!-- scripts/postprocess.py -->"
SKIP = {"print.html", "toc.html"}


LOCAL_HTML = re.compile(r'href="([A-Za-z0-9_.-]+\.html)(#[^"]*)?"')


# mdbook 0.5.1 arayüz metinleri: (dosya kalıbı, İngilizce, Türkçe).
# Her satır en az bir dosyada bulunmalı; bulunmazsa (ör. mdbook güncellendi)
# script hata verir.
UI_TR = [
    # Klavye kısayolları penceresi
    ("*.html", '<h2 class="mdbook-help-title">Keyboard shortcuts</h2>',
     '<h2 class="mdbook-help-title">Klavye kısayolları</h2>'),
    ("*.html", "<p>Press <kbd>←</kbd> or <kbd>→</kbd> to navigate between chapters</p>",
     "<p>Bölümler arasında gezinmek için <kbd>←</kbd> veya <kbd>→</kbd> tuşuna basın</p>"),
    ("*.html", "<p>Press <kbd>S</kbd> or <kbd>/</kbd> to search in the book</p>",
     "<p>Kitapta arama yapmak için <kbd>S</kbd> veya <kbd>/</kbd> tuşuna basın</p>"),
    ("*.html", "<p>Press <kbd>?</kbd> to show this help</p>",
     "<p>Bu yardımı göstermek için <kbd>?</kbd> tuşuna basın</p>"),
    ("*.html", "<p>Press <kbd>Esc</kbd> to hide this help</p>",
     "<p>Bu yardımı gizlemek için <kbd>Esc</kbd> tuşuna basın</p>"),
    # Üst çubuk ve kenar çubuğu
    ("*.html", 'aria-label="Table of contents"', 'aria-label="İçindekiler"'),
    ("*.html", 'title="Toggle Table of Contents" aria-label="Toggle Table of Contents"',
     'title="İçindekileri aç/kapat" aria-label="İçindekileri aç/kapat"'),
    ("*.html", 'title="Change theme" aria-label="Change theme"',
     'title="Temayı değiştir" aria-label="Temayı değiştir"'),
    ("*.html", 'aria-label="Themes"', 'aria-label="Temalar"'),
    ("*.html", 'id="mdbook-theme-default_theme">Auto<', 'id="mdbook-theme-default_theme">Otomatik<'),
    ("*.html", 'id="mdbook-theme-light">Light<', 'id="mdbook-theme-light">Açık<'),
    ("*.html", 'id="mdbook-theme-coal">Coal<', 'id="mdbook-theme-coal">Kömür<'),
    ("*.html", 'id="mdbook-theme-navy">Navy<', 'id="mdbook-theme-navy">Lacivert<'),
    ("*.html", 'title="Search (`/`)" aria-label="Toggle Searchbar"',
     'title="Ara (`/`)" aria-label="Arama çubuğunu aç/kapat"'),
    ("*.html", 'title="Print this book" aria-label="Print this book"',
     'title="Kitabı yazdır" aria-label="Kitabı yazdır"'),
    ("*.html", 'title="Git repository" aria-label="Git repository"',
     'title="Git deposu" aria-label="Git deposu"'),
    ("*.html", 'placeholder="Search this book ..."', 'placeholder="Kitapta ara..."'),
    # Önceki / sonraki bölüm
    ("*.html", 'aria-label="Page navigation"', 'aria-label="Sayfa gezintisi"'),
    ("*.html", 'title="Previous chapter" aria-label="Previous chapter"',
     'title="Önceki bölüm" aria-label="Önceki bölüm"'),
    ("*.html", 'title="Next chapter" aria-label="Next chapter"',
     'title="Sonraki bölüm" aria-label="Sonraki bölüm"'),
    # Arama sonuçları
    ("searcher-*.js", r"return count + ' search result for \'' + searchterm + '\':';",
     r"return '\'' + searchterm + '\' için ' + count + ' sonuç bulundu:';"),
    ("searcher-*.js", r"return count + ' search results for \'' + searchterm + '\':';",
     r"return '\'' + searchterm + '\' için ' + count + ' sonuç bulundu:';"),
    ("searcher-*.js", r"return 'No search results for \'' + searchterm + '\'.';",
     r"return '\'' + searchterm + '\' için sonuç bulunamadı.';"),
    ("searcher-*.js", 'aria-label="Search Result Teaser"', 'aria-label="Arama sonucu özeti"'),
    # Kod bloğu düğmeleri
    ("book-*.js", "Show hidden lines", "Gizli satırları göster"),
    ("book-*.js", "'Hide lines'", "'Satırları gizle'"),
    ("book-*.js", "'Copy to clipboard'", "'Panoya kopyala'"),
    ("book-*.js", "'Run this code'", "'Bu kodu çalıştır'"),
    ("book-*.js", "'Undo changes'", "'Değişiklikleri geri al'"),
    ("book-*.js", "'No output'", "'Çıktı yok'"),
    ("book-*.js", "'Running...'", "'Çalışıyor...'"),
    ("book-*.js", "'Playground Communication: '", "'Playground ile iletişim hatası: '"),
    ("book-*.js", "'Copied!'", "'Kopyalandı!'"),
    ("book-*.js", "'Clipboard error!'", "'Kopyalanamadı!'"),
]


def translate_ui():
    """mdbook'un İngilizce arayüz metinlerini Türkçeye çevirir."""
    missing = []
    for pattern, en, tr in UI_TR:
        found = False
        for f in OUT.glob(pattern):
            text = f.read_text(encoding="utf-8")
            if en in text:
                f.write_text(text.replace(en, tr), encoding="utf-8")
                found = True
            elif tr in text:
                found = True  # daha önce çevrilmiş
        if not found:
            missing.append(f"{pattern}: {en}")
    if missing:
        sys.exit("Arayüz metni bulunamadı (mdbook sürümü değişmiş olabilir; "
                 "UI_TR'yi güncelleyin):\n  " + "\n  ".join(missing))


TOC_OLD = "if (link.href === current_page"
TOC_NEW = ("if (link.href.replace(/\\.html$/, '') === "
           "current_page.replace(/\\.html$/, '')")


def patch_toc_js():
    """Kenar çubuğu aktif sayfa karşılaştırmasında `.html`'i yok say."""
    files = list(OUT.glob("toc-*.js"))
    if len(files) != 1:
        sys.exit(f"toc-*.js bulunamadı ya da birden fazla: {files}")
    js = files[0].read_text(encoding="utf-8")
    if TOC_NEW in js:
        return
    if js.count(TOC_OLD) != 1:
        sys.exit(f"{files[0].name}: beklenen kod yok; mdbook sürümü değişmiş "
                 "olabilir, patch_toc_js()'i güncelleyin.")
    files[0].write_text(js.replace(TOC_OLD, TOC_NEW), encoding="utf-8")


def link_untranslated(doc, built):
    """Derlenmemiş sayfalara giden linkleri İngilizce orijinale çevirir."""
    def repl(m):
        page, frag = m.group(1), m.group(2) or ""
        if page in built or not (REPO / "src" / page.replace(".html", ".md")).exists():
            return m.group(0)
        return (f'href="{UPSTREAM}{page}{frag}" '
                'title="Bu bölüm henüz çevrilmedi; İngilizce orijinali açılır"')
    return LOCAL_HTML.sub(repl, doc)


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

    patch_toc_js()
    translate_ui()
    built = {f.name for f in OUT.glob("*.html")}
    home = first_chapter().removesuffix(".md") + ".html"
    default_desc = book_description()

    sitemap = []
    for f in sorted(OUT.glob("*.html")):
        name = f.name
        doc = link_untranslated(f.read_text(encoding="utf-8"), built)
        if name in SKIP:
            f.write_text(doc, encoding="utf-8")
            continue

        head = []
        if name == "404.html":
            doc = doc.replace("<title>Page not found - ",
                              "<title>Sayfa bulunamadı - ", 1)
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

        if MARKER not in doc:  # ikinci çalıştırmada etiketleri tekrar ekleme
            doc = doc.replace("</head>", "\n".join([MARKER] + head) + "\n</head>", 1)
        f.write_text(doc, encoding="utf-8")

    xml = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    xml += [f"  <url><loc>{html.escape(u)}</loc></url>" for u in sitemap]
    xml.append("</urlset>")
    (OUT / "sitemap.xml").write_text("\n".join(xml) + "\n", encoding="utf-8")
    print(f"{len(sitemap)} sayfa sitemap.xml'e eklendi.")


if __name__ == "__main__":
    main()
