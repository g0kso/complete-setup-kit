# 15. Görsel üretme ve yönetme

Görsel işinde zaman üretimde değil, "hangisi son hâldi, bunu neyle yapmıştık, buna kim onay verdi" sorularında kaybolur. Bu bölüm o üç soruyu kapatır. Araçtan bağımsızdır: resim modeli, ekran tasarımı ve 3B çizim için aynıdır.

## Kim ne yapar

| Rol | İş |
|---|---|
| Kullanıcı | Yönü seçer, son onayı verir, ücretli aracı açar |
| Organizatör | Brifi yazar, adayları süzer, seçimi kaydeder |
| Üreten sohbet | İstemi yazar, üretir, kaydını tutar |
| Bağımsız göz | Kareye tam boy bakar, brifle karşılaştırır. Üreten sohbet hüküm vermez |

## Akış

1. **Brif.** [image-brief.md](../../templates/tr/image-brief.md) doldurulur: nerede kullanılacak, ölçü, ne görünecek, ne görünmeyecek, kullanıcının sözü aynen.
2. **Ürün kuralını ara.** Üründe yapılamayacak bir etki (yasak bulanıklık, taşan yazı) taslağa konmaz. Kullanıcı onu beğenir, sonra geri alınır.
3. **Ucuzda dene.** Yön, en ucuz ya da kullanım hakkına dahil araçta bulunur. Pahalı üretim yalnız yön seçildikten sonra yapılır.
4. **Üç aday, gerçekten farklı.** İlk bakışta ayrılmayan aday gösterilmez.
5. **Pafta.** Bugünkü hâl ve adaylar yan yana, aynı boyda. Etiket resmin dışında: `BUGÜNKÜ`, `ADAY A`, `ADAY B`.
6. **Seçim.** Soru ve kareler aynı iletide gider. "Klasöre bak" denmez.
7. **Seçilenden sürdür.** Sonraki tur seçilen karenin kendisinden başlar. Yalnız adı konan yer değişir, gerisi aynı kalır.
8. **Kabul.** Aşağıdaki liste işaretlenir, dosya `approved/` altına kopyalanır, karar numarası yazılır.

## Klasör

```
<büyük-veri>/images/<iş>/
  prompts/      her karenin istemi, karenin adıyla: 014-hero-v03.txt
  refs/         referans resimler ve nereden geldikleri
  candidates/   bütün denemeler; üstüne yazılmaz
  approved/     yalnız onaylananlar
  IMAGES.md     dizin
```

- **Ad:** `<iş>-<konu>-v<sıra>.png`. "son", "yeni", "gerçek-son" yazılmaz.
- **Aynı ada ikinci kez yazılmaz.** Yeni deneme yeni numara alır.
- Büyük dosya eşitlenen `<plan>` klasörüne girmez; oraya yalnız küçük pafta konur.
- Ürüne giren dosya `approved/` içinden kopyalanır, başka yerden alınmaz.

`IMAGES.md` satırı:

| Dosya | İstem | Referans | Araç ve model | Tarih | Bedel | Hüküm |
|---|---|---|---|---|---|---|
| `014-hero-v03.png` | `prompts/014-hero-v03.txt` | `refs/01.png` | `<araç, model>` | `<tarih>` | `<0 ya da kredi>` | SEÇİLDİ, `<karar no>` |

Tutmayan denemenin nedeni de yazılır. Yazılmazsa aynı hata bir hafta sonra yeniden üretilir.

## İyi istem

- Amaç, ana nesne, ne oluyor, yer, kadraj, ışık, renk, malzeme. "Güzel, etkileyici" yerine görülen şeyi yaz.
- **Referans kuvvetlidir.** Resimdeki istenmeyen şey, "yok say" desen de sızar. Yazma, resimden çıkar.
- **İstenmeyeni uzun uzun anma.** Adı geçen şey bazen belirir. İsteneni tarif et; yasağı kısa tut.
- Her referansın ne için verildiğini yaz: "1 yalnız yüz, 2 yalnız ışık".
- Tek üretime tek ana değişiklik. Beş şeyi birden değiştirirsen hangisinin bozduğunu bilemezsin.
- Düzeltirken "aynı kalacak" listesini de yaz.

## Kabul listesi

- [ ] Tam boyda ve gerçek kullanım boyunda bakıldı.
- [ ] Yazı okunuyor: karşıtlık normal yazıda en az 4,5:1, büyük yazıda 3:1 ([WCAG](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)). Açık ve koyu zeminde ölçüldü.
- [ ] En uzun dilde ve büyütülmüş yazıda taşma yok.
- [ ] El, yüz, yazı, tekrar eden desen ve kenarlar yakından bakıldı.
- [ ] Başkasının markası, tanınan kişi, izinsiz karakter yok.
- [ ] Kaynak ve lisans yazıldı; üretilen resmin kullanım koşuluna bakıldı.
- [ ] Ürünün içinde, gerçek ekranda bir kez görüldü.

## Ücretli araç

- Kredi harcayan araç yalnız kullanıcının o iş için verdiği açık sözle açılır. Planda "yedek" yazması izin değildir.
- Üretimden önce bedel sorulur, önceki ve sonraki bakiye yazılır.
- Aynı varsayıma dayanan iki pahalı üretim aynı anda verilmez. İlki yanlışsa ikisi de gider.
- Aynı kusur iki denemede geçmediyse üçüncüye başlanmaz; neden aranır.

## Diyagram ve tablo grafiği

Şema ve sayı grafiği resim modeliyle çizilmez; yazı ve sayı bozulur. Şema metin olarak tutulur ([Mermaid](https://mermaid.js.org) GitHub'da kendiliğinden çizilir), grafik veriden kodla üretilir. Böylece değişiklik `git` farkında görünür.

## Resmi kim üretebilir

Claude resmi görür ve inceler; fotoğraf üretimi için ayrı bir araç gerekir. İki yol vardır:

- **GPT üzerinden:** Codex'in içindeki resim aracı. İstemde `$imagegen` yazılır, referans `--image` ile verilir. İstemi dosyadan ya da tek tırnakla ver; çift tırnakta kabuk `$imagegen` sözünü siler. Kullanım hakkından düşer ([belge](https://learn.chatgpt.com/docs/image-generation?surface=cli)). Bağlama usulü [bölüm 16](16-connecting-gpt.md).
- **MCP bağlayıcısı:** Resim ya da 3B aracının Claude Code'a bağlanması ([belge](https://code.claude.com/docs/en/mcp)). Bağlamadan önce hangi izni istediğine bak.

Arayüz, HTML, SVG ve şema için dış araç gerekmez; Claude bunları kodla yazar.

## Çalıştığını nasıl anlarsın

- `approved/` içinden rastgele bir kare seç: istemini, referansını ve karar numarasını bir dakikada bulabilmelisin.
- Kullanıcıya giden son beş görsel sorusunun beşinde de kareler iletinin içinde miydi?
