# 9. Hatalarımız

Bunlar bu yöntemi kurarken yaşanmış yöntem hatalarıdır; ürüne ait ayrıntılar çıkarılmıştır. Her satırda ne olduğu, kuralı ve nasıl yakalanacağı yazar. Kendi dersler dosyana başlangıç olarak alabilirsin.

## Kullanıcıyla ilişki

| Ne oldu | Kural | Nasıl yakalanır |
|---|---|---|
| **Kullanıcının sözü karar diye yeniden yazıldı.** Özetlenen söz birkaç elden geçince başka bir isteğe dönüştü. | Söz aynen yazılır; okuma ayrı satırda durur. | Kararın dayanağında tırnaklı söz var mı? |
| **Çözüm, isteğin yerine geçti.** Bir kusuru gidermek için bulunan teknik kullanıcıya "senin planın" gibi sunuldu ve başka bir isteğini sildi. | Teknik, tekniğin adıyla yazılır. Kusur çözülürken bütün istek listesi yeniden okunur. | "Şöyle olacak" denen her madde kullanıcının sözlerinden birine bağlanıyor mu? |
| **Soru, karar sayıldı.** "Bunu neden yapıyoruz?" sorusu üzerine iş iptal edildi. | Açık bir "yapma" olmadan iş durmaz; soru cevaplanır. | İptal kaydının yanında açık söz var mı? |
| **İstek, soru sayıldı.** "Ekleyebilir miyiz?" sözü araştırma notuna gitti, iş yapılmadı. | Soru kalıbındaki istek işe çevrilir ya da aynı gün netleştirilir. | Kullanıcının son on isteğinin her birinin iş satırı var mı? |
| **Uydurulan usul işi durdurdu.** Hiçbir yerde yazmayan bir kurala dayanıp cevap beklendi. | Kural diye anılan şeyin yeri gösterilir. Geri alınabilir işte karar ver, yaz, sürdür. | "Bekliyorum" diyen her satırda beklenen kararın kaynağı yazıyor mu? |
| **Seçim, görseli olmadan soruldu.** Kullanıcı neye göre karar vereceğini bilemedi. | Seçenekler soruyla aynı iletide gösterilir. Farkı bir cümleyle söylenemeyen seçenek sorulmaz. | Soru iletisinde seçeneklerin kendisi var mı? |
| **Onay başka sohbete taşındı.** Bir sohbete verilen silme onayı, işi yapacak sohbete iletildi; o sohbet haklı olarak kabul etmedi. | Geri alınamaz işin onayını kullanıcı, işi **yapacak** sohbete kendisi yazar. Ona sohbetin bağlantısı ve hazır cümle verilir. | Onay cümlesi, komutu koşan sohbetin kendi dökümünde mi? |

## Ölçüm

| Ne oldu | Kural | Nasıl yakalanır |
|---|---|---|
| **Ölçüm yanlış koşulda alındı.** Geliştirme kipinde ölçülen hız, paketlenmiş üründe tutmadı. | Ölçüm son commit'te ve kullanıcının gerçek koşulunda alınır; koşul sonuçla yazılır. | Satırda commit, ayar, yük ve çalışma kipi yazıyor mu? |
| **Başka iş, ölçümü kirletti.** İki koşunun farkı aslında makinenin yüküydü. | Ölçüm kilidi `QUIET` alır; kirlenen sayı atılır. | İki koşunun saat aralığında başka koşu var mı? |
| **İstenen değer, ölçülen değer diye yazıldı.** Araç, ayarlanan aralığı yazdı; gerçekleşen farklıydı. | Araç koşulunu kendisi ölçer ve gerçekleşeni yazar. | İstenen ile gerçekleşen yan yana mı? |
| **Boş koşu yeşil sayıldı.** Hiç test açılmadı, "düşen 0" yazıldı. | "Düşen 0" ancak "geçen > 0" ile geçerlidir. | JSON'da geçen sayısı var mı, dosyanın saati yeni mi? |
| **Yanlış çıkış kodu okundu.** Boru hattının sonundaki komut hatayı örttü. | Kod, komutun hemen ardından alınır; hüküm JSON'dan verilir. | Bilerek düşen testle araç hata veriyor mu? |
| **Toplam iyileşti, tek kayıt kötüleşti.** Önemli bir durum çok daha kötüydü, toplam bunu gizledi. | Her kayıt ayrı karşılaştırılır; en kötü üçü yazılır. | Tabana göre kötüleşen satırların sayısı yazıyor mu? |
| **Ölçülen kopya teslim edilen kod değildi.** Deneme düğmeleri eklenmiş kopya sessizce ayrışmıştı. | Son tablo, uçtan alınan temiz kopyada koşar. | Tablonun başında uç commit'i var mı? |

## Test

| Ne oldu | Kural | Nasıl yakalanır |
|---|---|---|
| **Test, ürünün kullandığı ayarı sınamadı.** Testler gevşek ayarda yeşildi, ürün sıkı ayarda çalışıyordu. | En az bir test ayarı ürünün kendi kaynağından alır. | Testteki ayar elle mi yazılmış? |
| **Test, onarılan satıra uğramıyordu.** Onarım sökülünce de yeşil kaldı. | Onarımın her parçası sökülünce kendi kırmızısını verir. | Mutasyon tablosu ([bölüm 6](06-review-and-scanning.md)). |
| **Yalnız yakındaki test koştu.** Ortak dosya değişti, onu kullanan yerler kırıldı. | Ortak dosyayı kullanan bütün testler koşar; birleşimde hepsi. | Teslimde koşmayan gruplar adıyla yazıyor mu? |
| **Yapay veri gerçeği taklit etmedi.** Yapay girdiyle geçen kural, gerçek veride tutmadı. | Kural değişikliği gerçek veriyle sınanmadan teslim edilmez. | Tabloda gerçek ve yapay ayrı sütun mu? |
| **Bilinen kusur unutuldu.** "Beklenen kırmızı" testi, kusur büyürken de sessiz kaldı. | Yanına bugünkü değeri tutan test konur; kusurun sahibi yazılır. | Her beklenen kırmızının ikinci testi var mı? |

## Düzen

| Ne oldu | Kural | Nasıl yakalanır |
|---|---|---|
| **Eksik beceriyle iş yapıldı.** Gereken beceriler kuruluydu, kimse yüklemedi. | Brifte beceri satırı olur, dökümden denetlenir. | Dökümdeki çağrılar brifle aynı mı? |
| **Eski depoda çalışıldı.** Belgeler taşınmış bir klasörü gösteriyordu. | Brife açık yol ve taban commit'i yazılır; ilk komut onu ölçer. | İlk komutun çıktısı taban ile aynı mı? |
| **Çok konu tek dalda birleşti.** Ürün kötüleşti, hangi değişikliğin yaptığı bulunamadı. | Tek konu, tek dal, tek teslim. | Dalın adı tek cümleyle söyleniyor mu? |
| **Çakışmasız birleşim davranışta çakıştı.** Metin çakışması yoktu, iki değişiklik birbirini bozdu. | İki dalın da dokunduğu davranışın testleri birleşimde koşar. | Kesişen davranış listesi hükümde var mı? |
| **"Dur" iletisi durdurulmuş sayıldı.** İş sürüyordu, kullanıcıya "durdu" dendi. | Cevap ya da ölçüm görülmeden "durdu" yazılmaz. | Cümlenin yanında kanıt var mı? |
| **Unutulan kilit herkesi bekletti.** Kesilen koşunun kilidi kalmıştı. | Koşu kesilince ilk bakılan yer kilittir. | Kilidin saati en geç bitişi geçti mi? |
| **Ortak dosya baştan üretildi.** Başka sohbetin satırları silindi. | Ortak dosyaya yalnız eklenir. | Değişikliğin silinen satır sayısı 0 mı? |
| **Silinecek klasörün içinde bağlantı vardı.** Bağlantı, kalacak bir klasörü gösteriyordu; silmeden önce fark edildi. | Bağlantılar her düzeyde taranır; önce bağlantı sökülür, gösterdiği klasörün içi silinmez. | Listede dışarı giden bağlantı sayısı yazıyor mu? |
| **Reddedilen iş başka araçla yapıldı.** Güvenlik gerekçesiyle reddedilen betik başka yoldan koşturuldu. | Ret, yolu değil işi durdurur. Kullanıcıya yazılır. | Reddin ardından aynı işi yapan başka çağrı var mı? |
| **Ücretli araç "yedek" diye açıldı.** Planda adı geçmesi izin sayıldı. | Para ya da kredi harcayan adım, o iş için açık söz ister. | Harcamanın yanında kullanıcının sözü var mı? |

## Ortak kök

Bu hataların çoğu üç kökten gelir: **ölçmeden yazmak, sözü değiştirmek, sessizce beklemek.** Bir hata tabloya uymuyorsa önce bu üçünü sor.
