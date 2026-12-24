# 7. Model ve efor

Her işi en güçlü modelle yapmak kullanım hakkını çabuk bitirir. Her işi en hafif modelle yapmak da aynı işi iki kez yaptırır. Seçimi işin türü değil, **yanlış yapılırsa bedeli** belirler.

## Üç soru

1. Yanlış giderse geri alınır mı, kolay fark edilir mi?
2. Yargı mı gerekiyor, yoksa kural uygulamak mı?
3. Kaç adım? Bir iki araç çağrısıysa ayrı sohbet ya da alt ajan açma, olduğun yerde yap.

## Hangi iş hangi modelde

Model adları zamanla değişir; tablo sınıf üzerinden kurulur. Güncel adlar ve özellikler: [Claude Code belgeleri](https://code.claude.com/docs).

| Sınıf | Bugünkü örnek | İş |
|---|---|---|
| **Karar** | Fable | İş bölme, sıralama, karar, sentez; geri dönüşü pahalı tasarım; görsel yön |
| **Yapım** | Opus | Kod, test, hata ayıklama, bağımsız inceleme, ölçüm yöntemi, birleştirme |
| **Basit ve izleme** | Sonnet | Tarama, liste, tablo, kayıt işleme, kutu izleme, takip sohbeti |
| **Çok dar** | Haiku | Uzun test çıktısını kısa sonuca indirme |

- Ürün kodu ve hüküm yapım sınıfının altına inmez. İstisnalar aşağıdaki tablodadır.
- Karara giden sayım iki ayrı sohbette yapılır. Sayılar ayrılırsa üçüncü bir yolla bakılır.
- Hafif modelin bulgusu öneridir; karara girmeden önce kaynağından denetlenir.
- Tek model kullanıyorsan da düzen geçerlidir. Bu durumda yalnız eforu değiştir.

## İnce ayar: iş iş dağılım

Aynı işin adımları farklı sınıflara bölünür. En çok kazandıran ayrım budur: **toplamak ucuz, hüküm vermek pahalı modelde.**

| İş | Hafif (Sonnet) | Yapım (Opus) | Karar (Fable) |
|---|---|---|---|
| **Araştırma** | Kaynak bulur, okur, alıntı ve bağlantıyla dosyaya yazar | Karara girecek iddiayı kaynağından doğrular | Yalnız özeti okur, karar verir |
| **Kod** | Yalnız iki istisna: var olan koda birim testi, ölçüm betiği | Bütün ürün kodu ve hata ayıklama | Yazmaz; mimari yönü seçer |
| **İnceleme** | Küçük, düşük riskli farkın ön elemesi | Bağımsız göz ve hüküm | İki hüküm ayrılırsa karar |
| **Sayım, ölçüm** | İlk sayım, tablo doldurma | İkinci sayım ve ölçüm yöntemi | Eşiğin değişip değişmeyeceği |
| **Kayıt** | Günlüğe, plana, listeye işler | Kanıt satırını üretir | Karar metnini yazar |
| **Görsel** | Dosya adı, dizin, pafta | Üretir, düzeltir | Yönü seçer |
| **Tarama** | Dosya dosya bulgu toplar | Her bulguyu yeniden üretir | Öncelik sırası |

Uygulama kuralları:

- **Uzun okuma ana sohbete girmez.** Araştıran sohbet dosyaya yazar, geriye en çok on satır ve yol döner. Asıl jeton kazancı model adından çok buradan gelir.
- **Küçük işe alt ajan açma.** Her yeni ajan kuralları ve dosyaları baştan okur. Bizde dört küçük düzenleme için açılan bir ajan yaklaşık 120 bin jeton harcadı. Bir iki adımsa olduğun yerde yap; üç ve üstü mekanik adım hafif modele gider.
- **İki kez tutmayan iş bir sınıf yukarı çıkar.** Önce brif düzeltilir. İkinci denemede de olmadıysa aynı modelle üçüncüye başlanmaz.
- **Aşağı inmek de kuraldır.** Yöntemi oturmuş, sonucu kolay denetlenen iş bir sınıf aşağı denenir; ilk üç teslim yapım sınıfıyla denetlenir.
- **Emin değilsen yukarıdan başla.** Yanlış bulunan ucuz iş, iki işin parasına gelir.
- **Kod çalıştırmak model işi değildir.** Test, derleme, sayım ve biçim denetimi betikle koşar; modele yalnız sonuç satırı gider.

Model ve efor üç yerde ayarlanır: sohbette `/model` ve `/effort`, alt ajan dosyasının başındaki `model:` ve `effort:` satırları, brifteki "Model / efor" satırı. Üçü çelişirse gerçekte çalışana bakılır, yazana değil.

## Efor

Efor, modelin bir iş üstünde ne kadar düşüneceğidir. Brifte açıkça yazılır; yazılmazsa sohbet uygulamanın varsayılanıyla açılır (modele göre değişir) ve kimse fark etmez.

| Efor | Ne zaman |
|---|---|
| `low`, `medium` | Kutu izleme, biçim düzeltme, tek dosyalık net iş |
| `high` | **Bizim varsayılanımız.** Kod, test, karar, kayıt |
| `xhigh` | Bağımsız inceleme, tam tarama, nedeni bilinmeyen hata, ortak çekirdek değişikliği |
| `max` | Çok dar ve çok zor tek soru; uzun oturumda kullanılmaz |

- Eforu artırmak eksik brifi kapatmaz. Sonuç kötüyse önce brife bak.
- Bir sohbeti başlatan sohbet daha düşük efordaysa istenen efor uygulanmayabilir. Açılınca gerçekte hangi model ve eforla çalıştığını denetle.

## Organizatör iş döndürmez

Organizatör karar sınıfında, uzun ömürlü bir sohbettir. İçinde kod yazdırmak, inceleme yaptırmak ya da uzun rapor okutmak iki yoldan pahalıdır: güçlü modeli mekanik işte harcar ve bağlamını doldurur.

- İş, ayrı bir yapım sohbetine brifle verilir. Raporu ve kutu satırını o sohbet yazar.
- Organizatöre bir iki satır ve dosya yolu döner. Raporun yalnız ilk bölümünü okur.
- Yeni sohbet açılamıyorsa iş, boştaki uygun sohbete verilir. Organizatörün içinde döndürülmez.
- Bağlamı yarıya gelince durumu kaydeder, devir notu yazar, yerini temiz bir organizatöre bırakır.

## Alt ajan mı, ayrı sohbet mi

| Alt ajan | Ayrı sohbet |
|---|---|
| Sonucu bu turda gerekli | Kendi başına biten, izlenmek istenen iş |
| Çok dosya okuyup kısa cevap getirecek | Kendi dalı ve teslimi olacak |
| Kullanıcının konuşması gerekmiyor | Kullanıcı araya girip yön verebilir |

Alt ajana verilen görevde her seferinde şunlar yazar: amaç, yazabileceği dosyalar, yapmayacağı şeyler, bitti ölçüsü, dönüş biçimi (dosya yolu ve en çok on madde). Aynı dosyaya iki ajan yazmaz.

Hazır tanımlar `templates/tr/agents/` içindedir; model ve efor dosyada yazılıdır:

| Ajan | Model, efor | İş |
|---|---|---|
| [builder](../../templates/tr/agents/builder.md) | opus, `high` | Dar bir kod işi ve testi |
| [reviewer](../../templates/tr/agents/reviewer.md) | opus, `xhigh` | Riskli değişikliğin bağımsız incelemesi |
| [reviewer-light](../../templates/tr/agents/reviewer-light.md) | sonnet, `medium` | Küçük farkın ön incelemesi |
| [test-runner](../../templates/tr/agents/test-runner.md) | haiku | Testi koşup kısa sonuç döndürme |

## Bağlamı ucuz tutmak

- Önce kod haritasına ya da dizine sor, sonra yalnız gereken satır aralığını oku.
- Açılışta en çok dört dosya oku: durum, brif, ilgili karar, CLAUDE.md.
- Uzun çıktı dosyaya gider; sohbete özet satırı gelir.
- Bağımsız araç çağrıları aynı anda yapılır.
- Küçük kayıtlar biriktirilip birlikte işlenir.

## Kullanım hakkı azalınca

Hak bitmeden plan yapılır, çünkü yarıda kesilen iş iki kez yapılır.

| Doluluk (başlangıç değeri) | Yapılacak |
|---|---|
| Yüzde 85 | Organizatöre tek satır haber |
| Yüzde 88 | Yeni büyük iş başlamaz; süren işler turunu bitirir ve kaydeder |
| Yüzde 90 | Kullanıcıya tek satır; sürüp sürmeyeceğine o karar verir |

İş şu sırayla kaydırılır:

1. **Hafif modele uygun olanlar** hafif modele geçer: liste, kayıt, izleme.
2. **Model gerektirmeyenler** öne alınır: test koşusu, ölçüm, derleme, yedek. Bunlar öteki makinede de koşabilir.
3. **Karar isteyenler** toplanır ve hak yenilenince tek oturumda verilir. Bekleyen kararlar bir dosyada sıralanır.
4. **Yarım kalanlar** için ara kayıt yapılır.

Makine değiştirmek kullanım hakkını büyütmez; yalnız makine yükünü paylaştırır. Hak yenilenince kısıtlı günlerde konmuş zamanlayıcı ve bitiş saatleri gözden geçirilir. Unutulan bir bitiş saati, izleyiciyi sessizce kapalı tutar.

## Makine boş kalmasın

Sıradaki işin brifi, süren iş bitmeden yazılır. Kullanıcının sözüne bağlı olmayan en az bir iş hazır tutulur. Boş kalan makinenin nedeni çoğu kez iş yokluğu değil, bir sohbetin sessizce cevap beklemesidir.

## Çalıştığını nasıl anlarsın

- Organizatörün bağlamında kaynak kod görünüyorsa iş yanlış yerde dönüyordur.
- İnceleme bulguları hep aynı türdeyse yapım eforu ya da brif düşüktür.
- Hafif modelin işi sık sık yeniden yapılıyorsa o iş yanlış sınıftadır.
