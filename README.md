# Rust Programlama Dili (Türkçe Çeviri)

Rust'ın resmî kitabı [_The Rust Programming Language_][upstream]'in Türkçe
topluluk çevirisi.

📖 **Çevrimiçi oku:** <https://dincertekin.com/rust-lang-book/>

Bu repo, [rust-lang/book][upstream] reposunun bir **fork**'udur. Çeviri
gönüllü olarak yapılıyor; Rust projesi veya kitabın yazarları tarafından
hazırlanmamış ya da onaylanmamıştır. Kitabın yazarları Steve Klabnik, Carol
Nichols ve Chris Krycho'dur. İngilizce orijinali her zaman
<https://doc.rust-lang.org/stable/book/> adresinde.

## YouTube'da Rust Dersleri

Bu kitap, [YouTube kanalımdaki][youtube] Türkçe Rust derslerinde kaynak olarak
kullanılıyor. Videoları izlerken ilgili bölümü buradan okuyabilir, örnekleri
kendiniz deneyebilirsiniz.

## Çevirinin Durumu

Çeviri bölüm bölüm ilerliyor; sitede yalnızca çevrilmiş bölümler yer alıyor.
Yeni bölümler, YouTube dersleriyle birlikte çevrilip ekleniyor. Metinde henüz
çevrilmemiş bir bölüme verilen linkler İngilizce orijinali açar.

Türkçeye daha önce çeviri yapan bir topluluk çalışması da var:
[RustDili/rust-book-tr][rustdili].

## Yerelde Derleme

Gerekenler:

- `rust-toolchain` dosyasındaki Rust sürümü (`rustup` bunu otomatik kurar)
- [mdBook] **0.5.1** (yayında da bu sürüm kullanılıyor):

  ```bash
  cargo install mdbook --locked --version 0.5.1
  ```

- Python 3 (derleme sonrası scriptler için)

Derleme:

```bash
mdbook build                     # çıktı: dist/rust-lang-book/
python3 scripts/postprocess.py   # çevrilmemiş sayfa linkleri, SEO etiketleri, sitemap
python3 scripts/check-links.py   # kırık iç link ve #anchor kontrolü
```

Kitaba özgü önişlemciler (`packages/mdbook-trpl`) ilk derlemede `cargo`
tarafından kendiliğinden derlenir.

Siteyi yayındaki gibi `/rust-lang-book/` alt yolunda önizlemek için:

```bash
npx wrangler@4 dev
# http://localhost:8787/rust-lang-book/
```

## Katkıda Bulunma

Hata bildirimleri, çeviri önerileri ve yeni bölüm çevirileri memnuniyetle
karşılanır. Başlamadan önce:

1. [`glossary.md`](glossary.md): terim karşılıkları. Bütün bölümlerde aynı
   terimleri kullanıyoruz.
2. [`CLAUDE.md`](CLAUDE.md): çeviri kuralları. Kod bloklarına,
   `{{#include}}` direktiflerine ve `<Listing>` etiketlerine dokunulmaz;
   başlıklar çevrilirken eski İngilizce anchor'lar korunur.
3. Aynı bölüm üzerinde iki kişinin çalışmaması için, çevirmeye başlamadan önce
   bir issue açın.

Bir bölümün çevirisi bitince:

- Türkçe başlıklarıyla `src/SUMMARY.md`'ye ekleyin (yalnızca orada listelenen
  sayfalar sitede yayınlanır),
- yukarıdaki derleme komutları hatasız çalışmalı ve kırık link olmamalı,
- pull request açın.

Kitabın İngilizce içeriğindeki hatalar için upstream'e, yani
[rust-lang/book][upstream] reposuna başvurun.

## Lisans

Orijinal kitap gibi bu çeviri de tercihinize göre [MIT](LICENSE-MIT) veya
[Apache 2.0](LICENSE-APACHE) lisansı ile lisanslanmıştır. Ayrıntılar
[`COPYRIGHT`](COPYRIGHT) dosyasında.

[upstream]: https://github.com/rust-lang/book
[rustdili]: https://github.com/RustDili/rust-book-tr
[mdBook]: https://github.com/rust-lang/mdBook
[youtube]: https://www.youtube.com/@dincertekin
