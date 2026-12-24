# 3. İki bilgisayar

İkinci bilgisayar iki şey kazandırır: ağır işler yan yana koşar ve inceleme, yazandan ayrı bir makinede yapılır. Bedeli eşitlemedir. Bu bölümde makineler `PC-A` (ana) ve `PC-B` (yardımcı) diye geçer. Kurulum adımları: [bölüm 13](13-two-computer-setup.md).

## İş bölümü

| | PC-A | PC-B |
|---|---|---|
| Karar | Ana organizatör | Yerel organizatör; yalnız yerel kararlar |
| Ana dal | **Yalnız burada birleştirilir** | Birleştirmez; dal teslim eder |
| Son denetim, paketleme, hız ölçümü | Evet | Yalnız ön koşu |
| Bağımsız inceleme | PC-B'den gelen dallar | PC-A'dan gelen dallar |
| Uzun tarama, araştırma, taslak | | Evet |

Bir işin sahibi tek makinedir. El değiştirecekse kutuya yazılır; iki makine aynı işi habersiz yapmaz. Hız ölçümleri hep aynı makinede alınır, çünkü iki makinenin sayıları karşılaştırılamaz.

## Dosya eşitleme

Araç: [Syncthing](https://syncthing.net). Dosyaları iki bilgisayar arasında doğrudan eşitler.

| Klasör | Eşitlenir mi | Neden |
|---|---|---|
| Plan klasörü (durum, kararlar, kutular, raporlar) | Evet, iki yönlü | İki tarafın ortak belleği |
| Teslim klasörü `outgoing-<makine>/` | Evet, **yalnız gönder** | Teslim edilen dosya karşı tarafta değişmesin |
| Beceriler ve ajan tanımları | Evet, tek yönlü | Tek kaynak; öteki taraf kopya |
| Kod deposu ve `.git` klasörü | **Hayır** | Yarım eşitlenen depo bozulur; kod `git` ile taşınır |
| Çalışma ağaçları, bağımlılıklar, derleme çıktısı | Hayır | Çok dosya, yeniden üretilebilir |
| Kilit klasörü | Hayır | Her makinenin yükü kendisine ait |
| Anahtarlar, oturum ve kimlik dosyaları, `.env*` | **Hayır** | Eşitleme gizli bilgiyi çoğaltır |
| Büyük ham veri | Hayır | Gerektiğinde özetiyle elden taşınır |

"Yalnız gönder", Syncthing'de klasör türüdür (Send Only). Karşı taraf da "yalnız al" (Receive Only) yapılırsa orada yapılan değişiklik geri yayılmaz.

Kurallar:

- **Kutu makine başınadır.** `INBOX-PC-A.md` dosyasına yalnız PC-A, `INBOX-PC-B.md` dosyasına yalnız PC-B yazar. Tek dosyaya iki makine aynı anda yazarsa çakışma kopyası oluşur ve satır kaybolur.
- Adında `sync-conflict` geçen dosya düzenli aranır. Çıkarsa iki kopya elle birleştirilir, sonra neden bulunur.
- Dışarıda bırakma listesi (`.stignore`) eşitlenmez; iki makinede ayrı ayrı kurulur.
- Eşitleme yedek değildir. Bir tarafta silinen dosya öteki tarafta da silinir.
- Gelen dosya tam inmeden kullanılmaz. Önce özeti karşılaştırılır.
- Kurulumdan sonra iki yön de tek satırla sınanır: PC-A yazar, PC-B `OKUDUM` der; sonra tersi.

## Kod teslimi: dal, paket dosyası, özet

PC-B ana dala dokunmaz. Dalını tek dosyalık [git bundle](https://git-scm.com/docs/git-bundle) olarak verir.

Önce dal commit edilmiş olmalı; paket dosyası commit edilmemiş değişikliği taşımaz. PC-B'de (Git Bash):

```bash
git rev-parse <dal>
git bundle create <teslim>/<iş>.bundle <taban>..<dal>
git bundle verify <teslim>/<iş>.bundle
cd <teslim> && sha256sum <iş>.bundle > <iş>.bundle.sha256
```

Sonra kutuya: `DAL YAZILDI · <dal> @ <uç> · taban <taban> · <dosya> · SHA-256 <özet> · koşmadı: <liste>`.

PC-A'da (Git Bash):

```bash
cd <teslim> && sha256sum -c <iş>.bundle.sha256
cd <depo> && git bundle verify <teslim>/<iş>.bundle
git fetch <teslim>/<iş>.bundle <dal>:refs/heads/incoming/<iş>
git rev-parse incoming/<iş>
```

- Paket dosyası yalnız `<taban>` sonrası commit'leri taşır. Alan tarafta taban yoksa `verify` bunu söyler; önce tabanı taşıyan paket istenir.
- Son komutun çıktısı kutudaki uçla aynı olmalıdır.
- PC-A birleştirince yeni birleşim ucunu aynı yolla geri verir ve kutuya "YENİ TABAN" yazar. Yeni dal oradan açılır; süren dal, gerekmedikçe yeni uca taşınmaz (rebase edilmez).

İki tarafın güvendiği özel bir uzak depo varsa bu adım yerine `git push` kullanılabilir. Uzak depoya gönderme kararı kullanıcınındır.

## Tek klavye ve fare

Araç: [Deskflow](https://github.com/deskflow/deskflow). Bir bilgisayarın klavye ve faresi, ekran kenarından geçince ötekini de yönetir.

- Klavye ve farenin takılı olduğu makine sunucu, öteki istemcidir.
- İki makine aynı güvenilen yerel ağda olur, bağlantı şifrelemesi açık kalır.
- Pano paylaşımına boyut sınırı koy. Bizde yazı kopyalamak sorunsuzdu; büyük ekran görüntüsü kopyalanınca bağlantı bozuluyordu ve en olası neden sınırsız panoydu.
- Panodan parola ve anahtar geçirme.
- **Sınır:** Windows'un yönetici onayı ekranı ve kilit ekranı ayrı, korumalı bir masaüstünde açılır. Paylaşılan fare ve klavye oraya ulaşmayabilir. İkinci makinenin yanında kablolu bir klavye bulundur.

> Onay ekranını korumalı masaüstünden çıkaran ya da istemciyi yönetici haklarıyla çalıştıran ayarlar vardır. İkisi de korumayı düşürür: sahte bir onay penceresi gerçeğinden ayrılamaz olur. Burada önerilmez. Yapmak kullanıcının kendi kararıdır; yapılacaksa eski değer not edilir. Güvenlik duvarını kapatmak da çözüm değildir.

## Nöbetçi

İkinci makine sessizce kopabilir. Küçük bir nöbetçi betiği iki işe yarar:

- Eşitleme ve klavye paylaşımı çalışıyor mu diye bakar. Sürecin var olması yetmez; **bağlı** olup olmadığına bakılır.
- Plan klasörüne düzenli bir "yaşıyorum" satırı yazar: ölçülen saat, bağlantı durumu, boş disk.

İkinci işi [health-check.py](../../templates/health-check.py) yapar. Öteki makine bu dosyanın saatine bakar. Saat eskiyse sorun önce orada aranır. Nöbetçiyi kullanıcı kurar; sohbet, haberi olmadan açılışta çalışan program eklemez.

## Disk ve yedek

- Aynı diskin iki bölümü iki yedek sayılmaz. Disk bozulursa ikisi birden gider.
- Ana yedek öteki makinenin diskinde ya da harici diskte durur ve özetle doğrulanır.
- Çalışma ağaçları hızla yer kaplar. Boş yer için bir alt sınır koy; altına inince silmeden önce liste çıkar ve kullanıcıya sor.

## Çalıştığını nasıl anlarsın

- PC-B'yi bir saat kapat. PC-A'da iş durmuyorsa ve PC-B açılınca kutudan nerede kaldığını buluyorsa düzen sağlamdır.
- PC-B'den gelen paket dosyasını temiz bir kopyada aç. Uç, kutudaki kimlikle aynı çıkmalıdır.
