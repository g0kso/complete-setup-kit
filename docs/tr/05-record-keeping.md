# 5. Kayıt şekli

Kayıt, yeni bir sohbetin işi hiç konuşmadan devralabilmesi için yapılır. Uzun kayıt okunmaz, eksik kayıt işe yaramaz. Bu yüzden iki boy kayıt vardır.

| | Ara kayıt | İş sonu kaydı |
|---|---|---|
| Ne zaman | İş yarıdayken, bağlam dolmadan önce | İş bittiğinde |
| Adımlar | 1, 2 ve "kaldığı yer" (4. adımı organizatör yapar) | Hepsi |
| Ölçü | Üç satırlık "kaldığı yer" | Kısa; değişmeyen dosyaya dokunulmaz |

**Kim yapar:** 1, 2 ve 3. adımı iş sohbeti. 4, 5 ve 6. adımı ana organizatör, iş sohbetinin teslimine bakarak. 7. adımı söz defterinin yazarı. 8. adımda iş sohbeti ders önerir, ders yazarı ekler. 9. adımı ana organizatör başlatır. Ara kayıtta iş sohbeti "kaldığı yer"i kendi raporuna yazar ve kutuya tek satır bırakır; `STATUS.md` dosyasına dokunmaz.

"Kayıt yap" denince **yalnız kayıt** yapılır. Yeni iş, araştırma ya da düzeltme açılmaz.

## İş sonu kaydı, sırayla

**1. Test kanıtı.** Projenin tek denetim komutu koşar. Sonuç bir satırdır: ölçülen saat, geçen, düşen, atlanan. Kırmızıysa "bitti" yazılmaz; iş "sürüyor" kalır ve ilk hatanın adı duruma girer.

**2. Commit.** Önce değişen dosyalara bakılır: gizli anahtar, `.env*`, kişisel veri, büyük dosya var mı? Sonra yalnız bu işin dosyaları eklenir. İleti iş adı ile ne yapıldığını söyler. Commit kimliği komut çıktısından kopyalanır. Uzak depoya gönderme ayrı bir karardır ve kullanıcınındır.

**3. Kod grafiği.** Kod haritası çıkaran bir araç kullanıyorsan şimdi güncellenir; böylece sonraki sohbet dosya aramak yerine haritaya sorar. Makine boşken koşar, çıktısı depoya girmez. Araç yoksa adım atlanır.

**4. Durum dosyası.** En önemli adımdır. Üst blok yenilenir: şu an, son test satırı, kullanıcıda bekleyen, sıradaki, kaldığı yer, engel.

**5. Plan.** `PLAN.md` içinde işin satırı güncellenir: bekliyor, sürüyor, kullanıcıda, bitti ve tarih. Plan değiştiyse değişiklik günlüğüne nedeniyle yazılır. Kapsamı büyüten değişiklik kullanıcıya sorulmadan yazılmaz.

**6. Günlük.** `LOG.md` sonuna tarihli bir blok:

```markdown
## <tarih> · <iş adı>
- Yapılan: <dosya yollarıyla>
- Karar: <karar numaraları>
- Test: <adım 1 satırı> · commit: <kısa kimlik>
- Doğrulanmadı: <liste ya da "yok">
- Bekleyen: <kim, ne>
```

**7. Kullanıcının sözleri.** Bu işte söylenen yeni karar ve yön cümleleri tarihli ve **aynen** yazılır. Özetleme, düzeltme yok.

**8. Dersler ve bellek.** Yeni bir hata yaşandıysa ders yazılır ([bölüm 8](08-skills-and-memory.md)). Yoksa adım atlanır.

**9. Yedek.** Son yedek bir haftadan eskiyse ya da büyük bir aşama bittiyse alınır ve doğrulanır ([aşağıda](#yedek)). Değilse atlanır.

**10. Kısa rapor.** Kullanıcıya birkaç satır: ne bitti, ne doğrulanmadı, ondan ne bekleniyor.

Bu sıra hazır beceridir: [save-record](../../templates/tr/skills/save-record/SKILL.md). Kurulunca `/save-record` ile çalışır.

## "Bitti" ne demek

Bitti ölçüsü iş başlamadan brifte yazılır. Her madde bir kanıta bağlanır: test adı, ölçüm dosyası, ekran görüntüsü.

- Kanıtı olmayan madde "doğrulanmadı" diye yazılır.
- Alt ajanın "tamam" demesi kanıt değildir. Sayı ve test, işi veren sohbette yeniden üretilir.
- "Ölçülmedi" yazan madde açıkta bırakılmaz. Ya ölçülür ya da sahibi belli bir iş olur.

## Ara kayıt ne zaman

- Sohbetin bağlamı yaklaşık yüzde 60 dolduğunda (organizatörde yarısında). Dolmuş sohbette iş sürdürülmez.
- Bilgisayar kapanacaksa ya da kullanıcı ara veriyorsa.
- Riskli bir değişiklikten hemen önce.

Kaldığı yer üç satırdır: biten son adım, sıradaki adım, elde duran ama kaydedilmemiş bilgi.

## Sohbet dökümü

Döküm, sohbetin tam metnidir. Kararın nedeni bazen yalnız oradadır.

- Yalnız işi gerçekten biten sohbetin dökümü alınır. Süren sohbetin dökümü yarım kalır.
- Döküm tarihli bir klasöre konur, kopyanın özeti (SHA-256) asılla karşılaştırılır.
- Dökümler depoya ve dışarıya **girmez**. İçlerinde yollar, kişisel sözler ve bazen gizli değerler bulunur.
- Döküm taranırken sınırsız tekrar içeren arama kalıbı kullanılmaz; tek satırı çok uzun olan dosyada takılabilir. Sabit bir sözcük aranır.

## Biten sohbet

1. İşi gerçekten bitti mi? Son iletisine değil teslimine bakılır: dal alındı mı, hüküm geldi mi, bekleyen soru var mı?
2. Teslimdeki açıklar bir işe bağlanır. Sohbetle birlikte kaybolmazlar.
3. Döküm alınır, `STATUS.md` ve plan güncellenir.
4. Sohbet arşivlenir. "Kaydet" sözü arşivleme izni değildir; ikisi ayrı istenir.
5. Sohbet yalnız kullanıcının açık sözüyle silinir. Dallar ve çalışma ağaçları kendiliğinden silinmez.

Birkaç sohbet birlikte kapanıyorsa tek bir liste çıkarılır: sohbet, işi, teslimi, alındı mı, açık kalan.

## Yedek

Eşitleme yedek değildir: silinen dosya öteki makinede de silinir. Uzak depo da yalnız commit edilip gönderileni tutar. Yedek ayrı bir adımdır ve iş sonu kaydının içindedir.

```bash
python -I "<yöntem>/templates/backup.py" --repo "<depo>" --plan "<plan>" --to "<büyük-veri>/backup"
```

[backup.py](../../templates/backup.py) aynı depo ve planın son sağlam yedeğine bakar; bu yüzden birkaç proje tek klasörü paylaşabilir. Yedi günden yeniyse atlar, eskiyse alır ve doğrular; bu yüzden her iş sonu kaydında çağrılabilir. Büyük aşama sonunda `--force` ile koşulur. Hiçbir şeyi silmez.

| Ne | Nasıl | Nasıl doğrulanır |
|---|---|---|
| Kod | `repo.bundle`: bütün dallar, etiketler, rafa kaldırılan son iş (stash) | Boş bir depoda `git bundle verify` ve dal listesinin karşılaştırılması |
| Plan klasörü | `plan.zip`, tarihli | Dosya listesi ve içerik sağlaması |
| İkisinin özeti | `SHA256.txt`; en son yazılır, yoksa yedek yarımdır | Kopyalanan yerde yeniden hesaplanır |
| Yeniden üretilemeyen ham veri | Elden, ikinci kopya | Dosya sayısı ve özet |
| Dökümler, onaylı görseller | Elden, `<büyük-veri>` ile birlikte | Dosya sayısı ve özet |

- **3-2-1:** üç kopya, iki ayrı fiziksel disk, biri başka yerde. İki bilgisayar varsa en kolayı, tarihli klasörü öteki makinenin diskine kopyalamaktır. Aynı diskin iki bölümü tek disk sayılır.
- **Commit edilmemiş iş yedeğe girmez.** Betik bunu her çalışma ağacı için `WARN` diye yazar. Önce ara kayıt yap.
- **Şunlar da girmez:** `.env` gibi yok sayılan dosyalar, alt modüllerin içi, Git LFS dosyaları, plandaki bağlantılar ve boş klasörler, plandaki `node_modules`, `.git`, `.stversions` ve `__pycache__`. Betik, boş klasör dışında bulduğunu uyarıyla yazar; gerekeni elden kopyala.
- **Yedek de gizlidir.** Plan ve kod taşır; herkese açık yere konmaz. `--all` ile alınan paket stash içerdiği için başkasına verilmez; teslim paketi [bölüm 13](13-two-computer-setup.md) usulüyle alınır.
- **Eski yedeği betik silmez.** Yer daralınca liste çıkarılır, kullanıcı seçer. Son dördünü ve her büyük aşamanın sonunu tut.

**Geri yükleme provası**, ayda bir ve ilk kurulumda. Açılmamış yedek, yedek sayılmaz:

```bash
git clone "<yedek>/<tarih>/repo.bundle" "<boş-klasör>/repo"
git -C "<boş-klasör>/repo" fsck
python -m zipfile -e "<yedek>/<tarih>/plan.zip" "<boş-klasör>/plan"
```

Sonra yeni bir sohbete yalnız açılan `STATUS.md` yolunu ver; işe devam edebiliyorsa yedek çalışıyordur.

## Toplu değişiklik ve silme

- Çok dosyayı birden değiştiren işten önce klasörün anlık kopyası alınır; sonuç kopyayla karşılaştırılır.
- Taşıma üç adımdır: kopyala, iki yönde sayı ve özet karşılaştır, sonra kaynağı kaldır.
- Silmeden önce klasörün **içindeki** bağlantılar (junction, symlink) her düzeyde taranır. Bağlantı, silinmeyecek bir klasörü gösterebilir.

## Çalıştığını nasıl anlarsın

Yeni bir sohbete yalnız `STATUS.md` yolunu ver ve "ne durumdayız?" diye sor. Doğru cevap veriyorsa kayıt yeterlidir. Eksik söylediği şey, kayıt adımlarından birinin atlandığını gösterir.
