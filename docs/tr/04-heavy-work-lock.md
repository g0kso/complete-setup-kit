# 4. Ağır iş kilidi ve kapı

Birkaç sohbet aynı makinede test koşunca iki şey bozulur. Zaman sınırı olan testler yük yüzünden kırmızı olur. Hız ölçümleri de yanlış çıkar ve bunu kimse fark etmez. Kilit bu iki sorunu önler.

## İki tür iş

| Tür | Örnek | Kural |
|---|---|---|
| **Ağır** | Bütün testler, uçtan uca testler, derleme, paketleme, hız ölçümü, büyük veri işleme | Aynı anda tek iş; kilit ister |
| **Hafif** | Tek dosyanın testi, tek paketin tip denetimi, kısa arama, `git` komutu | Kilit istemez ama kapıdan geçer |

Bir işin hafif olduğuna işi yapan sohbet karar vermez. Ölçü basittir: **bir saniyeden uzun sürebilecek her komut kapıdan geçer.** Döküm tarayan betik, dosya kopyası ve çalışma ağacı açma da buna girer. Dosya okuma ve yazı işi serbesttir.

## Kilit

Kilit bir klasörün **varlığıdır**. Klasör açmak bölünmez bir işlemdir; iki sohbet aynı anda denerse yalnız biri başarır. Aşağıdaki kapı betiği kilidi kendi yanındaki `heavy-lock` klasöründe arar; `<kilit-klasörü>` = `<kilit-kökü>/heavy-lock`. Başka yer seçersen `GATE_LOCK_DIR` ortam değişkenine yaz.

Alma (Git Bash):

```bash
mkdir "<kilit-klasörü>" && printf '%s\n' '<ad> | <iş> | <QUIET ya da LOAD> | <başlangıç> | <en geç bitiş>' > "<kilit-klasörü>/owner.txt"
```

Bırakma:

```bash
rm -f "<kilit-kökü>/queue/<kendi-sıra-dosyan>"
python -I "<kilit-kökü>/gate.py" heavy "<ad>" && rm "<kilit-klasörü>/owner.txt" && rmdir "<kilit-klasörü>"
```

- `mkdir` "zaten var" derse kilit başkasındadır. Başka hata verirse (örneğin kilit kökü yok) kurulum yanlıştır.
- `mkdir -p` kullanılmaz: klasör varken de başarılı döner.
- Bırakma, kapıdan `heavy` ile geçer; böylece kilidi alamamış bir betiğin temizlik adımı başkasının kilidini kaldırmaz.
- Kilit klasörün kaldırılmasıyla bırakılır. İçine "serbest" yazmak bırakmak değildir.
- `rmdir` boş olmayan klasörü silmez; bu istenen davranıştır. İçinde tanımadığın dosya varsa dokunma, organizatöre yaz.
- Koşu yarıda kesilirse kilide ayrıca bakılır. Unutulan kilit herkesi bekletir.
- Başkasının kilidi kaldırılmaz. Sahibinin süreci ölmüş görünüyorsa kanıtıyla organizatöre yazılır.
- Kilit yolu kod deposunun ve eşitlenen klasörlerin dışındadır; her makinenin kilidi ayrıdır.

## Kilit satırı

`owner.txt` tek satırdır, alanları `|` ile ayrılır ([şablon](../../templates/tr/lock-line.md)). Üçüncü alan ötekilere ne yapacaklarını söyler:

- `QUIET`: ölçüm var. Kilidin sahibi dışında kimse hafif iş de başlatmaz.
- `LOAD`: ağır iş var ama ölçüm yok. Hafif iş sürebilir.

Bu alanı sabit sözcük yap. Biz uzun süre serbest metinde "ölçüm", "hız", "sessiz" gibi sözcükler aradık; yeni bir yazılış her seferinde gözden kaçtı.

## Sıra

Kilit doluysa bekleyenler `<kilit-kökü>/queue/` klasörüne boş bir dosya bırakır: `<unix-saniye>-<ad>`. En küçük sayı başa geçer.

- Kilidi yalnız sıranın başındaki alır.
- Kilit bırakılırken önce kendi sıra dosyan, sonra kilit kaldırılır.
- Öncelik yalnız organizatörün sözüyle ve yalnız o koşu için verilir. Öncelikli işin yeniden koşusu sıranın sonuna girer; yoksa bir iş ötekileri saatlerce bekletir.
- Bir tutuşun üst sınırı vardır (başlangıç: 15 dakika). Uzun iş parçalara bölünür, her parçadan sonra kilit bırakılır.
- İki kilit birden isteyen iş yazma. Ters sırayla alan iki iş birbirini sonsuza dek bekler. İkisi de gerekiyorsa herkes aynı sırayla alır.

## Ortak kapı betiği

Her sohbet kilidi kendi yöntemiyle okursa her biri başka hata yapar: satırı kesik okur, büyük harfi kaçırır, hatayı "açık" sayar. Bu yüzden tek bir betik vardır ve herkes onu çağırır. Hazır, küçük bir örnek: [templates/gate.py](../../templates/gate.py).

```bash
python -I "<kilit-kökü>/gate.py" light <ad>    # hafif iş başlayabilir mi
python -I "<kilit-kökü>/gate.py" heavy <ad>    # kilit gerçekten bende mi
```

Çıktı tek satırdır: `OPEN` ya da `CLOSED: <neden>`. Çıkış kodu 0 açık, 1 kapalı.

Betiğin üç ilkesi:

1. **Yalnız okur.** Kilide ve sıraya dokunmaz.
2. **Emin değilse kapalı der.** Boş dosya, okunamayan satır, tanınmayan sözcük, bulunamayan kilit kökü: hepsi kapalı.
3. **Bir andır.** Uzun betik her parçadan önce kapıyı yeniden çağırır; kapandıysa durur.

Kullanım, komutun kendisine bağlıdır. Git Bash:

```bash
python -I "<kilit-kökü>/gate.py" light <ad> && <komut>
```

PowerShell (5.1'de `&&` yoktur):

```powershell
python -I "<kilit-kökü>/gate.py" light <ad>; if ($LASTEXITCODE -eq 0) { <komut> }
```

## Ölçüm sırasında sessizlik

- Ölçen sohbet kilidi `QUIET` ile alır, ölçümden önce makinenin yükünü kendisi okur ve sonuca yazar.
- Ölçüm sürerken satır değişmez, kilit başkasına geçmez.
- Kapıyı atlayan sohbet bunu kutuya `BEYAN` ile yazar. Ölçen, o aralıktaki sayıyı atar. Beyan cezalandırılmaz; gizlenen ihlal yanlış sayıdan pahalıdır.
- Karşılaştırılan iki koşu aynı koşulda alınır. Birinin aralığına başka iş girdiyse fark kanıt değildir.

## Kapalıyken ne yapılır

- Yazı, okuma, brif, plan, kod yazma sürer.
- Kilit sıkı döngüyle yoklanmaz. Sıraya girilir ya da kapının açılmasını bekleyen tek bir arka plan komutu bırakılır.
- Neyi beklediğin tek satırla yazılır. Sırada olmayan iş sessizce beklemez.

## Komutları kısa tutmak

- Birbirinden bağımsız test parçalarını aynı anda, makinenin kaldıracağı kadar yan yana koş.
- Önce dar küme, sonra tam küme. Dar küme kırmızıysa tam koşu boşa gider.
- Uzun koşu arka planda, kendi çıkış koduyla biter. Betiğin sonuna eklenen bir `echo`, gerçek çıkış kodunu örter.

## Çalıştığını nasıl anlarsın

- `QUIET` yazan bir deneme kilidi koy. Hafif bir betik başlamamalıdır.
- Uzun betik koşarken satırı `QUIET` yap. Bir sonraki parçada durmalıdır.
- `owner.txt` dosyasını boşalt. Kapı `CLOSED` demelidir.
