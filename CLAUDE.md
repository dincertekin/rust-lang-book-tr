# Rust Kitabı Türkçe Çevirisi

Bu repo, [rust-lang/book](https://github.com/rust-lang/book)'un fork'udur.
Kitap bölüm bölüm Türkçeye çevriliyor ve
<https://dincertekin.com/rust-lang-book/> adresinde, ayrı bir Cloudflare Worker
olarak yayınlanıyor. Ana site (dincertekin.com) başka bir projede; ona
dokunulmaz.

## Derleme ve kontrol

- mdBook sürümü **0.5.1** olmalı (`.github/workflows/deploy.yml` içindeki
  `MDBOOK_VERSION`). Rust sürümü `rust-toolchain` dosyasında tanımlı.
- `mdbook build` komutu çıktıyı `dist/rust-lang-book/` altına yazar
  (`book.toml` → `build-dir`). mdbook-trpl önişlemcileri `cargo run` ile
  kendiliğinden derlenir.
- `python3 scripts/postprocess.py` derlemeden sonra çalışır: henüz
  çevrilmemiş sayfalara giden linkleri doc.rust-lang.org'daki İngilizce
  orijinale yönlendirir; canonical, description, Open Graph ve hreflang
  etiketlerini ekler, `sitemap.xml` üretir.
- Site arayüzündeki metinler de Türkçedir. mdbook'un kendi metinleri
  (klavye kısayolları, arama, temalar, kod düğmeleri) `postprocess.py`
  içindeki `UI_TR` tablosuyla çevrilir. mdBook sürümü yükseltilirse script
  bulamadığı metinleri listeler; tabloyu güncelleyin. Ferris uyarıları
  `ferris.js` içinde.
- `python3 scripts/check-links.py` (postprocess'ten **sonra**) kırık iç
  linkleri ve `#anchor`'ları bulur. mdbook bunlar için **uyarı vermez**.
- Yerel önizleme için `npx wrangler@4 dev` komutunu kullanın, sonra
  <http://localhost:8787/rust-lang-book/> adresini açın. `mdbook serve`
  komutu alt yolu (`site-url`) taklit etmez.
- Yayın: `main`'e push edildiğinde `.github/workflows/deploy.yml` kitabı
  derler, postprocess ve link kontrolünü çalıştırır, `wrangler deploy` ile
  yayınlar. Site tek bir Worker ve tek bir route'tan ibaret kalmalı; ana
  siteye bağımlılık eklemeyin, böylece kolayca kaldırılabilir.
- Yayın altyapısının ayrıntılarını (hesap, token, kaldırma adımları) README'ye
  ya da herkese açık başka bir dosyaya yazmayın.

## Hangi sayfalar yayında?

- **Yalnızca `src/SUMMARY.md`'de listelenen sayfalar derlenir ve sitede
  görünür.** Çevrilmemiş bölümler SUMMARY'ye eklenmez; dosyaları `src/`
  altında çevrilmeyi bekler.
- Kitabın tam içindekiler listesi: `git show c9769034:src/SUMMARY.md`.
- `listings/`, `packages/trpl`, `packages/mdbook-trpl`, `theme/` ve
  `ferris.*` derleme için gereklidir; silmeyin.

## Git

- Commit mesajları **Türkçe** yazılır.
- Commit mesajlarına ve PR açıklamalarına `Co-Authored-By` satırı, "Generated
  with Claude Code" ya da Claude/AI'dan herhangi bir bahis **eklenmez**.

## Bölüm çevirirken uyulacak kurallar

### Dokunulmayacaklar

- **Kod blokları** (```` ``` ```` arası): koda, çıktılara ve komutlara
  dokunmayın. Yalnızca kod içindeki yorumları (`// ...`) çevirin.
  `listings/` altındaki dosyalar derlenip test edildiği için onları
  değiştirmeyin. Bu dosyalardan gelen kodlar (`{{#include}}`) İngilizce kalır.
- `{{#include ...}}`, `{{#rustdoc_include ...}}` ve `{{#...}}` direktifleri
  olduğu gibi kalır.
- `<Listing number="..." file-name="..." caption="...">` etiketlerinde yalnızca
  `caption` değerini çevirin. Diğer öznitelikler değişmez.
- `<!-- ignore -->` yorumları ve linkten hemen sonra geldikleri konum aynen
  kalır.
- `<!-- Old headings. Do not remove or links may break. -->` ile altındaki
  `<a id="..."></a>` satırları **silinmez**.
- Not blokları `> Note:` yerine `> Not:` ile başlar; mdbook-trpl ikisini de
  not kutusu olarak gösterir. Başka bir kelime (ör. "Dikkat:") kullanmayın,
  yoksa düz alıntı olarak görünür.
- Satır içi kod (`` `Vec<T>` ``), dosya adları, komutlar, crate adları ve
  URL'ler çevrilmez.
- `LICENSE-*` ve `COPYRIGHT` dosyaları silinmez ve değiştirilmez.

### Başlıklar ve anchor'lar

Başlık çevrilince mdbook'un ürettiği id de değişir. Diğer bölümlerden gelen
linklerin kırılmaması için **her çevrilen başlığın üstüne eski İngilizce id'yi
koruyan bir anchor ekleyin**. Mevcut "Old headings" bloğunun kalıbını
kullanın:

```markdown
<!-- Old headings. Do not remove or links may break. -->
<a id="rust-program-basics"></a>

### Rust Programının Temelleri
```

Başlığın üstünde zaten bir "Old headings" bloğu varsa, İngilizce id'yi o
bloğa yeni bir `<a id>` satırı olarak ekleyin.

- İngilizce id, başlığın çeviriden önceki halinden üretilir. Kurallar:
  küçük harf, boşluk yerine `-`, noktalama ve backtick'ler atılır.
- Türkçe id'yi de mdbook aynı kurallarla üretir ve Türkçe harfleri korur:
  `Rust Programının Anatomisi` → `rust-programının-anatomisi`. `İ` harfi
  `i` olur.
- Çevrilen bölüm içindeki linkler yeni Türkçe id'yi kullanabilir. Diğer
  bölümlerdeki linkler İngilizce id ile çalışmaya devam eder. Emin olmadığınız
  durumda id'yi derlenmiş HTML'den kontrol edin.
- Dosya adları (`ch03-01-....md`) **değişmez**.

### Linkler

- Rust'ın diğer belgelerine giden linkler mutlak adres olmalı:
  `https://doc.rust-lang.org/stable/std/...`. Upstream'deki `../std/...`
  gibi göreli linkler bu sitede `dincertekin.com/std/...` adresine gider ve
  kırılır. Upstream'den yeni değişiklik alırken bunları da düzeltin.
- Link referans adlarını (`[install]: ...`) değiştirmeyin. Yalnızca görünen
  metni çevirin.

### Dil ve terimler

- Terimler için her zaman [`glossary.md`](glossary.md) dosyasına uyun. Yeni
  bir terim için karar verdiğinizde oraya ekleyin.
- Akıcı ve doğal bir Türkçe kullanın. Kelime kelime çevirmeyin. Gerekirse
  cümleleri bölün ya da birleştirin, ama anlamı ve teknik doğruluğu koruyun.
- Okura "siz" diye hitap edin. Kitabın "we" ile kurduğu anlatımı "biz" ile
  sürdürün.
- İlk geçtikleri yerde terimin İngilizcesini parantez içinde verebilirsiniz:
  _sahiplik (ownership)_.
- Tırnaklar upstream'deki gibi kalabilir (“ ”). Bölüm başvurularını da
  çevirin: `the “Installation” section` → `“Kurulum” bölümü`.

### Her bölümden sonra

1. Bölümü, Türkçe başlıklarıyla `src/SUMMARY.md`'ye ekleyin (tam liste için
   yukarıya bakın). Sayfa ancak o zaman sitede ve sitemap'te görünür.
2. `mdbook build` ve `python3 scripts/postprocess.py` hatasız tamamlanmalı.
3. `python3 scripts/check-links.py` **0 kırık link** raporlamalı.
4. Değişen bölümdeki `<Listing>`, `{{#include}}` ve `<!-- ignore -->`
   sayısını çeviriden önceki halle karşılaştırın. Sayılar aynı olmalı:
   `git diff --stat` ve `grep -c`.
