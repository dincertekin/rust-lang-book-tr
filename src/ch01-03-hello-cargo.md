<!-- Old headings. Do not remove or links may break. -->
<a id="hello-cargo"></a>

## Merhaba, Cargo!

Cargo, Rust'ın derleme sistemi ve paket yöneticisidir. Rustacean'ların çoğu Rust
projelerini yönetmek için bu aracı kullanır, çünkü Cargo sizin yerinize pek çok
işi halleder: kodunuzu derlemek, kodunuzun ihtiyaç duyduğu kütüphaneleri
indirmek ve bu kütüphaneleri derlemek gibi. (Kodunuzun ihtiyaç duyduğu
kütüphanelere _bağımlılık_ diyoruz.)

Şimdiye kadar yazdığımız gibi en basit Rust programlarının hiçbir bağımlılığı
yoktur. “Hello, world!” projesini Cargo ile oluştursaydık, Cargo'nun yalnızca
kodunuzu derlemekle ilgilenen kısmını kullanırdık. Daha karmaşık Rust programları
yazdıkça bağımlılıklar ekleyeceksiniz ve projeye Cargo ile başlarsanız
bağımlılık eklemek çok daha kolay olur.

Rust projelerinin büyük çoğunluğu Cargo kullandığı için kitabın geri kalanı da
sizin Cargo kullandığınızı varsayıyor. [“Kurulum”][installation]<!-- ignore -->
bölümünde anlatılan resmî yükleyicileri kullandıysanız Cargo, Rust ile birlikte
kurulmuş olarak gelir. Rust'ı başka bir yolla kurduysanız, terminalinize şunu
girerek Cargo'nun kurulu olup olmadığını kontrol edin:

```console
$ cargo --version
```

Bir sürüm numarası görüyorsanız Cargo kurulu demektir! `command not found` gibi
bir hata görüyorsanız, Cargo'yu ayrıca nasıl kuracağınızı öğrenmek için
kullandığınız kurulum yönteminin belgelerine bakın.

<!-- Old headings. Do not remove or links may break. -->
<a id="creating-a-project-with-cargo"></a>

### Cargo ile Proje Oluşturmak

Cargo ile yeni bir proje oluşturalım ve ilk “Hello, world!” projemizden nasıl
farklı olduğuna bakalım. _projects_ dizininize (ya da kodunuzu saklamaya karar
verdiğiniz yere) geri dönün. Ardından, hangi işletim sistemini kullanıyor
olursanız olun, şunu çalıştırın:

```console
$ cargo new hello_cargo
$ cd hello_cargo
```

İlk komut, _hello_cargo_ adında yeni bir dizin ve proje oluşturur. Projemize
_hello_cargo_ adını verdik; Cargo da proje dosyalarını aynı adlı bir dizinde
oluşturur.

_hello_cargo_ dizinine girin ve dosyaları listeleyin. Cargo'nun bizim için iki
dosya ve bir dizin oluşturduğunu göreceksiniz: bir _Cargo.toml_ dosyası ve
içinde _main.rs_ dosyası bulunan bir _src_ dizini.

Cargo ayrıca bir _.gitignore_ dosyasıyla birlikte yeni bir Git deposu da
başlatır. `cargo new` komutunu mevcut bir Git deposunun içinde çalıştırırsanız
Git dosyaları oluşturulmaz; bu davranışı `cargo new --vcs=git` kullanarak
değiştirebilirsiniz.

> Not: Git yaygın bir sürüm kontrol sistemidir. `--vcs` seçeneğini kullanarak
> `cargo new` komutunun farklı bir sürüm kontrol sistemi kullanmasını ya da hiç
> kullanmamasını sağlayabilirsiniz. Kullanılabilir seçenekleri görmek için
> `cargo new --help` komutunu çalıştırın.

_Cargo.toml_ dosyasını istediğiniz metin düzenleyicide açın. Liste 1-2'deki koda
benzer görünmelidir.

<Listing number="1-2" file-name="Cargo.toml" caption="`cargo new` tarafından oluşturulan *Cargo.toml* dosyasının içeriği">

```toml
[package]
name = "hello_cargo"
version = "0.1.0"
edition = "2024"

[dependencies]
```

</Listing>

Bu dosya, Cargo'nun yapılandırma biçimi olan [_TOML_][toml]<!-- ignore -->
(_Tom’s Obvious, Minimal Language_) biçimindedir.

İlk satırdaki `[package]`, ardından gelen ifadelerin bir paketi
yapılandırdığını belirten bir bölüm başlığıdır. Bu dosyaya daha fazla bilgi
ekledikçe başka bölümler de ekleyeceğiz.

Sonraki üç satır, Cargo'nun programınızı derlemek için ihtiyaç duyduğu
yapılandırma bilgilerini belirler: adı, sürümü ve kullanılacak Rust edition'ı.
`edition` anahtarından [Ek E][appendix-e]<!-- ignore -->'de bahsedeceğiz.

Son satırdaki `[dependencies]`, projenizin bağımlılıklarını listeleyeceğiniz
bölümün başlangıcıdır. Rust'ta kod paketlerine _crate_ denir. Bu proje için
başka crate'lere ihtiyacımız yok, ama 2. Bölüm'deki ilk projede ihtiyacımız
olacak; bağımlılıklar bölümünü o zaman kullanacağız.

Şimdi _src/main.rs_ dosyasını açın ve bir göz atın:

<span class="filename">Dosya adı: src/main.rs</span>

```rust
fn main() {
    println!("Hello, world!");
}
```

Cargo sizin için tıpkı Liste 1-1'de yazdığımız gibi bir “Hello, world!” programı
oluşturdu! Şimdiye kadar kendi projemizle Cargo'nun oluşturduğu proje arasındaki
farklar şunlar: Cargo kodu _src_ dizinine koydu ve en üst dizinde bir
_Cargo.toml_ yapılandırma dosyamız var.

Cargo, kaynak dosyalarınızın _src_ dizininde olmasını bekler. En üst seviyedeki
proje dizini yalnızca README dosyaları, lisans bilgileri, yapılandırma
dosyaları ve kodunuzla ilgisi olmayan diğer şeyler içindir. Cargo kullanmak
projelerinizi düzenli tutmanıza yardımcı olur. Her şeyin bir yeri vardır ve her
şey kendi yerindedir.

Cargo kullanmayan bir projeye başladıysanız (bizim “Hello, world!” projesinde
yaptığımız gibi), onu Cargo kullanan bir projeye dönüştürebilirsiniz. Proje
kodunu _src_ dizinine taşıyın ve uygun bir _Cargo.toml_ dosyası oluşturun. Bu
_Cargo.toml_ dosyasını edinmenin kolay bir yolu, dosyayı sizin için otomatik
olarak oluşturan `cargo init` komutunu çalıştırmaktır.

<!-- Old headings. Do not remove or links may break. -->
<a id="building-and-running-a-cargo-project"></a>

### Bir Cargo Projesini Derlemek ve Çalıştırmak

Şimdi “Hello, world!” programını Cargo ile derleyip çalıştırdığımızda nelerin
değiştiğine bakalım! _hello_cargo_ dizinindeyken şu komutu girerek projenizi
derleyin:

```console
$ cargo build
   Compiling hello_cargo v0.1.0 (file:///projects/hello_cargo)
    Finished dev [unoptimized + debuginfo] target(s) in 2.85 secs
```

Bu komut, çalıştırılabilir dosyayı bulunduğunuz dizin yerine
_target/debug/hello_cargo_ (Windows'ta _target\debug\hello_cargo.exe_) yoluna
oluşturur. Varsayılan derleme bir hata ayıklama (debug) derlemesi olduğu için
Cargo ikili dosyayı _debug_ adlı bir dizine koyar. Çalıştırılabilir dosyayı şu
komutla çalıştırabilirsiniz:

```console
$ ./target/debug/hello_cargo # Windows'ta .\target\debug\hello_cargo.exe
Hello, world!
```

Her şey yolunda giderse terminale `Hello, world!` yazdırılmalı. `cargo build`
komutunu ilk kez çalıştırmak, Cargo'nun en üst seviyede yeni bir dosya daha
oluşturmasına yol açar: _Cargo.lock_. Bu dosya, projenizdeki bağımlılıkların
tam sürümlerini takip eder. Bu projenin bağımlılığı olmadığı için dosya oldukça
boş. Bu dosyayı hiçbir zaman elle değiştirmeniz gerekmez; içeriğini Cargo sizin
için yönetir.

Az önce bir projeyi `cargo build` ile derleyip `./target/debug/hello_cargo` ile
çalıştırdık, ama kodu derleyip ardından oluşan çalıştırılabilir dosyayı
çalıştırmak için `cargo run` komutunu da kullanabiliriz; hepsi tek bir komutla:

```console
$ cargo run
    Finished dev [unoptimized + debuginfo] target(s) in 0.0 secs
     Running `target/debug/hello_cargo`
Hello, world!
```

`cargo run` kullanmak, önce `cargo build` çalıştırmayı hatırlayıp sonra ikili
dosyanın tam yolunu yazmaktan daha pratiktir; bu yüzden geliştiricilerin çoğu
`cargo run` kullanır.

Bu sefer Cargo'nun `hello_cargo`'yu derlediğini gösteren bir çıktı görmediğimize
dikkat edin. Cargo dosyaların değişmediğini anladı, bu yüzden yeniden derlemedi
ve yalnızca ikili dosyayı çalıştırdı. Kaynak kodunuzu değiştirmiş olsaydınız,
Cargo projeyi çalıştırmadan önce yeniden derlerdi ve şu çıktıyı görürdünüz:

```console
$ cargo run
   Compiling hello_cargo v0.1.0 (file:///projects/hello_cargo)
    Finished dev [unoptimized + debuginfo] target(s) in 0.33 secs
     Running `target/debug/hello_cargo`
Hello, world!
```

Cargo ayrıca `cargo check` adında bir komut da sunar. Bu komut kodunuzun
derlendiğinden emin olmak için hızlıca kontrol eder, ama çalıştırılabilir dosya
üretmez:

```console
$ cargo check
   Checking hello_cargo v0.1.0 (file:///projects/hello_cargo)
    Finished dev [unoptimized + debuginfo] target(s) in 0.32 secs
```

Neden çalıştırılabilir bir dosya istemeyesiniz ki? `cargo check` çoğu zaman
`cargo build`'den çok daha hızlıdır, çünkü çalıştırılabilir dosya üretme adımını
atlar. Kodu yazarken çalışmanızı sürekli kontrol ediyorsanız, `cargo check`
kullanmak projenizin hâlâ derlenip derlenmediğini öğrenme sürecini
hızlandıracaktır! Bu yüzden pek çok Rustacean, programını yazarken derlendiğinden
emin olmak için düzenli olarak `cargo check` çalıştırır. Çalıştırılabilir dosyayı
kullanmaya hazır olduklarında da `cargo build` çalıştırırlar.

Şimdiye kadar Cargo hakkında öğrendiklerimizi özetleyelim:

- `cargo new` ile bir proje oluşturabiliriz.
- `cargo build` ile bir projeyi derleyebiliriz.
- `cargo run` ile bir projeyi tek adımda derleyip çalıştırabiliriz.
- `cargo check` ile, ikili dosya üretmeden bir projeyi hatalara karşı kontrol
  edebiliriz.
- Cargo, derlemenin sonucunu kodumuzla aynı dizine kaydetmek yerine
  _target/debug_ dizininde saklar.

Cargo kullanmanın bir başka avantajı da hangi işletim sisteminde çalışırsanız
çalışın komutların aynı olmasıdır. Bu yüzden bundan sonra Linux ve macOS için
Windows'tan ayrı talimatlar vermeyeceğiz.

<!-- Old headings. Do not remove or links may break. -->
<a id="building-for-release"></a>

### Yayın İçin Derlemek

Projeniz sonunda yayına hazır olduğunda, onu optimizasyonlarla derlemek için
`cargo build --release` komutunu kullanabilirsiniz. Bu komut çalıştırılabilir
dosyayı _target/debug_ yerine _target/release_ dizininde oluşturur.
Optimizasyonlar Rust kodunuzun daha hızlı çalışmasını sağlar, ama onları açmak
programınızın derlenme süresini uzatır. İki farklı profil olmasının nedeni de
budur: biri hızlı ve sık sık yeniden derlemek istediğiniz geliştirme süreci
için, diğeri ise bir kullanıcıya vereceğiniz, tekrar tekrar derlenmeyecek ve
olabildiğince hızlı çalışacak nihai programı derlemek için. Kodunuzun çalışma
süresini ölçüyorsanız (benchmark), `cargo build --release` çalıştırdığınızdan ve
ölçümü _target/release_ dizinindeki çalıştırılabilir dosyayla yaptığınızdan emin
olun.

<!-- Old headings. Do not remove or links may break. -->
<a id="cargo-as-convention"></a>
<a id="leveraging-cargos-conventions"></a>

### Cargo'nun Geleneklerinden Yararlanmak

Basit projelerde Cargo, doğrudan `rustc` kullanmaya göre pek fazla değer
katmaz; ama programlarınız karmaşıklaştıkça değerini kanıtlayacaktır. Programlar
birden fazla dosyaya yayıldığında ya da bir bağımlılığa ihtiyaç duyduğunda,
derlemeyi Cargo'nun yönetmesine izin vermek çok daha kolaydır.

`hello_cargo` projesi basit olsa da, Rust kariyerinizin geri kalanında
kullanacağınız gerçek araçların büyük kısmını şimdiden kullanıyor. Hatta mevcut
herhangi bir proje üzerinde çalışmak için, kodu Git ile indirmek, o projenin
dizinine geçmek ve derlemek üzere şu komutları kullanabilirsiniz:

```console
$ git clone example.org/someproject
$ cd someproject
$ cargo build
```

Cargo hakkında daha fazla bilgi için [belgelerine][cargo] göz atın.

<!-- Old headings. Do not remove or links may break. -->
<a id="summary"></a>

## Özet

Rust yolculuğunuza şimdiden harika bir başlangıç yaptınız! Bu bölümde şunları
öğrendiniz:

- `rustup` kullanarak Rust'ın en son kararlı sürümünü kurmak.
- Daha yeni bir Rust sürümüne güncellemek.
- Yerel olarak kurulu belgeleri açmak.
- Doğrudan `rustc` kullanarak bir “Hello, world!” programı yazıp çalıştırmak.
- Cargo'nun geleneklerini kullanarak yeni bir proje oluşturup çalıştırmak.

Rust kodu okumaya ve yazmaya alışmak için daha kapsamlı bir program yazmanın
tam zamanı. Bu yüzden 2. Bölüm'de bir tahmin oyunu programı yazacağız. Yaygın
programlama kavramlarının Rust'ta nasıl çalıştığını öğrenerek başlamayı tercih
ederseniz, önce 3. Bölüm'e bakın, ardından 2. Bölüm'e dönün.

[installation]: ch01-01-installation.html#kurulum
[toml]: https://toml.io
[appendix-e]: appendix-05-editions.html
[cargo]: https://doc.rust-lang.org/cargo/
