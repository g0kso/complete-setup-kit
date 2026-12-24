# 6. Tarama ve inceleme

İki ayrı iş vardır. **İnceleme** tek bir değişikliğe, alınmadan önce bakar. **Tam tarama** ürünün bütününe, var olan hataları bulmak için bakar. İkisinde de bakan sohbet kod yazmaz.

## Bağımsız inceleme

Yazan, kendi varsayımını göremez. İnceleyen sohbet işi yazmamış olmalı, teslimdeki sonucu kanıt saymamalı ve sayıları kendisi üretmelidir.

### Adımlar

1. **Neye bakıldığını sabitle.** Dal, uç ve taban commit'i yazılır. Uç, kutudaki kimlikle karşılaştırılır.
2. **Deneme birleşimi.** Dal, kendi tabanında değil **güncel birleşim ucunda** denenir. Ayrı ayrı yeşil olan iki dal birlikte kırmızı olabilir. Git Bash; ilk komut Git 2.38 ya da üstünü ister:

   ```bash
   git merge-tree --write-tree <birleşim-ucu> <dal>     # çakışma var mı, dosyalara dokunmaz
   git worktree add --detach <geçici-klasör> <birleşim-ucu>
   git -C <geçici-klasör> merge --no-commit --no-ff <dal>
   ```

3. **Bilinen bir sayıyı yeniden üret.** Önceki bir teslimin sonucunu aynı düzenekle tekrar al. Tutmuyorsa düzenek yanlıştır; yeni sonuç yazılmaz.
4. **Farkı oku.** Yalnız değişen satırlar değil, o alanı okuyan her yer aranır.
5. **Testleri koş.** Dalın testleri, değişen ortak dosyayı kullanan testler ve eski metni ya da sayıyı bekleyen testler.
6. **Kuralı sök.** Aşağıdaki mutasyon adımı.
7. **Dört sütunlu karşılaştırma.** Taban (dalın ayrıldığı yer), dal, birleşim ucu (dal yokken), deneme birleşimi (dal içindeyken). "Gerileme var" demeden önce aynı girdiyle tabanı da ölç; kusur dalın olmayabilir.
8. **Hükmü yaz.** Koşmadıklarınla birlikte.

### Test gerçekten koruyor mu

Yeşil test, kuralı koruduğunu ancak kural bozulunca kırmızı oluyorsa kanıtlar. İnceleyen, geçici kopyada onarımın her parçasını **ayrı ayrı** söker:

| Sökülen parça | Kızaran test | Gerçek etkisi |
|---|---|---|
| Hiçbiri (denetim koşusu) | 0 olmalı | |
| Onarımın tamamı | | |
| Yalnız `<parça>` | | |

- Hiçbir testi kızartmayan parça bir bulgudur: test boşluğu.
- Test, kendi iddiasının iletisiyle düşmelidir. Derleme hatasıyla düşen test kanıt değildir.
- Bozunca bütün testler düşüyorsa bozma yanlıştır.
- Araç dönüştürülmüş dosyaları saklıyorsa sökme koşusunda önbelleği kapat; yoksa bozma sonraki koşuya sızar.
- Sökme yalnız geçici kopyada yapılır.

### Sayı nasıl okunur

- **"Düşen 0", ancak "geçen > 0" ile birlikte sonuçtur.** Hiç test açılmayan koşu da "0 düşen" der.
- Sayı ekrandan değil test aracının **JSON çıktısından** okunur.
- Koşudan önce eski JSON silinir. Koşu hiç başlamazsa eski sonuç yeni sanılır.
- `<komut> | tail` çıkış kodu olarak `tail` komutunun kodunu verir. Çıkış kodu komuttan hemen sonra alınır.
- Atlanan test sayısı da yazılır. Ortam eksik diye atlanan iddia geçmiş sayılmaz.
- Yük altında süre aşımıyla düşen test boş makinede tek başına yeniden koşar ve hükümde adıyla yazılır. Süre sınırı yükseltilmez.

### Hüküm dosyası

[Şablon](../../templates/tr/review-verdict.md). İlk satır hükümdür:

| Hüküm | Anlamı |
|---|---|
| **ALINIR** | Ürün kusuru yok; küçük öneriler olabilir |
| **ŞARTLI** | Yazılı şart yerine gelince alınır; şart tek tek ve ölçülebilir |
| **ALINMAZ** | Kusur var; nasıl tetiklendiği yazılı |

Ardından:

- **En kötü üç sayı.** Ortalama değil, en kötü hâl. Her sayının yanında koşulu ve tabandaki değeri durur.
- **Bulgular.** Önem, dosya ve satır, nasıl tetiklenir, kullanıcı ne görür, öneri. "Kodda gördüm" ile "koşarak gördüm" ayrı yazılır.
- **Koşmadıklarım.** Boş bırakılmaz. Okuyan, neye güvenemeyeceğini buradan öğrenir.
- **Yeniden üretme.** Komut ve düzenek klasörü.

### Kaç tur

- Düzeltme commit'i de incelenir, ama yalnız düzeltmenin farkına bakılır.
- Yalnız düşük bulgu kaldıysa tur kapanır; düşükler listeye yazılır.
- Aynı kusurda ikinci deneme de tutmazsa üçüncüye başlanmaz. Önce neden ölçülür, organizatör karar verir.

## Eşik ve beklenti değişmez

**Test geçsin diye eşik, beklenen sonuç, kayıt ya da iddia değiştirilmez.**

- Beklenti gerçekten değişmeliyse bütün ilgili küme koşulduktan sonra liste çıkarılır: dosya, satır, eski, yeni, neden. Organizatör listeye izin verir.
- İzinli değişiklik ayrı ve son commit olur. İzin listesinde olmayan satır değişmez.
- Bilinen kusur silinmez. "Beklenen kırmızı" olarak işaretlenir ve yanına **bugünkü değeri** tutan ikinci bir test konur; yoksa kusur büyüse de kimse görmez.
- Beklenen sayının kaynağı yanına yazılır: hangi ölçüm, hangi karar.
- Hatalı girdiyi de kabul ettiren gevşetme onarım değildir.

## Tam hata ve mantık taraması

Belli aralıklarla ve büyük birleşimlerden sonra yapılır. Salt okumadır.

1. **Kapsamı yolla sınırla.** Dosya dosya değil, kullanıcının geçtiği yol: açılış, kurulum, ana iş, sonuç, çıkış, yeniden açılış.
2. **Önce eski bulguları oku.** Bilinen bulgu yeniden yazılmaz.
3. **Yol boyunca şunları ara:**
   - çıkışı olmayan bekleme ya da hata durumu
   - kullanıcıya nedeni söylenmeden atılan girdi (sessiz ret)
   - yarıda kesilince bozulan ya da kaybolan veri
   - en yavaş gerçek koşulda çalışmayan süre sınırı
   - bir ekranda onarılıp aynı kodu kullanan ötekinde kalan kusur
   - yutulan hata, "0" ile "ölçülemedi"yi karıştıran sonuç
   - iki dalın birlikte değiştirdiği davranış
4. **Her bulguyu aynı biçimde yaz:** dosya ve satır, nasıl tetiklenir, kullanıcı ne görür, önem, koşarak mı kodda mı görüldü.
5. **İkinci göz ele.** Taramalar yanlış alarm da üretir. Başka bir sohbet her bulguyu çürütmeye çalışır; ayakta kalan listeye girer.
6. **Sahipsiz bulgu bırakma.** Her bulgu bir işe, "sonraya" listesine ya da gerekçeli "düzeltilmeyecek" listesine gider.

Kısa sürsün diye tarama alanlara bölünüp yan yana koşulabilir. Alanlar kesişmez, her sohbet kendi raporunu yazar, birleştirmeyi bir kişi yapar.

## Birleştirme

- Dallar sırayla, tek tek alınır. Her konunun geri alınacak commit'i belli kalır.
- Birleşimde **bütün testler** koşar. Yalnız dalın dokunduğu klasörü koşmak, o kodu kullanan yerleri görmez.
- "Alındı" iletisi koşmayan test gruplarını adıyla yazar.
