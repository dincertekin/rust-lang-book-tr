<!-- Old headings. Do not remove or links may break. -->
<a id="installation"></a>

## Kurulum

İlk adım Rust'ı kurmak. Rust'ı, Rust sürümlerini ve ilgili araçları yönetmeye
yarayan `rustup` adlı komut satırı aracıyla indireceğiz. İndirme için internet
bağlantısına ihtiyacınız olacak.

> Not: Herhangi bir nedenle `rustup` kullanmak istemiyorsanız, diğer
> seçenekler için [Diğer Rust Kurulum Yöntemleri sayfasına][otherinstall]
> bakabilirsiniz.

Aşağıdaki adımlar Rust derleyicisinin en son kararlı (stable) sürümünü kurar.
Rust'ın kararlılık güvenceleri sayesinde, kitaptaki derlenen tüm örnekler daha
yeni Rust sürümleriyle de derlenmeye devam eder. Rust hata ve uyarı mesajlarını
sık sık iyileştirdiği için çıktılar sürümden sürüme biraz farklı olabilir. Kısacası
bu adımlarla kuracağınız daha yeni her kararlı Rust sürümü, bu kitabın
içeriğiyle beklendiği gibi çalışacaktır.

> <a id="command-line-notation"></a>
>
> ### Komut Satırı Gösterimi
>
> Bu bölümde ve kitabın geri kalanında terminalde kullanılan bazı komutlar
> göstereceğiz. Terminale yazmanız gereken satırların hepsi `$` ile başlar. `$`
> karakterini yazmanız gerekmez; bu, her komutun başlangıcını göstermek için
> kullanılan komut satırı istemidir. `$` ile başlamayan satırlar genellikle bir
> önceki komutun çıktısını gösterir. Ayrıca PowerShell'e özgü örneklerde `$`
> yerine `>` kullanılır.

<!-- Old headings. Do not remove or links may break. -->
<a id="installing-rustup-on-linux-or-macos"></a>

### Linux veya macOS'ta `rustup` Kurulumu

Linux veya macOS kullanıyorsanız bir terminal açın ve şu komutu girin:

```console
$ curl --proto '=https' --tlsv1.2 https://sh.rustup.rs -sSf | sh
```

Bu komut bir betik indirir ve Rust'ın en son kararlı sürümünü kuran `rustup`
aracının kurulumunu başlatır. Sizden parolanız istenebilir. Kurulum başarılı
olursa şu satır görünür:

```text
Rust is installed now. Great!
```

Ayrıca bir _bağlayıcıya (linker)_ da ihtiyacınız olacak. Bağlayıcı, Rust'ın
derlenmiş çıktıları tek bir dosyada birleştirmek için kullandığı programdır.
Büyük ihtimalle sisteminizde zaten bir tane vardır. Bağlayıcı hataları
alırsanız, genellikle bir bağlayıcıyla birlikte gelen bir C derleyicisi
kurmalısınız. C derleyicisi başka bir açıdan da işe yarar: Yaygın bazı Rust
paketleri C koduna dayanır ve bir C derleyicisine ihtiyaç duyar.

macOS'ta bir C derleyicisini şu komutla edinebilirsiniz:

```console
$ xcode-select --install
```

Linux kullanıcıları genellikle dağıtımlarının belgelerine göre GCC veya Clang
kurmalıdır. Örneğin Ubuntu kullanıyorsanız `build-essential` paketini
kurabilirsiniz.

<!-- Old headings. Do not remove or links may break. -->
<a id="installing-rustup-on-windows"></a>

### Windows'ta `rustup` Kurulumu

Windows'ta [https://www.rust-lang.org/tools/install][install]<!-- ignore
--> adresine gidin ve Rust kurulum talimatlarını izleyin. Kurulumun bir
aşamasında sizden Visual Studio'yu kurmanız istenecek. Visual Studio, programları
derlemek için gereken bağlayıcıyı ve yerel kütüphaneleri sağlar. Bu adımda daha
fazla yardıma ihtiyacınız olursa
[https://rust-lang.github.io/rustup/installation/windows-msvc.html][msvc]<!--
ignore --> sayfasına bakın.

Kitabın geri kalanında hem _cmd.exe_'de hem de PowerShell'de çalışan komutlar
kullanılıyor. Aralarında bir fark olduğunda hangisini kullanmanız gerektiğini
açıklayacağız.

<!-- Old headings. Do not remove or links may break. -->
<a id="troubleshooting"></a>

### Sorun Giderme

Rust'ın doğru kurulup kurulmadığını kontrol etmek için bir kabuk (shell) açın ve
şu satırı girin:

```console
$ rustc --version
```

Yayımlanmış en son kararlı sürümün sürüm numarasını, commit hash'ini ve commit
tarihini şu biçimde görmelisiniz:

```text
rustc x.y.z (abcabcabc yyyy-mm-dd)
```

Bu bilgiyi görüyorsanız Rust'ı başarıyla kurdunuz demektir! Göremiyorsanız,
Rust'ın `%PATH%` sistem değişkeninde olup olmadığını aşağıdaki gibi kontrol
edin.

Windows CMD'de şunu kullanın:

```console
> echo %PATH%
```

PowerShell'de şunu kullanın:

```powershell
> echo $env:Path
```

Linux ve macOS'ta şunu kullanın:

```console
$ echo $PATH
```

Her şey doğru görünüyor ama Rust hâlâ çalışmıyorsa yardım alabileceğiniz pek
çok yer var. Diğer Rustacean'larla (kendimize taktığımız şirin bir lakap)
nasıl iletişime geçebileceğinizi [topluluk sayfasında][community]
bulabilirsiniz.

<!-- Old headings. Do not remove or links may break. -->
<a id="updating-and-uninstalling"></a>

### Güncelleme ve Kaldırma

Rust'ı `rustup` ile kurduktan sonra yeni çıkan bir sürüme geçmek çok kolay.
Kabuğunuzda şu güncelleme betiğini çalıştırın:

```console
$ rustup update
```

Rust'ı ve `rustup`'ı kaldırmak için kabuğunuzda şu kaldırma betiğini
çalıştırın:

```console
$ rustup self uninstall
```

<!-- Old headings. Do not remove or links may break. -->
<a id="local-documentation"></a>
<a id="reading-the-local-documentation"></a>

### Yerel Belgeleri Okumak

Rust kurulumu, belgelerin yerel bir kopyasını da içerir; böylece onları
çevrimdışıyken de okuyabilirsiniz. Yerel belgeleri tarayıcınızda açmak için
`rustup doc` komutunu çalıştırın.

Standart kütüphanedeki bir tür veya fonksiyonun ne işe yaradığından ya da nasıl
kullanıldığından emin olmadığınız her durumda, ne olduğunu öğrenmek için
uygulama programlama arayüzü (API) belgelerine bakın!

<!-- Old headings. Do not remove or links may break. -->
<a id="text-editors-and-integrated-development-environments"></a>
<a id="using-text-editors-and-ides"></a>

### Metin Düzenleyiciler ve IDE'ler

Bu kitap, Rust kodu yazarken hangi araçları kullandığınız konusunda hiçbir
varsayımda bulunmuyor. Hemen her metin düzenleyici işinizi görür! Yine de pek
çok metin düzenleyici ve tümleşik geliştirme ortamı (IDE) Rust'ı yerleşik olarak
destekler. Pek çok düzenleyici ve IDE'nin oldukça güncel bir listesini Rust web
sitesindeki [araçlar sayfasında][tools] her zaman bulabilirsiniz.

<!-- Old headings. Do not remove or links may break. -->
<a id="working-offline-with-this-book"></a>

### Bu Kitapla Çevrimdışı Çalışmak

Bazı örneklerde standart kütüphanenin dışındaki Rust paketlerini kullanacağız.
Bu örnekleri uygulamak için ya internet bağlantınız olmalı ya da bu bağımlılıkları
önceden indirmiş olmalısınız. Bağımlılıkları önceden indirmek için aşağıdaki
komutları çalıştırabilirsiniz. (`cargo`'nun ne olduğunu ve bu komutların her
birinin ne yaptığını ileride ayrıntılı olarak açıklayacağız.)

<!-- When updating the version of `rand` used, also update the version of
`rand` used in these files so they all match:

* ch02-00-guessing-game-tutorial.md
* ch07-04-bringing-paths-into-scope-with-the-use-keyword.md
* ch14-03-cargo-workspaces.md
-->

```console
$ cargo new get-dependencies
$ cd get-dependencies
$ cargo add rand@0.10.1 trpl@0.2.0
```

Bu komutlar, söz konusu paketleri önbelleğe indirir; böylece onları daha sonra
indirmeniz gerekmez. Komutları bir kez çalıştırdıktan sonra
`get-dependencies` klasörünü saklamanıza gerek yok. Bu komutları
çalıştırdıysanız, kitabın geri kalanındaki tüm `cargo` komutlarıyla `--offline`
seçeneğini kullanabilirsiniz; böylece Cargo ağa bağlanmaya çalışmak yerine
önbellekteki sürümleri kullanır.

[otherinstall]: https://forge.rust-lang.org/infra/other-installation-methods.html
[install]: https://www.rust-lang.org/tools/install
[msvc]: https://rust-lang.github.io/rustup/installation/windows-msvc.html
[community]: https://www.rust-lang.org/community
[tools]: https://www.rust-lang.org/tools
