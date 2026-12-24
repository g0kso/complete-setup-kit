# 1. Mimari ve roller

Tek bir uzun sohbet dolar, yavaşlar ve eski kararları unutur. Bu düzende iş küçük parçalara bölünür, her parça temiz bir sohbette yürür. Sohbetler birbirini görmediği için aralarındaki bağı roller ve dosyalar kurar.

## Genel görünüm

```
                    KULLANICI
                   /         \
         TAKİP SOHBETİ     ORGANİZATÖR ── kararlar, durum
         (konuşur, izler)   (dağıtır, karar verir)
                                |
          +-----------+---------+----------+
          |           |                    |
     iş sohbeti   iş sohbeti          bağımsız göz
          |           |                    |
          +-----------+----> dal + teslim --> hüküm
                                |
                       BİRLEŞTİRME KOLU --> ana dal
```

## Roller

| Rol | Yapar | Yapmaz |
|---|---|---|
| **Organizatör** | İşi böler, brif yazar, sıraya koyar, karar verir, kararı numaralar, durum dosyasını tutar | Kod, test, uzun tarama; kendi içinde alt ajanla iş döndürme |
| **İş sohbeti** | Tek işi yapar, testini yazar, dalını teslim eder | Kapsamı büyütme, kendi işini onaylama, kendi kararıyla ana dala birleştirme |
| **Bağımsız göz** | Başkasının dalını sınar, hüküm yazar | Ürün kodunu değiştirme, kendi yazdığına bakma |
| **Birleştirme kolu** | Dalları sırayla alır, birleşimi sınar, yeni ucu duyurur | Yeni özellik yazma, kırmızı testi beklentiyi değiştirerek kapatma |
| **Takip sohbeti** | Kullanıcıyla konuşur, haberleri toplar, kullanıcının sözünü aynen kaydeder | Karar verme, sözü yorumlayıp karar diye yazma |
| **Kutu izleyici** | Gelen kutusunu düzenli okur, satırı sahibine iletir | Satırı özetleyip anlamını değiştirme, iş açma |

Küçük projede bir sohbet iki rol üstlenebilir. Ayrı kalması gereken tek çift vardır: **yazan ve inceleyen.**

En küçük kurulum üç sohbettir: organizatör, bir iş sohbeti, bir bağımsız göz. Ayrı birleştirme kolu yoksa dalı, hüküm ALINIR olduktan ve organizatör yazıyla onayladıktan sonra iş sohbeti birleştirir ve bütün testleri koşar. Takip sohbeti, kullanıcıya birden çok yerden haber gelmeye başlayınca eklenir. Kutu izleyici, ikinci bilgisayarla ya da beşten çok sohbetle gerekir.

## Baş tektir

İki organizatör aynı konuda karar verirse iki doğru oluşur ve iş sohbetleri hangisine uyacağını bilemez.

- Bağlayıcı kararı yalnız **ana organizatör** verir. Karar numarası yalnız onun listesinden çıkar.
- İkinci bilgisayarda bir **yerel organizatör** olabilir. O sıra, dosya yeri ve dağıtım gibi yerel işlere karar verir; kapsam, kabul ölçüsü ve test beklentisi için ana organizatöre yazar.
- Yerel organizatör takılınca durmaz. Karara bağlı olmayan işi sürdürür, sorusunu tek satırda ve önerisiyle birlikte sorar.
- Kullanıcı hangi sohbete konuşursa konuşsun sözü geçerlidir. O sohbet sözü **aynen** kutuya yazar, ana organizatör kayda alır.

## Kim neye karar verir

| Konu | Karar yeri |
|---|---|
| Silme, ödeme, hesap açma, yayınlama, uzak depoya gönderme | Kullanıcı, açık sözüyle |
| Ürünün ne olacağı, kapsamın büyümesi, bilinen kusurla çıkma | Kullanıcı |
| Görünüş seçimi | Kullanıcı; seçenekler aynı iletide gösterilir |
| İş sırası, kabul ölçüsü, eşik ve test beklentisi değişikliği | Ana organizatör |
| Dalın alınması | Birleştirme kolu; bağımsız gözün hükmü elindeyken |
| Yöntem, dosya yeri, testin nasıl kurulacağı | İş sohbeti; teslimde yazar |

## Geri alınabilirlik ölçüsü

Sohbetlerin her küçük soruda durması saatler kaybettirir. Hiç sormaması da tehlikelidir. Ayrımı şu soru yapar: **bu adım geri alınabilir mi?**

- Geri alınabilir ve yerel ise: en dar çözümü seç, uygula, "KARAR (kabule bağlı)" diye yaz, sürdür.
- Geri alınamaz ya da dışarı çıkıyorsa: dur, kullanıcıya sor. Beklerken başka işe geç.
- Kırmızı çizgiye takılan iş "ATLANDI" diye yazılır, sıradakine geçilir. Çizginin çevresinden dolaşılmaz.

## Sohbet açma kuralları

Adımlar, türler ve hazır ilk iletiler: [bölüm 12](12-opening-chats.md).

- Bir sohbet, bir iş. İş bitince yeni iş için temiz sohbet açılır; bağlamı hâlâ işe yarayan sohbete aynı konunun devamı verilir.
- Aynı dosyalara aynı anda iki sohbet yazmaz. Yan yana kod yazan sohbetler ayrı çalışma ağacı kullanır ([git worktree](https://git-scm.com/docs/git-worktree)).
- Sohbetin adı, kullanıcının listede bulacağı düz bir ad olur: önce iş, sonra rol.
- Model ve efor açıkça yazılır ([bölüm 7](07-models-and-effort.md)).
- Brif yazılmadan sohbet açılmaz ([şablon](../../templates/tr/task-brief.md)).

## Bir işin yolu

1. Organizatör işi böler, brifi yazar. Brifte depo yolu, taban commit'i, sınır ve bitti ölçüsü bulunur.
2. İş sohbeti tabanı ölçer. Brifteki commit ile aynı değilse durur ve yazar.
3. Önce test, sonra kod. Teslim: dal, uç commit'i, koşulan ve **koşulmayan** testler.
4. Bağımsız göz dalı birleşim ucunda dener, hüküm yazar ([bölüm 6](06-review-and-scanning.md)).
5. Birleştirme kolu dalı alır, bütün testleri birleşimde koşar, yeni ucu duyurur.
6. Organizatör durumu günceller ([bölüm 5](05-record-keeping.md)).

## Çalıştığını nasıl anlarsın

- Rastgele bir sohbeti kapat. Yenisi yalnız dosyaları okuyarak işi sürdürebiliyorsa düzen kurulmuştur.
- "Bunu kim kararlaştırdı?" sorusunun cevabı bir karar numarasıdır. Cevap "sanırım bir sohbette konuşmuştuk" ise kayıt eksiktir.
