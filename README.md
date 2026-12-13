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

Çeviri bölüm bölüm ilerliyor. Çevrilmiş sayfaların listesi
[`translated.txt`](translated.txt) dosyasında. Henüz çevrilmemiş bölümler
sitede İngilizce olarak duruyor ve arama motorlarına kapalı (`noindex`).

Türkçeye daha önce çeviri yapan bir topluluk çalışması da var:
[RustDili/rust-book-tr][rustdili].

## Yerelde Derleme

Gerekenler:

- `rust-toolchain` dosyasındaki Rust sürümü (`rustup` bunu otomatik kurar)
- [mdBook] **0.5.1** (yayında da bu sürüm kullanılıyor):

  ```bash
  cargo install mdbook --locked --version 0.5.1
  ```

- Python 3 (link kontrolü ve SEO scriptleri için)

Derleme:

```bash
mdbook build                     # çıktı: dist/rust-lang-book/
python3 scripts/check-links.py   # kırık iç link ve #anchor kontrolü
python3 scripts/seo.py           # canonical, meta etiketleri, sitemap.xml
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

- `src/SUMMARY.md` içindeki başlıklarını çevirin,
- sayfalarını `translated.txt`'ye ekleyin,
- `mdbook build` ve `python3 scripts/check-links.py` hatasız çalışmalı,
- pull request açın.

Kitabın İngilizce içeriğindeki hatalar için upstream'e, yani
[rust-lang/book][upstream] reposuna başvurun.

## Yayın

`main` dalına yapılan her push'ta
[`.github/workflows/deploy.yml`](.github/workflows/deploy.yml) kitabı derler,
linkleri kontrol eder ve [`wrangler.jsonc`](wrangler.jsonc) ile Cloudflare
Workers'a (`rust-lang-book` Worker'ı, `dincertekin.com/rust-lang-book*`
route'u) yayınlar. Gereken GitHub secret'ları `CLOUDFLARE_API_TOKEN` ve
`CLOUDFLARE_ACCOUNT_ID`.

Bu Worker yalnızca `/rust-lang-book` yolunu alır. Ana site (dincertekin.com)
ayrı bir projedir ve bu repo ona dokunmaz.

### Siteden kaldırma

Kitabı yayından kaldırmak, ana siteyi etkilemeden birkaç adımda yapılır:

1. **Otomatik yayını durdur.** Bir sonraki push siteyi yeniden yayınlamasın
   diye GitHub'da Actions → Deploy → "Disable workflow" seç ya da repoyu
   arşivle/sil.
2. **Worker'ı sil.** Repo klasöründe şu komutu çalıştır (Worker adını
   `wrangler.jsonc`'den okur):

   ```bash
   npx wrangler@4 delete
   ```

   Bunun yerine Dashboard → Workers & Pages → `rust-lang-book` → Settings →
   Delete yolunu da kullanabilirsin.
3. **Route'u kontrol et.** Dashboard → dincertekin.com → Workers Routes
   sayfasında `dincertekin.com/rust-lang-book*` kaldıysa sil. Bundan sonra
   bu yol ana siteye düşer (ana sitenin 404 sayfası).
4. **Token'ı sil.** API token yalnızca bu repo için oluşturulduysa My Profile
   → API Tokens sayfasından sil.
5. **Arama motorları.** Sitemap'i ana sitenin `robots.txt`'sine veya Google
   Search Console'a eklediysen oradan kaldır. Sayfalar 404 döndüğü için
   zamanla indeksten düşer; hızlandırmak istersen Search Console → Removals
   bölümünden `https://dincertekin.com/rust-lang-book/` önekiyle kaldırma
   isteği gönder.

## Lisans

Orijinal kitap gibi bu çeviri de tercihinize göre [MIT](LICENSE-MIT) veya
[Apache 2.0](LICENSE-APACHE) lisansı ile lisanslanmıştır. Ayrıntılar
[`COPYRIGHT`](COPYRIGHT) dosyasında.

[upstream]: https://github.com/rust-lang/book
[rustdili]: https://github.com/RustDili/rust-book-tr
[mdBook]: https://github.com/rust-lang/mdBook
[youtube]: https://www.youtube.com/@dincertekin
