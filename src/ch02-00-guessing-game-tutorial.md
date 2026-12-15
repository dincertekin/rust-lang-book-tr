<!-- Old headings. Do not remove or links may break. -->
<a id="programming-a-guessing-game"></a>

# Tahmin Oyunu Programlamak

Birlikte uygulamalı bir proje üzerinde çalışarak Rust'a hızlı bir giriş
yapalım! Bu bölüm, birkaç yaygın Rust kavramını gerçek bir programda nasıl
kullanacağınızı göstererek sizi bu kavramlarla tanıştırıyor. `let`, `match`,
metotlar, ilişkili fonksiyonlar, harici crate'ler ve daha fazlasını
öğreneceksiniz! Sonraki bölümlerde bu fikirleri daha ayrıntılı inceleyeceğiz.
Bu bölümde ise yalnızca temelleri pratik edeceksiniz.

Programlamaya yeni başlayanlar için klasik bir problemi kodlayacağız: bir tahmin
oyunu. Oyun şöyle işliyor: Program 1 ile 100 arasında rastgele bir tam sayı
üretir. Ardından oyuncudan bir tahmin girmesini ister. Tahmin girildikten sonra
program, tahminin çok küçük mü yoksa çok büyük mü olduğunu söyler. Tahmin
doğruysa oyun bir tebrik mesajı yazdırır ve kapanır.

<!-- Old headings. Do not remove or links may break. -->
<a id="setting-up-a-new-project"></a>

## Yeni Bir Proje Oluşturmak

Yeni bir proje oluşturmak için 1. Bölüm'de oluşturduğunuz _projects_ dizinine
gidin ve Cargo ile şöyle yeni bir proje oluşturun:

```console
$ cargo new guessing_game
$ cd guessing_game
```

İlk komut olan `cargo new`, ilk argüman olarak projenin adını
(`guessing_game`) alır. İkinci komut yeni projenin dizinine geçer.

Oluşturulan _Cargo.toml_ dosyasına bakın:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial
rm -rf no-listing-01-cargo-new
cargo new no-listing-01-cargo-new --name guessing_game
cd no-listing-01-cargo-new
cargo run > output.txt 2>&1
cd ../../..
-->

<span class="filename">Dosya adı: Cargo.toml</span>

```toml
{{#include ../listings/ch02-guessing-game-tutorial/no-listing-01-cargo-new/Cargo.toml}}
```

1. Bölüm'de gördüğünüz gibi `cargo new` sizin için bir “Hello, world!”
programı oluşturur. _src/main.rs_ dosyasına göz atın:

<span class="filename">Dosya adı: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/no-listing-01-cargo-new/src/main.rs}}
```

Şimdi bu “Hello, world!” programını `cargo run` komutuyla tek adımda derleyip
çalıştıralım:

```console
{{#include ../listings/ch02-guessing-game-tutorial/no-listing-01-cargo-new/output.txt}}
```

`run` komutu, bu oyunda yapacağımız gibi bir proje üzerinde hızlı adımlarla
ilerlemeniz ve bir sonraki adıma geçmeden önce her adımı hızlıca test etmeniz
gerektiğinde çok işe yarar.

_src/main.rs_ dosyasını yeniden açın. Bütün kodu bu dosyaya yazacaksınız.

<!-- Old headings. Do not remove or links may break. -->
<a id="processing-a-guess"></a>

## Tahmini İşlemek

Tahmin oyunu programının ilk kısmı kullanıcıdan girdi isteyecek, bu girdiyi
işleyecek ve girdinin beklenen biçimde olup olmadığını kontrol edecek. İşe,
oyuncunun bir tahmin girmesini sağlayarak başlayacağız. Liste 2-1'deki kodu
_src/main.rs_ dosyasına girin.

<Listing number="2-1" file-name="src/main.rs" caption="Kullanıcıdan bir tahmin alıp ekrana yazdıran kod">

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:all}}
```

</Listing>

Bu kod epey bilgi içeriyor, o yüzden satır satır inceleyelim. Kullanıcı
girdisini alıp sonucu çıktı olarak yazdırmak için `io` girdi/çıktı
kütüphanesini kapsama almamız gerekiyor. `io` kütüphanesi, `std` olarak bilinen
standart kütüphaneden gelir:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:io}}
```

Rust, standart kütüphanede tanımlı bir dizi öğeyi varsayılan olarak her
programın kapsamına alır. Bu kümeye _prelude_ denir; içinde neler olduğunu
[standart kütüphane belgelerinde][prelude] görebilirsiniz.

Kullanmak istediğiniz bir tür prelude'da yoksa, o türü bir `use` deyimiyle
açıkça kapsama almanız gerekir. `std::io` kütüphanesini kullanmak size,
kullanıcı girdisi alabilmek de dahil olmak üzere pek çok faydalı özellik
sağlar.

1. Bölüm'de gördüğünüz gibi `main` fonksiyonu programın giriş noktasıdır:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:main}}
```

`fn` sözdizimi yeni bir fonksiyon bildirir; parantezler, `()`, parametre
olmadığını gösterir; süslü parantez, `{`, ise fonksiyonun gövdesini başlatır.

Yine 1. Bölüm'de öğrendiğiniz gibi `println!`, ekrana bir dizge yazdıran bir
makrodur:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:print}}
```

Bu kod, oyunun ne olduğunu söyleyen ve kullanıcıdan girdi isteyen bir mesaj
yazdırıyor.

<!-- Old headings. Do not remove or links may break. -->
<a id="storing-values-with-variables"></a>

### Değerleri Değişkenlerde Saklamak

Ardından, kullanıcı girdisini saklamak için şöyle bir _değişken_
oluşturacağız:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:string}}
```

Program ilginçleşmeye başladı! Bu küçük satırda pek çok şey oluyor. Değişkeni
oluşturmak için `let` deyimini kullanıyoruz. İşte başka bir örnek:

```rust,ignore
let apples = 5;
```

Bu satır `apples` adında yeni bir değişken oluşturur ve onu `5` değerine
bağlar. Rust'ta değişkenler varsayılan olarak değiştirilemezdir (immutable);
yani değişkene bir değer verdikten sonra bu değer değişmez. Bu kavramı
3. Bölüm'deki [“Değişkenler ve Değiştirilebilirlik”][variables-and-mutability]<!-- ignore -->
kısmında ayrıntılı olarak ele alacağız. Bir değişkeni değiştirilebilir
(mutable) yapmak için değişken adının önüne `mut` ekleriz:

```rust,ignore
let apples = 5; // değiştirilemez
let mut bananas = 5; // değiştirilebilir
```

> Not: `//` sözdizimi, satırın sonuna kadar süren bir yorum başlatır. Rust
> yorumlardaki her şeyi yok sayar. Yorumları [3. Bölüm][comments]<!-- ignore -->'de
> daha ayrıntılı ele alacağız.

Tahmin oyunu programına dönersek, artık `let mut guess` ifadesinin `guess`
adında değiştirilebilir bir değişken tanımlayacağını biliyorsunuz. Eşittir
işareti (`=`), Rust'a değişkene şimdi bir şey bağlamak istediğimizi söyler.
Eşittir işaretinin sağında, `guess`'in bağlandığı değer yer alır: Bu değer,
yeni bir `String` örneği döndüren `String::new` fonksiyonunun çağrılmasının
sonucudur. [`String`][string]<!-- ignore -->, standart kütüphanenin sağladığı,
büyüyebilen ve UTF-8 ile kodlanmış metin parçası olan bir dizge türüdür.

`::new` satırındaki `::` sözdizimi, `new`'in `String` türünün bir ilişkili
fonksiyonu olduğunu gösterir. _İlişkili fonksiyon_ (associated function), bir
tür üzerinde (burada `String`) tanımlanmış bir fonksiyondur. Bu `new`
fonksiyonu yeni ve boş bir dizge oluşturur. Pek çok türde bir `new` fonksiyonu
bulacaksınız, çünkü bu, bir türden yeni bir değer oluşturan fonksiyonlar için
yaygın bir addır.

Toparlarsak, `let mut guess = String::new();` satırı, şu anda yeni ve boş bir
`String` örneğine bağlı olan değiştirilebilir bir değişken oluşturdu. Oh be!

<!-- Old headings. Do not remove or links may break. -->
<a id="receiving-user-input"></a>

### Kullanıcı Girdisini Almak

Programın ilk satırında `use std::io;` ile standart kütüphanenin girdi/çıktı
işlevselliğini dahil ettiğimizi hatırlayın. Şimdi `io` modülündeki `stdin`
fonksiyonunu çağıracağız; bu fonksiyon kullanıcı girdisini işlememizi
sağlayacak:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:read}}
```

Programın başında `io` modülünü `use std::io;` ile içe aktarmamış olsaydık, bu
fonksiyon çağrısını `std::io::stdin` şeklinde yazarak fonksiyonu yine de
kullanabilirdik. `stdin` fonksiyonu, terminalinizin standart girdisine erişim
sağlayan bir tanıtıcıyı (handle) temsil eden
[`std::io::Stdin`][iostdin]<!-- ignore --> türünün bir örneğini döndürür.

Ardından `.read_line(&mut guess)` satırı, kullanıcıdan girdi almak için
standart girdi tanıtıcısı üzerinde [`read_line`][read_line]<!--
ignore --> metodunu çağırır. Kullanıcı girdisini hangi dizgede saklayacağını
söylemek için de `read_line`'a argüman olarak `&mut guess` veriyoruz.
`read_line`'ın bütün işi, kullanıcının standart girdiye yazdığı her şeyi alıp
bir dizgenin sonuna eklemektir (dizgenin mevcut içeriğinin üzerine yazmadan);
bu yüzden o dizgeyi argüman olarak veriyoruz. Metodun dizgenin içeriğini
değiştirebilmesi için dizge argümanının değiştirilebilir olması gerekir.

`&`, bu argümanın bir _referans_ olduğunu gösterir. Referanslar, kodunuzun
birden fazla kısmının aynı veriye, o veriyi bellekte birden fazla kez
kopyalamaya gerek kalmadan erişmesini sağlar. Referanslar karmaşık bir
özelliktir ve Rust'ın en büyük avantajlarından biri, referans kullanmanın ne
kadar güvenli ve kolay olduğudur. Bu programı bitirmek için bu ayrıntıların
çoğunu bilmenize gerek yok. Şimdilik bilmeniz gereken tek şey, referansların da
değişkenler gibi varsayılan olarak değiştirilemez olduğudur. Bu yüzden onu
değiştirilebilir yapmak için `&guess` yerine `&mut guess` yazmanız gerekir.
(Referansları 4. Bölüm daha ayrıntılı açıklayacak.)

<!-- Old headings. Do not remove or links may break. -->

<a id="handling-potential-failure-with-the-result-type"></a>
<a id="handling-potential-failure-with-result"></a>

### Olası Hataları `Result` ile Ele Almak

Hâlâ aynı kod satırı üzerinde çalışıyoruz. Şu anda üçüncü bir metin satırından
bahsediyoruz, ama bunun hâlâ tek bir mantıksal kod satırının parçası olduğuna
dikkat edin. Sıradaki kısım şu metot:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:expect}}
```

Bu kodu şöyle de yazabilirdik:

```rust,ignore
io::stdin().read_line(&mut guess).expect("Failed to read line");
```

Ancak uzun tek bir satırı okumak zordur, bu yüzden onu bölmek en iyisidir.
`.method_name()` sözdizimiyle bir metot çağırdığınızda, uzun satırları bölmek
için yeni bir satıra geçmek ve başka boşluklar eklemek çoğu zaman akıllıca
olur. Şimdi bu satırın ne yaptığına bakalım.

Daha önce de söylediğimiz gibi `read_line`, kullanıcının girdiği her şeyi
kendisine verdiğimiz dizgeye koyar; ama aynı zamanda bir `Result` değeri de
döndürür. [`Result`][result]<!--
ignore -->, kısaca _enum_ olarak da anılan bir
[_numaralandırmadır (enumeration)_][enums]<!-- ignore -->: Birden fazla olası
durumdan birinde bulunabilen bir türdür. Bu olası durumların her birine
_varyant_ (variant) diyoruz.

Enum'ları [6. Bölüm][enums]<!-- ignore --> daha ayrıntılı ele alacak. Bu
`Result` türlerinin amacı, hata yönetimi bilgisini kodlamaktır.

`Result`'ın varyantları `Ok` ve `Err`'dir. `Ok` varyantı işlemin başarılı
olduğunu gösterir ve başarıyla üretilen değeri içerir. `Err` varyantı işlemin
başarısız olduğu anlamına gelir ve işlemin nasıl ya da neden başarısız olduğuna
dair bilgi içerir.

`Result` türündeki değerlerin de, her türden değer gibi, üzerlerinde tanımlı
metotları vardır. Bir `Result` örneğinin çağırabileceğiniz bir
[`expect` metodu][expect]<!-- ignore --> vardır. Bu `Result` örneği bir `Err`
değeriyse, `expect` programın çökmesine ve `expect`'e argüman olarak
verdiğiniz mesajın görüntülenmesine yol açar. `read_line` metodu bir `Err`
döndürürse, bunun nedeni büyük ihtimalle alttaki işletim sisteminden gelen bir
hatadır. Bu `Result` örneği bir `Ok` değeriyse, `expect`, `Ok`'un tuttuğu dönüş
değerini alır ve kullanabilmeniz için yalnızca o değeri size döndürür. Bu
durumda o değer, kullanıcının girdisindeki bayt sayısıdır.

`expect`'i çağırmazsanız program derlenir, ama bir uyarı alırsınız:

```console
{{#include ../listings/ch02-guessing-game-tutorial/no-listing-02-without-expect/output.txt}}
```

Rust, `read_line`'dan dönen `Result` değerini kullanmadığınız konusunda uyarır;
bu, programın olası bir hatayı ele almadığını gösterir.

Uyarıyı susturmanın doğru yolu gerçekten hata yönetimi kodu yazmaktır, ama
bizim durumumuzda bir sorun çıktığında programın çökmesini istiyoruz, bu yüzden
`expect` kullanabiliriz. Hatalardan nasıl kurtulacağınızı
[9. Bölüm][recover]<!-- ignore -->'de öğreneceksiniz.

<!-- Old headings. Do not remove or links may break. -->
<a id="printing-values-with-println-placeholders"></a>

### Değerleri `println!` Yer Tutucularıyla Yazdırmak

Kapanış süslü parantezi dışında, şu ana kadarki kodda konuşmamız gereken tek
bir satır kaldı:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:print_guess}}
```

Bu satır, artık kullanıcının girdisini içeren dizgeyi yazdırır. `{}` süslü
parantez çifti bir yer tutucudur: `{}`'yi bir değeri yerinde tutan küçük yengeç
kıskaçları gibi düşünebilirsiniz. Bir değişkenin değerini yazdırırken değişken
adı süslü parantezlerin içine yazılabilir. Bir ifadenin değerlendirilmesinin
sonucunu yazdırırken ise biçim dizgesine boş süslü parantezler koyun, ardından
biçim dizgesinden sonra, her boş süslü parantez yer tutucusunda aynı sırayla
yazdırılacak ifadeleri virgülle ayırarak listeleyin. Bir değişkeni ve bir
ifadenin sonucunu tek bir `println!` çağrısında yazdırmak şöyle görünür:

```rust
let x = 5;
let y = 10;

println!("x = {x} and y + 2 = {}", y + 2);
```

Bu kod `x = 5 and y + 2 = 12` yazdırır.

<!-- Old headings. Do not remove or links may break. -->
<a id="testing-the-first-part"></a>

### İlk Kısmı Test Etmek

Tahmin oyununun ilk kısmını test edelim. `cargo run` ile çalıştırın:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-01/
cargo clean
cargo run
input 6 -->

```console
$ cargo run
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 6.44s
     Running `target/debug/guessing_game`
Guess the number!
Please input your guess.
6
You guessed: 6
```

Bu noktada oyunun ilk kısmı tamam: Klavyeden girdi alıyor ve ardından onu
yazdırıyoruz.

<!-- Old headings. Do not remove or links may break. -->
<a id="generating-a-secret-number"></a>

## Gizli Bir Sayı Üretmek

Sıradaki adımda kullanıcının tahmin etmeye çalışacağı gizli bir sayı üretmemiz
gerekiyor. Oyunun birden fazla kez oynandığında da eğlenceli olması için gizli
sayı her seferinde farklı olmalı. Oyun çok zor olmasın diye 1 ile 100 arasında
rastgele bir sayı kullanacağız. Rust'ın standart kütüphanesinde henüz rastgele
sayı üretme işlevselliği yok. Ancak Rust ekibi bu işlevselliği sunan bir
[`rand` crate'i][randcrate] sağlıyor.

<!-- Old headings. Do not remove or links may break. -->
<a id="using-a-crate-to-get-more-functionality"></a>
<a id="increasing-functionality-with-a-crate"></a>

### Bir Crate ile İşlevselliği Artırmak

Bir crate'in Rust kaynak kodu dosyalarından oluşan bir koleksiyon olduğunu
hatırlayın. Üzerinde çalıştığımız proje, çalıştırılabilir bir dosya olan bir
_ikili crate_'tir (binary crate). `rand` crate'i ise bir _kütüphane
crate'idir_ (library crate): Başka programlarda kullanılmak üzere yazılmış
kodlar içerir ve tek başına çalıştırılamaz.

Cargo'nun asıl parladığı yer, harici crate'leri yönetme biçimidir. `rand`
kullanan bir kod yazabilmek için önce _Cargo.toml_ dosyasını, `rand` crate'ini
bir bağımlılık olarak içerecek şekilde değiştirmemiz gerekiyor. Şimdi o dosyayı
açın ve Cargo'nun sizin için oluşturduğu `[dependencies]` bölüm başlığının
altına, dosyanın en sonuna şu satırı ekleyin. `rand`'i tam olarak burada
yazdığımız gibi, bu sürüm numarasıyla belirttiğinizden emin olun; yoksa bu
eğitimdeki kod örnekleri çalışmayabilir:

<!-- When updating the version of `rand` used, also update the version of
`rand` used in these files so they all match:

* ch01-01-installation.md
* ch07-04-bringing-paths-into-scope-with-the-use-keyword.md
* ch14-03-cargo-workspaces.md
-->

<span class="filename">Dosya adı: Cargo.toml</span>

```toml
{{#include ../listings/ch02-guessing-game-tutorial/listing-02-02/Cargo.toml:8:}}
```

_Cargo.toml_ dosyasında, bir başlıktan sonra gelen her şey, başka bir bölüm
başlayana kadar o bölümün parçasıdır. `[dependencies]` bölümünde Cargo'ya
projenizin hangi harici crate'lere bağımlı olduğunu ve bu crate'lerin hangi
sürümlerine ihtiyaç duyduğunuzu söylersiniz. Burada `rand` crate'ini `0.10.1`
anlamsal sürüm belirteciyle belirtiyoruz. Cargo, sürüm numaraları yazmak için
bir standart olan [Anlamsal Sürümlemeyi][semver]<!-- ignore --> (Semantic
Versioning, kısaca _SemVer_) anlar. `0.10.1` belirteci aslında `^0.10.1`'in
kısaltmasıdır; bu da en az 0.10.1 olan ama 0.11.0'dan küçük herhangi bir sürüm
anlamına gelir.

Cargo, bu sürümlerin herkese açık API'lerinin 0.10.1 sürümüyle uyumlu olduğunu
kabul eder. Bu belirtim de bu bölümdeki kodla derlenmeye devam edecek en son
yama sürümünü almanızı sağlar. 0.11.0 veya daha yüksek bir sürümün, aşağıdaki
örneklerin kullandığı API ile aynı API'ye sahip olacağının garantisi yoktur.

Şimdi, hiçbir kodu değiştirmeden, Liste 2-2'de gösterildiği gibi projeyi
derleyelim.

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-02/
rm Cargo.lock
cargo clean
cargo build -->

<Listing number="2-2" caption="`rand` crate'ini bağımlılık olarak ekledikten sonra `cargo build` çalıştırmanın çıktısı">

```console
$ cargo build
    Updating crates.io index
     Locking 8 packages to latest Rust 1.96.0 compatible versions
  Downloaded rand_core v0.10.1
  Downloaded chacha20 v0.10.1
  Downloaded rand v0.10.1
  Downloaded 3 crates (162.9KiB) in 0.59s
   Compiling libc v0.2.186
   Compiling rand_core v0.10.1
   Compiling getrandom v0.4.3
   Compiling cfg-if v1.0.4
   Compiling chacha20 v0.10.1
   Compiling rand v0.10.1
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 2.03s
```

</Listing>

Farklı sürüm numaraları (SemVer sayesinde hepsi kodla uyumlu olacaktır!) ve
işletim sistemine bağlı olarak farklı satırlar görebilirsiniz; satırların
sırası da farklı olabilir.

Harici bir bağımlılık eklediğimizde Cargo, o bağımlılığın ihtiyaç duyduğu her
şeyin en son sürümlerini, [Crates.io][cratesio] verilerinin bir kopyası olan
_kayıt deposundan_ (registry) indirir. Crates.io, Rust ekosistemindeki
insanların açık kaynaklı Rust projelerini başkalarının kullanması için
yayımladığı yerdir.

Kayıt deposunu güncelledikten sonra Cargo `[dependencies]` bölümünü kontrol
eder ve listede olup henüz indirilmemiş crate'leri indirir. Bu örnekte
bağımlılık olarak yalnızca `rand`'i listelemiş olsak da Cargo, `rand`'in
çalışmak için bağımlı olduğu diğer crate'leri de indirdi. Crate'ler indirildikten
sonra Rust onları derler, ardından bağımlılıklar hazır olarak projeyi derler.

Hiçbir değişiklik yapmadan hemen yeniden `cargo build` çalıştırırsanız,
`Finished` satırı dışında bir çıktı almazsınız. Cargo bağımlılıkları zaten
indirip derlediğini ve _Cargo.toml_ dosyanızda onlarla ilgili hiçbir şeyi
değiştirmediğinizi bilir. Kodunuzda da bir şey değiştirmediğinizi bildiği için
onu da yeniden derlemez. Yapacak bir şey olmadığından da doğrudan çıkar.

_src/main.rs_ dosyasını açıp küçük bir değişiklik yapar, ardından kaydedip
yeniden derlerseniz yalnızca iki satır çıktı görürsünüz:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-02/
touch src/main.rs
cargo build -->

```console
$ cargo build
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.13s
```

Bu satırlar, Cargo'nun derlemeyi yalnızca _src/main.rs_ dosyasındaki küçük
değişikliğinizle güncellediğini gösteriyor. Bağımlılıklarınız değişmedi, bu
yüzden Cargo onlar için daha önce indirip derlediklerini yeniden
kullanabileceğini biliyor.

<!-- Old headings. Do not remove or links may break. -->
<a id="ensuring-reproducible-builds-with-the-cargo-lock-file"></a>
<a id="ensuring-reproducible-builds"></a>

#### Tekrarlanabilir Derlemeler Sağlamak

Cargo'nun, kodunuzu siz ya da bir başkası her derlediğinde aynı çıktıyı
yeniden üretebilmenizi sağlayan bir mekanizması vardır: Siz aksini belirtene
kadar Cargo yalnızca belirttiğiniz bağımlılık sürümlerini kullanır. Örneğin
gelecek hafta `rand` crate'inin 0.10.2 sürümünün çıktığını ve bu sürümün önemli
bir hata düzeltmesi içerdiğini, ama aynı zamanda kodunuzu bozacak bir gerileme
(regression) de barındırdığını varsayalım. Rust bu durumla başa çıkmak için
`cargo build`'i ilk kez çalıştırdığınızda _Cargo.lock_ dosyasını oluşturur; bu
yüzden artık _guessing_game_ dizininde bu dosya var.

Bir projeyi ilk kez derlediğinizde Cargo, kriterlere uyan bütün bağımlılık
sürümlerini belirler ve bunları _Cargo.lock_ dosyasına yazar. Projenizi daha
sonra derlediğinizde Cargo, _Cargo.lock_ dosyasının var olduğunu görür ve
sürümleri belirleme işini baştan yapmak yerine orada belirtilen sürümleri
kullanır. Bu da size otomatik olarak tekrarlanabilir bir derleme sağlar. Başka
bir deyişle, _Cargo.lock_ dosyası sayesinde projeniz siz açıkça yükseltene
kadar 0.10.1'de kalır. _Cargo.lock_ dosyası tekrarlanabilir derlemeler için
önemli olduğundan, genellikle projenizdeki diğer kodlarla birlikte sürüm
kontrolüne eklenir.

<!-- Old headings. Do not remove or links may break. -->
<a id="updating-a-crate-to-get-a-new-version"></a>

#### Yeni Bir Sürüm İçin Crate'i Güncellemek

Bir crate'i _gerçekten_ güncellemek istediğinizde Cargo, `update` komutunu
sunar. Bu komut _Cargo.lock_ dosyasını yok sayar ve _Cargo.toml_'daki
belirtimlerinize uyan en son sürümlerin hepsini belirler. Ardından Cargo bu
sürümleri _Cargo.lock_ dosyasına yazar. Aksi halde Cargo varsayılan olarak
yalnızca 0.10.1'den büyük ve 0.11.0'dan küçük sürümlere bakar. `rand` crate'i
0.10.2 ve 0.999.0 olmak üzere iki yeni sürüm yayımlamışsa, `cargo update`
çalıştırdığınızda şunu görürsünüz:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-02/
cargo update
assuming there is a new version of rand; otherwise use another update
as a guide to creating the hypothetical output shown here -->

```console
$ cargo update
    Updating crates.io index
     Locking 1 package to latest Rust 1.96.0 compatible version
    Updating rand v0.10.1 -> v0.10.2 (available: v0.999.0)
```

Cargo 0.999.0 sürümünü yok sayar. Bu noktada _Cargo.lock_ dosyanızda, artık
kullandığınız `rand` crate'i sürümünün 0.10.2 olduğunu belirten bir değişiklik
olduğunu da fark edersiniz. `rand`'in 0.999.0 sürümünü ya da 0.999._x_
serisindeki herhangi bir sürümü kullanmak için _Cargo.toml_ dosyasını şöyle
güncellemeniz gerekirdi (bu değişikliği gerçekten yapmayın, çünkü sonraki
örnekler `rand` 0.10 kullandığınızı varsayıyor):

```toml
[dependencies]
rand = "0.999.0"
```

Bir sonraki `cargo build` çalıştırmanızda Cargo, mevcut crate'lerin kayıt
deposunu günceller ve `rand` gereksinimlerinizi belirttiğiniz yeni sürüme göre
yeniden değerlendirir.

[Cargo][doccargo]<!-- ignore --> ve [ekosistemi][doccratesio]<!-- ignore -->
hakkında söylenecek çok daha fazla şey var; bunları 14. Bölüm'de konuşacağız,
ama şimdilik bilmeniz gereken bu kadar. Cargo kütüphaneleri yeniden kullanmayı
çok kolaylaştırır; bu sayede Rustacean'lar birçok paketin bir araya
getirilmesiyle oluşan daha küçük projeler yazabilir.

<!-- Old headings. Do not remove or links may break. -->
<a id="generating-a-random-number"></a>

### Rastgele Bir Sayı Üretmek

Tahmin edilecek bir sayı üretmek için `rand`'i kullanmaya başlayalım. Sıradaki
adım, _src/main.rs_ dosyasını Liste 2-3'te gösterildiği gibi güncellemek.

<Listing number="2-3" file-name="src/main.rs" caption="Rastgele bir sayı üretmek için kod eklemek">

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-03/src/main.rs:all}}
```

</Listing>

Önce `use rand::prelude::*;` satırını ekliyoruz. `prelude` modülü `rand`
crate'inin en sık kullanılan kısımlarını içerir; `use` da bu öğeleri
programımızın kapsamında kullanılabilir hale getirir.

Ardından ortaya iki satır ekliyoruz. İlk satırda, kullanacağımız rastgele sayı
üretecini veren `rand::rng` fonksiyonunu çağırıyoruz: Bu üreteç, çalışmakta
olan iş parçacığına (thread) özeldir ve tohum değeri (seed) işletim sistemi
tarafından verilir. Ardından rastgele sayı üreteci üzerinde `random_range`
metodunu çağırıyoruz. Bu metot, `use rand::prelude::*;` deyimiyle kapsama
aldığımız `rand::prelude` modülünün bir parçası olan `RngExt` trait'i
tarafından tanımlanır. `random_range` metodu argüman olarak bir aralık ifadesi
alır ve bu aralıkta rastgele bir sayı üretir. Burada kullandığımız aralık ifadesi
`start..=end` biçimindedir ve alt ve üst sınırları kapsar; bu yüzden 1 ile 100
arasında bir sayı istemek için `1..=100` belirtmemiz gerekir.

> Not: Bir crate'ten neyi kapsama almanız ve hangi metotlarla fonksiyonları
> çağırmanız gerektiğini kendiliğinden bilemezsiniz; bu yüzden her crate'in,
> nasıl kullanılacağını anlatan belgeleri vardır. Cargo'nun bir başka güzel
> özelliği de `cargo doc --open` komutunun, bütün bağımlılıklarınızın sağladığı
> belgeleri yerelde derleyip tarayıcınızda açmasıdır. Örneğin `rand`
> crate'indeki diğer işlevlerle ilgileniyorsanız `cargo doc --open` komutunu
> çalıştırın ve soldaki kenar çubuğunda `rand`'e tıklayın.

Eklediğimiz ikinci satır gizli sayıyı yazdırır. Bu, programı geliştirirken onu
test edebilmek için işe yarar, ama son sürümden sileceğiz. Program başlar
başlamaz cevabı yazdırıyorsa pek de oyun sayılmaz!

Programı birkaç kez çalıştırmayı deneyin:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-03/
cargo run
4
cargo run
5
-->

```console
$ cargo run
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.02s
     Running `target/debug/guessing_game`
Guess the number!
The secret number is: 7
Please input your guess.
4
You guessed: 4

$ cargo run
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.02s
     Running `target/debug/guessing_game`
Guess the number!
The secret number is: 83
Please input your guess.
5
You guessed: 5
```

Her seferinde farklı rastgele sayılar almalısınız ve bunların hepsi 1 ile 100
arasında olmalı. Uyarı alırsanız bunları güvenle yok sayabilirsiniz. Hata
alırsanız, _Cargo.toml_ dosyanızda `rand = "0.10.1"` satırının olup olmadığını
kontrol edin; çünkü `rand`'in gelecekteki sürümlerinin API'si farklı olabilir.
Yine de `0.10` serisindeki her sürüm bu bölümdeki kodla çalışmalıdır.

<!-- Old headings. Do not remove or links may break. -->
<a id="comparing-the-guess-to-the-secret-number"></a>

## Tahmini Gizli Sayıyla Karşılaştırmak

Artık elimizde kullanıcı girdisi ve rastgele bir sayı olduğuna göre bunları
karşılaştırabiliriz. Bu adım Liste 2-4'te gösteriliyor. Birazdan açıklayacağımız
gibi, bu kodun henüz derlenmeyeceğini unutmayın.

<Listing number="2-4" file-name="src/main.rs" caption="İki sayıyı karşılaştırmanın olası dönüş değerlerini ele almak">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-04/src/main.rs:here}}
```

</Listing>

Önce, standart kütüphaneden `std::cmp::Ordering` adlı bir türü kapsama alan
başka bir `use` deyimi ekliyoruz. `Ordering` türü de bir enum'dır ve `Less`,
`Greater` ve `Equal` varyantlarına sahiptir. Bunlar, iki değeri
karşılaştırdığınızda mümkün olan üç sonuçtur.

Ardından en alta, `Ordering` türünü kullanan beş yeni satır ekliyoruz. `cmp`
metodu iki değeri karşılaştırır ve karşılaştırılabilen her şey üzerinde
çağrılabilir. Karşılaştırmak istediğiniz şeye bir referans alır: Burada
`guess`'i `secret_number` ile karşılaştırıyor. Ardından, `use` deyimiyle
kapsama aldığımız `Ordering` enum'ının bir varyantını döndürür. `guess` ve
`secret_number` değerleriyle yapılan `cmp` çağrısından `Ordering`'in hangi
varyantının döndüğüne bakarak bundan sonra ne yapacağımıza karar vermek için bir
[`match`][match]<!-- ignore --> ifadesi kullanıyoruz.

Bir `match` ifadesi _kollardan_ (arms) oluşur. Bir kol, eşleştirilecek bir
_desenden_ (pattern) ve `match`'e verilen değer o kolun desenine uyduğunda
çalıştırılacak koddan oluşur. Rust, `match`'e verilen değeri alır ve sırayla
her kolun desenine bakar. Desenler ve `match` yapısı Rust'ın güçlü
özellikleridir: Kodunuzun karşılaşabileceği çeşitli durumları ifade etmenizi
sağlar ve hepsini ele aldığınızdan emin olurlar. Bu özellikler sırasıyla
6. Bölüm'de ve 19. Bölüm'de ayrıntılı olarak ele alınacak.

Burada kullandığımız `match` ifadesiyle bir örnek üzerinden ilerleyelim.
Kullanıcının 50 tahmin ettiğini ve bu sefer rastgele üretilen gizli sayının 38
olduğunu varsayalım.

Kod 50'yi 38 ile karşılaştırdığında, 50 38'den büyük olduğu için `cmp` metodu
`Ordering::Greater` döndürür. `match` ifadesi `Ordering::Greater` değerini alır
ve her kolun desenini kontrol etmeye başlar. İlk kolun desenine,
`Ordering::Less`'e bakar ve `Ordering::Greater` değerinin `Ordering::Less` ile
eşleşmediğini görür; bu yüzden o koldaki kodu yok sayar ve sonraki kola geçer.
Sonraki kolun deseni `Ordering::Greater`'dır ve bu, `Ordering::Greater` ile
_gerçekten_ eşleşir! O koldaki kod çalışır ve ekrana `Too big!` yazdırır.
`match` ifadesi ilk başarılı eşleşmeden sonra sona erer, bu yüzden bu senaryoda
son kola bakmaz.

Ancak Liste 2-4'teki kod henüz derlenmeyecek. Deneyelim:

<!--
The error numbers in this output should be that of the code **WITHOUT** the
anchor or snip comments
-->

```console
{{#include ../listings/ch02-guessing-game-tutorial/listing-02-04/output.txt}}
```

Hatanın özü, _uyumsuz türler_ (mismatched types) olduğunu söylüyor. Rust'ın
güçlü ve statik bir tür sistemi vardır. Bununla birlikte tür çıkarımı da yapar.
`let mut guess = String::new()` yazdığımızda Rust, `guess`'in bir `String`
olması gerektiğini çıkarabildi ve türü bize yazdırmadı. `secret_number` ise bir
sayı türüdür. Rust'ın birkaç sayı türü 1 ile 100 arasında bir değere sahip
olabilir: 32 bitlik bir sayı olan `i32`, işaretsiz 32 bitlik bir sayı olan
`u32`, 64 bitlik bir sayı olan `i64` ve diğerleri. Aksi belirtilmedikçe Rust
varsayılan olarak `i32` kullanır; başka bir yere Rust'ın farklı bir sayı türü
çıkarmasına yol açacak tür bilgisi eklemediğiniz sürece `secret_number`'ın türü
de budur. Hatanın nedeni, Rust'ın bir dizge ile bir sayı türünü
karşılaştıramamasıdır.

Sonuçta, programın girdi olarak okuduğu `String`'i bir sayı türüne
dönüştürmek istiyoruz; böylece onu gizli sayıyla sayısal olarak
karşılaştırabiliriz. Bunu, `main` fonksiyonunun gövdesine şu satırı ekleyerek
yapıyoruz:

<span class="filename">Dosya adı: src/main.rs</span>

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/no-listing-03-convert-string-to-number/src/main.rs:here}}
```

Eklediğimiz satır şu:

```rust,ignore
let guess: u32 = guess.trim().parse().expect("Please type a number!");
```

`guess` adında bir değişken oluşturuyoruz. Ama durun, programda zaten `guess`
adında bir değişken yok muydu? Var, ama Rust bize `guess`'in önceki değerini
yenisiyle gölgeleme imkânı veriyor. _Gölgeleme_ (shadowing), örneğin
`guess_str` ve `guess` gibi iki ayrı değişken oluşturmak zorunda kalmak yerine
`guess` değişken adını yeniden kullanmamızı sağlar. Bunu
[3. Bölüm][shadowing]<!-- ignore -->'de daha ayrıntılı ele alacağız; şimdilik bu
özelliğin genellikle bir değeri bir türden başka bir türe dönüştürmek
istediğinizde kullanıldığını bilmeniz yeterli.

Bu yeni değişkeni `guess.trim().parse()` ifadesine bağlıyoruz. İfadedeki
`guess`, girdiyi dizge olarak tutan asıl `guess` değişkenini ifade eder. Bir
`String` örneği üzerindeki `trim` metodu, baştaki ve sondaki bütün boşlukları
kaldırır. Dizgeyi yalnızca sayısal veri tutabilen bir `u32`'ye
dönüştürebilmemiz için bunu yapmamız şart. Kullanıcı, `read_line`'ın
işini bitirmesi ve tahminini girmesi için <kbd>enter</kbd> tuşuna basmak
zorundadır; bu da dizgeye bir yeni satır karakteri ekler. Örneğin kullanıcı
<kbd>5</kbd> yazıp <kbd>enter</kbd> tuşuna basarsa `guess` şöyle görünür:
`5\n`. `\n`, “yeni satır”ı temsil eder. (Windows'ta <kbd>enter</kbd> tuşuna
basmak bir satır başı ve bir yeni satır karakteri, yani `\r\n` üretir.) `trim`
metodu `\n` ya da `\r\n`'yi kaldırır ve geriye yalnızca `5` kalır.

[Dizgeler üzerindeki `parse` metodu][parse]<!-- ignore --> bir dizgeyi başka
bir türe dönüştürür. Burada onu bir dizgeyi sayıya dönüştürmek için
kullanıyoruz. `let guess: u32` kullanarak Rust'a tam olarak hangi sayı türünü
istediğimizi söylememiz gerekiyor. `guess`'ten sonraki iki nokta (`:`), Rust'a
değişkenin türünü belirteceğimizi söyler. Rust'ın birkaç yerleşik sayı türü
vardır; burada gördüğünüz `u32`, işaretsiz 32 bitlik bir tam sayıdır. Küçük
pozitif bir sayı için iyi bir varsayılan seçimdir. Diğer sayı türlerini
[3. Bölüm][integers]<!-- ignore -->'de öğreneceksiniz.

Ayrıca bu örnek programdaki `u32` tür belirtimi ve `secret_number` ile yapılan
karşılaştırma, Rust'ın `secret_number`'ın da `u32` olması gerektiğini
çıkaracağı anlamına gelir. Böylece artık karşılaştırma aynı türden iki değer
arasında yapılacak!

`parse` metodu yalnızca mantıksal olarak sayıya dönüştürülebilen karakterlerde
çalışır ve bu yüzden kolayca hataya yol açabilir. Örneğin dizge `A👍%`
içeriyorsa, bunu bir sayıya dönüştürmenin hiçbir yolu yoktur. Başarısız
olabileceği için `parse` metodu da, tıpkı `read_line` metodu gibi bir `Result`
türü döndürür (bunu daha önce [“Olası Hataları `Result` ile
Ele Almak”](#olası-hataları-result-ile-ele-almak)<!-- ignore --> kısmında
konuşmuştuk). Bu `Result`'ı da yine `expect` metodunu kullanarak aynı şekilde
ele alacağız. `parse`, dizgeden bir sayı oluşturamadığı için `Result`'ın `Err`
varyantını döndürürse, `expect` çağrısı oyunu çökertir ve ona verdiğimiz
mesajı yazdırır. `parse` dizgeyi başarıyla sayıya dönüştürebilirse `Result`'ın
`Ok` varyantını döndürür ve `expect`, `Ok` değerinden istediğimiz sayıyı
döndürür.

Şimdi programı çalıştıralım:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/no-listing-03-convert-string-to-number/
touch src/main.rs
cargo run
  76
-->

```console
$ cargo run
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.26s
     Running `target/debug/guessing_game`
Guess the number!
The secret number is: 58
Please input your guess.
  76
You guessed: 76
Too big!
```

Güzel! Tahminin önüne boşluklar eklenmiş olsa da program, kullanıcının 76
tahmin ettiğini yine de anladı. Farklı girdilerle nasıl davrandığını görmek için
programı birkaç kez çalıştırın: Sayıyı doğru tahmin edin, çok büyük bir sayı
tahmin edin ve çok küçük bir sayı tahmin edin.

Oyunun büyük kısmı artık çalışıyor, ama kullanıcı yalnızca bir tahmin
yapabiliyor. Bir döngü ekleyerek bunu değiştirelim!

<!-- Old headings. Do not remove or links may break. -->
<a id="allowing-multiple-guesses-with-looping"></a>

## Döngüyle Birden Fazla Tahmine İzin Vermek

`loop` anahtar kelimesi sonsuz bir döngü oluşturur. Kullanıcılara sayıyı
tahmin etmek için daha fazla şans vermek üzere bir döngü ekleyeceğiz:

<span class="filename">Dosya adı: src/main.rs</span>

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/no-listing-04-looping/src/main.rs:here}}
```

Gördüğünüz gibi, tahmin girdisi isteyen mesajdan itibaren her şeyi bir
döngünün içine taşıdık. Döngünün içindeki satırların her birini dört boşluk
daha içeri girintilediğinizden emin olun ve programı yeniden çalıştırın.
Program artık sonsuza kadar yeni bir tahmin isteyecek; bu da aslında yeni bir
sorun ortaya çıkarıyor. Kullanıcının oyundan çıkabileceği bir yol yok gibi
görünüyor!

Kullanıcı programı her zaman <kbd>ctrl</kbd>-<kbd>C</kbd> klavye kısayoluyla
yarıda kesebilir. Ama [“Tahmini Gizli Sayıyla
Karşılaştırmak”](#tahmini-gizli-sayıyla-karşılaştırmak)<!-- ignore -->
kısmındaki `parse` tartışmasında değindiğimiz gibi, bu doymak bilmez canavardan
kurtulmanın başka bir yolu daha var: Kullanıcı sayı olmayan bir cevap girerse
program çöker. Aşağıda gösterildiği gibi, kullanıcının oyundan çıkabilmesi için
bundan yararlanabiliriz:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/no-listing-04-looping/
touch src/main.rs
cargo run
(too small guess)
(too big guess)
(correct guess)
quit
-->

```console
$ cargo run
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.23s
     Running `target/debug/guessing_game`
Guess the number!
The secret number is: 59
Please input your guess.
45
You guessed: 45
Too small!
Please input your guess.
60
You guessed: 60
Too big!
Please input your guess.
59
You guessed: 59
You win!
Please input your guess.
quit

thread 'main' (6694925) panicked at src/main.rs:28:47:
Please type a number!: ParseIntError { kind: InvalidDigit }
note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace
```

`quit` yazmak oyundan çıkar, ama fark edeceğiniz gibi sayı olmayan başka
herhangi bir girdi de aynı şeyi yapar. Bu, en hafif deyimle ideal değil; oyunun
doğru sayı tahmin edildiğinde de durmasını istiyoruz.

<!-- Old headings. Do not remove or links may break. -->
<a id="quitting-after-a-correct-guess"></a>

### Doğru Tahminden Sonra Oyundan Çıkmak

Bir `break` deyimi ekleyerek oyunu, kullanıcı kazandığında kapanacak şekilde
programlayalım:

<span class="filename">Dosya adı: src/main.rs</span>

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/no-listing-05-quitting/src/main.rs:here}}
```

`You win!` satırından sonra `break` satırını eklemek, kullanıcı gizli sayıyı
doğru tahmin ettiğinde programın döngüden çıkmasını sağlar. Döngü `main`'in son
kısmı olduğu için döngüden çıkmak programdan da çıkmak anlamına gelir.

<!-- Old headings. Do not remove or links may break. -->
<a id="handling-invalid-input"></a>

### Geçersiz Girdiyi Ele Almak

Oyunun davranışını daha da iyileştirmek için, kullanıcı sayı olmayan bir şey
girdiğinde programı çökertmek yerine oyunun bunu yok saymasını sağlayalım;
böylece kullanıcı tahmin etmeye devam edebilir. Bunu, Liste 2-5'te gösterildiği
gibi `guess`'in `String`'den `u32`'ye dönüştürüldüğü satırı değiştirerek
yapabiliriz.

<Listing number="2-5" file-name="src/main.rs" caption="Sayı olmayan bir tahmini programı çökertmek yerine yok sayıp yeni bir tahmin istemek">

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-05/src/main.rs:here}}
```

</Listing>

Hata durumunda çökmek yerine hatayı ele almak için `expect` çağrısından bir
`match` ifadesine geçiyoruz. `parse`'ın bir `Result` türü döndürdüğünü ve
`Result`'ın `Ok` ve `Err` varyantlarına sahip bir enum olduğunu hatırlayın.
Burada, `cmp` metodunun döndürdüğü `Ordering` sonucunda yaptığımız gibi bir
`match` ifadesi kullanıyoruz.

`parse` dizgeyi başarıyla bir sayıya dönüştürebilirse, ortaya çıkan sayıyı
içeren bir `Ok` değeri döndürür. Bu `Ok` değeri ilk kolun deseniyle eşleşir ve
`match` ifadesi, `parse`'ın ürettiği ve `Ok` değerinin içine koyduğu `num`
değerini döndürür. Bu sayı da tam istediğimiz yere, oluşturduğumuz yeni `guess`
değişkenine gider.

`parse` dizgeyi bir sayıya _dönüştüremezse_, hata hakkında daha fazla bilgi
içeren bir `Err` değeri döndürür. `Err` değeri ilk `match` kolundaki `Ok(num)`
deseniyle eşleşmez, ama ikinci koldaki `Err(_)` deseniyle eşleşir. Alt çizgi,
`_`, her şeyi yakalayan bir değerdir; bu örnekte, içlerinde hangi bilgi olursa
olsun bütün `Err` değerleriyle eşleşmek istediğimizi söylüyoruz. Böylece program
ikinci kolun kodunu, yani programa `loop`'un bir sonraki yinelemesine geçip yeni
bir tahmin istemesini söyleyen `continue`'yu çalıştırır. Sonuç olarak program,
`parse`'ın karşılaşabileceği bütün hataları yok sayar!

Artık programdaki her şey beklendiği gibi çalışmalı. Deneyelim:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-05/
cargo run
(too small guess)
(too big guess)
foo
(correct guess)
-->

```console
$ cargo run
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.13s
     Running `target/debug/guessing_game`
Guess the number!
The secret number is: 61
Please input your guess.
10
You guessed: 10
Too small!
Please input your guess.
99
You guessed: 99
Too big!
Please input your guess.
foo
Please input your guess.
61
You guessed: 61
You win!
```

Harika! Küçük bir son dokunuşla tahmin oyununu bitireceğiz. Programın hâlâ gizli
sayıyı yazdırdığını hatırlayın. Bu, test ederken işimize yaradı ama oyunu
mahvediyor. Gizli sayıyı ekrana yazdıran `println!`'i silelim. Liste 2-6 son
kodu gösteriyor.

<Listing number="2-6" file-name="src/main.rs" caption="Tahmin oyununun kodunun tamamı">

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-06/src/main.rs}}
```

</Listing>

Bu noktada tahmin oyununu başarıyla yazdınız. Tebrikler!

<!-- Old headings. Do not remove or links may break. -->
<a id="summary"></a>

## Özet

Bu proje, sizi pek çok yeni Rust kavramıyla uygulamalı olarak tanıştırdı:
`let`, `match`, fonksiyonlar, harici crate'lerin kullanımı ve daha fazlası.
Sonraki birkaç bölümde bu kavramları daha ayrıntılı öğreneceksiniz. 3. Bölüm,
değişkenler, veri türleri ve fonksiyonlar gibi çoğu programlama dilinde bulunan
kavramları ele alıyor ve bunları Rust'ta nasıl kullanacağınızı gösteriyor.
4. Bölüm, Rust'ı diğer dillerden ayıran bir özellik olan sahiplik (ownership)
kavramını inceliyor. 5. Bölüm yapıları (struct) ve metot sözdizimini anlatıyor,
6. Bölüm ise enum'ların nasıl çalıştığını açıklıyor.

[prelude]: https://doc.rust-lang.org/stable/std/prelude/index.html
[variables-and-mutability]: ch03-01-variables-and-mutability.html#variables-and-mutability
[comments]: ch03-04-comments.html
[string]: https://doc.rust-lang.org/stable/std/string/struct.String.html
[iostdin]: https://doc.rust-lang.org/stable/std/io/struct.Stdin.html
[read_line]: https://doc.rust-lang.org/stable/std/io/struct.Stdin.html#method.read_line
[result]: https://doc.rust-lang.org/stable/std/result/enum.Result.html
[enums]: ch06-00-enums.html
[expect]: https://doc.rust-lang.org/stable/std/result/enum.Result.html#method.expect
[recover]: ch09-02-recoverable-errors-with-result.html
[randcrate]: https://crates.io/crates/rand
[semver]: http://semver.org
[cratesio]: https://crates.io/
[doccargo]: https://doc.rust-lang.org/cargo/
[doccratesio]: https://doc.rust-lang.org/cargo/reference/publishing.html
[match]: ch06-02-match.html
[shadowing]: ch03-01-variables-and-mutability.html#shadowing
[parse]: https://doc.rust-lang.org/stable/std/primitive.str.html#method.parse
[integers]: ch03-02-data-types.html#integer-types
