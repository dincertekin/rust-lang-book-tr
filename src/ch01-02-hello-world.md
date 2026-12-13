<!-- Old headings. Do not remove or links may break. -->
<a id="hello-world"></a>

## Merhaba, Dünya!

Rust'ı kurduğunuza göre ilk Rust programınızı yazmanın zamanı geldi. Yeni bir
dil öğrenirken ekrana `Hello, world!` yazdıran küçük bir program yazmak bir
gelenektir; biz de burada aynısını yapacağız!

> Not: Bu kitap, komut satırını temel düzeyde bildiğinizi varsayıyor. Rust, kodu
> nasıl düzenlediğiniz, hangi araçları kullandığınız ya da kodunuzu nerede
> tuttuğunuz konusunda özel bir şey talep etmez. Bu yüzden komut satırı yerine
> bir IDE kullanmayı tercih ediyorsanız, sevdiğiniz IDE'yi rahatlıkla
> kullanabilirsiniz. Artık pek çok IDE Rust'ı belli ölçüde destekliyor; ayrıntılar
> için IDE'nizin belgelerine bakın. Rust ekibi, `rust-analyzer` aracılığıyla
> güçlü bir IDE desteği sağlamaya odaklanıyor. Daha fazla bilgi için
> [Ek D][devtools]<!-- ignore -->'ye bakın.

<!-- Old headings. Do not remove or links may break. -->
<a id="creating-a-project-directory"></a>
<a id="project-directory-setup"></a>

### Proje Dizinini Hazırlamak

İşe Rust kodunuzu saklayacağınız bir dizin oluşturarak başlayacaksınız. Kodunuzun
nerede durduğu Rust için önemli değil, ama bu kitaptaki alıştırmalar ve projeler
için ev dizininizde bir _projects_ dizini oluşturmanızı ve bütün projelerinizi
orada tutmanızı öneriyoruz.

Bir terminal açın ve bir _projects_ dizini ile onun içinde “Hello, world!”
projesi için bir dizin oluşturmak üzere şu komutları girin.

Linux, macOS ve Windows'taki PowerShell için şunu girin:

```console
$ mkdir ~/projects
$ cd ~/projects
$ mkdir hello_world
$ cd hello_world
```

Windows CMD için şunu girin:

```cmd
> mkdir "%USERPROFILE%\projects"
> cd /d "%USERPROFILE%\projects"
> mkdir hello_world
> cd hello_world
```

<!-- Old headings. Do not remove or links may break. -->
<a id="writing-and-running-a-rust-program"></a>
<a id="rust-program-basics"></a>

### Bir Rust Programının Temelleri

Ardından yeni bir kaynak dosyası oluşturun ve adını _main.rs_ koyun. Rust
dosyaları her zaman _.rs_ uzantısıyla biter. Dosya adında birden fazla kelime
kullanıyorsanız, kelimeleri alt çizgiyle ayırmak bir gelenektir. Örneğin
_helloworld.rs_ yerine _hello_world.rs_ kullanın.

Şimdi az önce oluşturduğunuz _main.rs_ dosyasını açın ve Liste 1-1'deki kodu
girin.

<Listing number="1-1" file-name="main.rs" caption="`Hello, world!` yazdıran bir program">

```rust
fn main() {
    println!("Hello, world!");
}
```

</Listing>

Dosyayı kaydedin ve _~/projects/hello_world_ dizinindeki terminal pencerenize
dönün. Linux veya macOS'ta dosyayı derleyip çalıştırmak için şu komutları girin:

```console
$ rustc main.rs
$ ./main
Hello, world!
```

Windows'ta `./main` yerine `.\main` komutunu girin:

```powershell
> rustc main.rs
> .\main
Hello, world!
```

İşletim sisteminiz ne olursa olsun, terminale `Hello, world!` metni yazdırılmalı.
Bu çıktıyı görmüyorsanız, yardım almanın yollarını görmek için Kurulum
bölümündeki [“Sorun Giderme”][troubleshooting]<!-- ignore --> kısmına dönün.

`Hello, world!` yazdırıldıysa tebrikler! Resmî olarak bir Rust programı yazdınız.
Bu da sizi bir Rust programcısı yapar. Aramıza hoş geldiniz!

<!-- Old headings. Do not remove or links may break. -->

<a id="anatomy-of-a-rust-program"></a>
<a id="the-anatomy-of-a-rust-program"></a>

### Bir Rust Programının Anatomisi

Bu “Hello, world!” programını ayrıntılı olarak inceleyelim. Bulmacanın ilk
parçası şu:

```rust
fn main() {

}
```

Bu satırlar `main` adında bir fonksiyon tanımlar. `main` fonksiyonu özeldir:
Çalıştırılabilir her Rust programında ilk çalışan kod her zaman odur. Buradaki
ilk satır, parametre almayan ve hiçbir şey döndürmeyen `main` adında bir
fonksiyon bildirir. Parametreler olsaydı parantezlerin (`()`) içine yazılırdı.

Fonksiyonun gövdesi `{}` içine alınır. Rust, bütün fonksiyon gövdelerinin süslü
parantezlerle çevrelenmesini ister. Açılış süslü parantezini fonksiyon
bildirimiyle aynı satıra, araya bir boşluk bırakarak yazmak iyi bir kod stilidir.

> Not: Rust projelerinizde standart bir stile bağlı kalmak istiyorsanız, kodunuzu
> belirli bir stilde biçimlendirmek için `rustfmt` adlı otomatik biçimlendirme
> aracını kullanabilirsiniz (`rustfmt` hakkında daha fazlası
> [Ek D][devtools]<!-- ignore -->'de). Rust ekibi bu aracı, tıpkı `rustc` gibi
> standart Rust dağıtımına dahil etti; yani bilgisayarınızda zaten kurulu
> olmalı!

`main` fonksiyonunun gövdesinde şu kod var:

```rust
println!("Hello, world!");
```

Bu küçük programdaki bütün işi bu satır yapar: Ekrana metin yazdırır. Burada
dikkat edilmesi gereken üç önemli ayrıntı var.

Birincisi, `println!` bir Rust makrosunu çağırır. Bunun yerine bir fonksiyon
çağırsaydı, `println` olarak (`!` olmadan) yazılırdı. Rust makroları, Rust
sözdizimini genişletmek için kod üreten kod yazmanın bir yoludur; onları
[20. Bölüm][ch20-macros]<!-- ignore -->'de daha ayrıntılı ele alacağız. Şimdilik
bilmeniz gereken tek şey şu: `!` kullanmak, normal bir fonksiyon yerine bir makro
çağırdığınız anlamına gelir ve makrolar her zaman fonksiyonlarla aynı kurallara
uymaz.

İkincisi, `"Hello, world!"` dizgesini (string) görüyorsunuz. Bu dizgeyi
`println!`'e argüman olarak veriyoruz ve dizge ekrana yazdırılıyor.

Üçüncüsü, satırı bir noktalı virgülle (`;`) bitiriyoruz. Bu, ifadenin bittiğini
ve sıradakinin başlamaya hazır olduğunu gösterir. Rust kodu satırlarının çoğu
noktalı virgülle biter.

<!-- Old headings. Do not remove or links may break. -->
<a id="compiling-and-running-are-separate-steps"></a>
<a id="compilation-and-execution"></a>

### Derleme ve Çalıştırma

Yeni oluşturduğunuz bir programı az önce çalıştırdınız; şimdi bu sürecin her
adımını inceleyelim.

Bir Rust programını çalıştırmadan önce onu Rust derleyicisiyle derlemeniz
gerekir. Bunun için `rustc` komutunu girip ona kaynak dosyanızın adını
verirsiniz:

```console
$ rustc main.rs
```

C veya C++ geçmişiniz varsa bunun `gcc` veya `clang`'e benzediğini fark
edeceksiniz. Derleme başarılı olduktan sonra Rust, ikili (binary) bir
çalıştırılabilir dosya üretir.

Linux, macOS ve Windows'taki PowerShell'de, kabuğunuza `ls` komutunu girerek
çalıştırılabilir dosyayı görebilirsiniz:

```console
$ ls
main  main.rs
```

Linux ve macOS'ta iki dosya göreceksiniz. Windows'ta PowerShell ile, CMD
kullandığınızda göreceğiniz üç dosyanın aynısını görürsünüz. Windows'ta CMD ile
şunu girersiniz:

```cmd
> dir /B %= /B seçeneği yalnızca dosya adlarının gösterilmesini sağlar =%
main.exe
main.pdb
main.rs
```

Burada _.rs_ uzantılı kaynak kod dosyasını, çalıştırılabilir dosyayı
(Windows'ta _main.exe_, diğer bütün platformlarda _main_) ve Windows
kullanıyorsanız hata ayıklama bilgilerini içeren _.pdb_ uzantılı bir dosyayı
görürsünüz. Buradan sonra _main_ veya _main.exe_ dosyasını şöyle
çalıştırırsınız:

```console
$ ./main # Windows'ta .\main
```

_main.rs_ dosyanız “Hello, world!” programınızsa, bu satır terminalinize
`Hello, world!` yazdırır.

Ruby, Python veya JavaScript gibi dinamik bir dile daha aşinaysanız, bir
programı derlemeyi ve çalıştırmayı ayrı adımlar olarak yapmaya alışkın
olmayabilirsiniz. Rust _önceden derlenen (ahead-of-time compiled)_ bir dildir;
yani bir programı derleyip çalıştırılabilir dosyayı başka birine verebilirsiniz
ve o kişi Rust kurulu olmasa bile programı çalıştırabilir. Birine _.rb_, _.py_
veya _.js_ dosyası verirseniz, o kişinin sırasıyla Ruby, Python veya JavaScript
çalıştırma ortamının kurulu olması gerekir. Öte yandan bu dillerde programınızı
derleyip çalıştırmak için tek bir komut yeterlidir. Dil tasarımında her şey bir
ödünleşimdir.

Basit programlar için yalnızca `rustc` ile derlemek yeterlidir, ama projeniz
büyüdükçe bütün seçenekleri yönetmek ve kodunuzu kolayca paylaşmak
isteyeceksiniz. Sırada, gerçek dünya Rust programları yazmanıza yardım edecek
olan Cargo aracını tanıtacağız.

[troubleshooting]: ch01-01-installation.html#sorun-giderme
[devtools]: appendix-04-useful-development-tools.html
[ch20-macros]: ch20-05-macros.html
