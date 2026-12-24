# 2. Haberleşme

Sohbetler birbirinin konuşmasını görmez. Uygulamanın sohbetler arası iletisi hızlıdır, ama iz bırakmaz ve öteki bilgisayara ulaşmaz. Bu yüzden esas kanal dosyadır; ileti yalnız "dosyaya bak" demek içindir.

## Dosyalar

| Dosya | Ne yazar | Kim yazar | Nasıl |
|---|---|---|---|
| `INBOX-<makine>.md` | Haber, teslim, soru | O makinedeki bütün sohbetler | Yalnız sona tek satır |
| `DECISIONS.md` | Numaralı kararlar | Yalnız ana organizatör | Yalnız ekleme |
| `STATUS.md` | Şu an neredeyiz | Yalnız ana organizatör | Üst blok yenilenir |
| `PLAN.md` | Bütün işler, sırası, değişiklik günlüğü | Yalnız ana organizatör | Satır güncellenir |
| `LOG.md` | Tarihli iş günlüğü | Yalnız ana organizatör | Yalnız ekleme |
| `SKILL-MAP.md` | Beceri haritası | Yalnız ana organizatör | Satır güncellenir |
| `briefs/<iş>.md` | İş brifi | Brifi veren organizatör | İş başına bir dosya |
| `USER-WORDS.md` | Kullanıcının sözleri, aynen | Takip sohbeti; yoksa ana organizatör | Yalnız ekleme |
| `reports/<iş>/` | Uzun rapor, tablo, hüküm | Raporu iş sohbeti, hükmü bağımsız göz | Her dosyanın tek yazarı |
| `HANDOVER-<konu>.md` | Devir notu | Devreden sohbet | Bir kez |

Her dosyanın yazma hakkı bellidir. Tek yazarlı dosyaya başkası yazmaz; önerisini kutuya yazar. Yerel organizatörün durumu ayrı dosyadadır: `STATUS-<makine>.md`.

Kutunun adındaki makine, **yazan** makinedir. Herkes kendi makinesinin kutusuna yazar, bütün kutuları okur.

## Gelen kutusu satırı

Biçim:

```
- <gün saat> · <kimden> → <kime> · <TÜR> · <sonuç, dosya yolu>
```

| Tür | Ne zaman |
|---|---|
| BAŞLADI | İş alındı, brif okundu |
| HAZIR | Teslim var (kod dışı) |
| DAL YAZILDI | Kod teslimi: dal, uç, taban, koşulmayan testler |
| İNCELEME | Bağımsız gözün hükmü |
| YENİ TABAN | Birleşim ucu ilerledi; yeni dallar buradan açılır |
| KARAR GEREK | Karar bekleniyor; öneri satırın içinde |
| KARAR (kabule bağlı) | Yerel ve geri alınabilir karar verildi, itiraz edilebilir |
| BİLGİ | Başkasının işini etkileyen haber |
| DÜZELTME | Önceki bir satır yanlıştı; hangisi olduğu yazar |
| DAL ALINDI | Dal ana dala girdi; koşmayan testler adıyla yazılır |
| ATLANDI | Kırmızı çizgiye takılan iş atlandı; nedeni yazılı |
| BEYAN | Sohbet bir kuralı bozduğunu kendisi bildiriyor |
| OKUDUM | Gelen satır alındı, ne yapılacağı yazılı |

Kurallar:

1. **Yalnız sona ekle.** Eski satır değişmez, silinmez. Yanlışsa yeni bir DÜZELTME satırı yazılır.
2. **Tek satır.** Ayrıntı rapor dosyasına gider, satırda yolu durur. Uzayan satır okunmaz.
3. **Saat ölçülür.** Satırdan hemen önce sistem saati okunur. Ölçülmediyse "saat ölçülmedi" yazılır. Uzun turda sohbetin saat tahmini kayar.
4. **Commit kimliği kopyalanır.** Komut çıktısı görülmeden kimlik yazılmaz. Elle ya da akıldan yazılan kimlik var olmayan bir commit'i gösterebilir.
5. **Yazmadan önce son satırlar okunur.** Cevabı gelmiş soruyu yeniden sorma.
6. **Sayı ham dosyadan gelir.** Nottan ya da başka iletiden taşınan sayı, neyin sayısı olduğunu kaybeder.

Satırı kabuktan eklerken karakter kodlamasına dikkat et. Eski Windows PowerShell'in varsayılanı Türkçe harfleri bozabilir; UTF-8 açıkça yazılır:

```powershell
$saat = Get-Date -Format 'dd.MM HH:mm'
Add-Content -Path '<plan>/INBOX-<makine>.md' -Encoding utf8 -Value "- $saat · <kimden> → <kime> · HAZIR · <sonuç>"
```

## OKUDUM

Satır yazmak, okunduğu anlamına gelmez. Karşı taraf satırı alınca kendi makinesinin kutusuna `OKUDUM` yazar ve ne yapacağını ekler. Bir satır iki izleme aralığı boyunca cevapsızsa yazan sorar; "okunmuştur" diye varsaymaz.

"Dur" iletisi de böyledir. Gönderilen "dur", durdurulmuş demek değildir. Karşı tarafın cevabı ya da işin gerçekten durduğunu gösteren ölçüm görülene kadar "durdu" yazılmaz.

## Karar numarası

- Kararlar tek listeden, artan numarayla çıkar: `D-<no>`.
- Bir karar şunları taşır: numara, tarih, konu, kararın kendisi, dayanağı, neyi değiştirdiği.
- Değişen karar silinmez. Yeni karar "`D-<eski>` yerine geçer" der.
- Brif, teslim ve hüküm dosyaları kararı numarasıyla anar; metnini yeniden yazmaz. Yeniden yazılan karar zamanla başka bir karara dönüşür.
- Eski numarayla iş yapmadan önce aynı konuda daha yeni karar aranır.

## Kullanıcının sözü

- Tırnak içinde, **aynen** yazılır. Yazım yanlışı düzeltilmez, uzun söz özetlenmez.
- Altına ayrı satırda "bizim okumamız" yazılabilir. Okuma ile söz karıştırılmaz.
- Kullanıcının "neden?" sorusu karar değildir. Cevaplanır; iş iptal edilmez.
- Kullanıcının "yapabilir miyiz?" sorusu çoğu kez istektir. Emin değilsen tek satırla netleştir; soru sayıp rafa kaldırma.

## Durum dosyası

`STATUS.md` projenin ön kapısıdır. Yeni sohbet önce onu okur. Üst blok 40 satırı geçmez ([şablon](../../templates/tr/status.md)):

- son güncelleme (ölçülmüş saat)
- şu an süren işler ve sahipleri
- son denetim sonucu
- kullanıcıda bekleyen
- sıradaki iş ve okuma sırası
- engel

"Yapıldı" ile "doğrulandı" ayrı yazılır. Eskiyen ayrıntı alta iner, silinmez.

## Devir notu

Sohbet dolunca ya da rol el değiştirince yazılır ([şablon](../../templates/tr/handover.md)). İyi bir devir notu yeni sohbete üç şeyi söyler: elde ne var, ne yarım, neye güvenilmez. Denenip tutmayan yollar da yazılır; yazılmazsa yeni sohbet aynı yolu yeniden dener.

## Kutu izleyici

Hafif bir modelle açılan sohbet, kutuyu düzenli aralıkla (başlangıç: 15 dakika) okur ve satırı sahibine iletir.

- Son okuduğu satır numarasını bir dosyada tutar.
- Satırı aynen iletir, özetlemez.
- Yeni satır yoksa hiçbir şey yazmaz.
- Bir bitiş saati vardır. Saat dolunca durduğunu organizatöre söyler. Organizatör aynı turda yeniden başlatır; yoksa gelen kararlar sahibine ulaşmaz.
- Karar bekleyen sohbet izleyiciye güvenip beklemez, büyük adımlardan önce kutunun sonuna kendisi de bakar.

## Az konuşma

Kullanıcı çok sohbetten uzun yazı almak istemez. İş sohbeti tur sonunda sonucu bir iki cümleyle söyler, ayrıntı dosyadadır. Kullanıcıya giden haber tek yerden, takip sohbetinden çıkar: biten iş, takılan iş, ondan beklenen karar.
