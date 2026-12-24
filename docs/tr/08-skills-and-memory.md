# 8. Beceriler, dersler ve bellek

Claude'a bilgi dört yoldan ulaşır. Her birinin yeri ayrıdır; aynı bilgi iki yerde durursa biri eskir.

| Yer | Ne durur | Ne zaman okunur |
|---|---|---|
| Proje `CLAUDE.md` | Kırmızı çizgiler, günlük komutlar, tuzaklar, klasör haritası | Her sohbette, kendiliğinden |
| Beceri (skill) | Bir işin nasıl yapılacağı | İş gelince yüklenir |
| Kalıcı bellek | Kullanıcının tercihleri, düzeltmeleri, dosyadan anlaşılmayan durum | Dizini her sohbette, notu gerekince |
| Plan klasörü | Durum, kararlar, raporlar | Brif gösterince |

## Beceriler nerede durur

- Kullanıcı düzeyi: `~/.claude/skills/<ad>/SKILL.md`. O bilgisayardaki her sohbet görür.
- Proje düzeyi: `<proje>/.claude/skills/<ad>/SKILL.md`. Yalnız o klasörde açılan sohbet görür.

Beceriyi yanlış düzeye kurmak sessiz bir hatadır. Bizde kurulu beceriler uzun süre hiç kullanılmadı, çünkü kod sohbetleri başka klasörde açılıyordu. Kurduktan sonra, işin yapılacağı klasörde yeni bir sohbet açıp listede göründüğünü denetle. İki bilgisayar varsa ikisinde de bak.

Belgeler: [Claude Code belgeleri](https://code.claude.com/docs), "skills" bölümü.

## Hazır gelen beceriler

[install.py](../../install.py) bunları `<depo>/.claude/skills/` altına koyar. Kaynakları `templates/tr/skills/` içindedir.

| Beceri | Ne zaman | Ne yapar |
|---|---|---|
| `<proje>-lessons` | Her işin başında ve tesliminde | Yaşanmış hataları ve denetimlerini gösterir |
| `write-brief` | Yeni sohbet açmadan önce | Brif yazar, açılış iletisini hazırlar |
| `review-branch` | Dal teslim edilince | Bağımsız inceleme yapar, hüküm yazar |
| `save-record` | İş bitince ya da bağlam dolmadan | Kayıt sırasını uygular |

## Dışarıdan işe yarayanlar

Kullandığımız bütün herkese açık becerilerin listesi ve asıl adresleri: [beceri kataloğu](14-skill-catalog.md). Dosyaları bu depoda yok; asıl yerinden alınır. Aşağıdaki "Dışarıdan beceri alırken" kuralları hepsi için geçerlidir.

Çok beceri kurmak iyi değildir. Benzer iki beceri aynı işte yarışır; alan başına bir tane seç, haritaya yaz.

## Beceri haritası

Kurulu beceri kendiliğinden kullanılmaz. Hangi işte hangisinin yükleneceği önceden yazılır ([şablon](../../templates/tr/skill-map.md)):

| İş alanı | Beceriler (yükleme sırasıyla) | Hedef sürüm | Kaynak | Hangi makinede kurulu |
|---|---|---|---|---|
| Her iş | `<proje>-lessons` | | proje içi | `<makineler>` |
| Kod okuma | `<kod haritası becerisi>` | `<sürüm>` | `<resmî bağlantı>` | `<makineler>` |
| `<alan>` | `<beceri>` | `<sürüm>` | `<resmî bağlantı>` | `<makineler>` |

Usul:

1. **Brifte.** Organizatör brifin başına `Beceriler:` satırını haritadan yazar. İş birden çok alana değiyorsa hepsinin kümesi yazılır.
2. **İş başında.** Sohbet ilk karardan önce becerileri yükler. Yalnız gereken bölümü okur.
3. **Teslimde.** `Yüklenen beceriler:` satırı yazılır; yüklenmeyen varsa nedeni de.
4. **İncelemede.** İki satır karşılaştırılır. "Yükledim" sözü yetmez, dökümdeki beceri çağrısına bakılır.
5. **Yeni beceri.** Haritada satırı olmayan beceri kurulmuş sayılmaz.

Yüklemek kullanmak değildir. Kod haritası becerisini yükleyip hiç sorgu koşmamak, yüklememekle aynıdır.

## Dışarıdan beceri alırken

- Yalnız asıl deposundan ve belirli bir sürümden al. "Geliştirilmiş" kopyalardan kaçın.
- Kurmadan önce dosyaları oku: betik, ağ çağrısı, çalıştırılabilir dosya var mı?
- Lisansına bak. Kendi depona kopyalayacaksan lisans izin vermeli; vermiyorsa yalnız adını ve bağlantısını yaz.
- Eski sürüme göre yazılmış beceri yanlış yol gösterebilir. Hedeflediği sürümü haritaya yaz.

## Dersler becerisi

Yaşanmış hatalar tek bir beceride toplanır: `<proje>-lessons`. Her iş bununla başlar, teslimden önce bir kez daha bakılır. Her ders üç satırdır ([şablon](../../templates/tr/lesson.md)):

- **HATA:** ne oldu, ne zaman, kanıt dosyası.
- **KURAL:** bundan sonra ne yapılır.
- **NASIL YAKALANIR:** kuralın çiğnendiğini gösteren, çalıştırılabilir denetim.

Üçüncü satır en önemlisidir. Denetimi olmayan ders iyi niyettir ve unutulur.

Dosyanın başında "işin → okunacak dersler" tablosu bulunur. Böylece sohbet hepsini değil, kendi alanını okur.

Ekleme usulü:

1. İş sohbeti teslimine `## DERS` bölümü yazar. Hata yoksa "yok" der.
2. Dersler dosyasına **tek** sohbet yazar; ötekiler önerir.
3. Ders olması için hata gerçekten yaşanmış, kanıtlı ve başka işte tekrarlanabilir olmalıdır. Tek seferlik kusur ders değil, hata kaydıdır.
4. Aynı kökten gelen hata yeni ders açmaz, var olana eklenir.
5. Dosya uzayınca (başlangıç: 150 satır) benzer dersler birleştirilir ve eski örnekler ayrı dosyaya iner.

## Proje CLAUDE.md düzeni

Her sohbet bu dosyayı okur, bu yüzden her satırı pahalıdır. Hedef bir iki ekrandır ([iskelet](../../templates/tr/project-CLAUDE.md)).

1. **Bir cümlelik tanım** ve planın yeri.
2. **Kırmızı çizgiler.** Kullanıcının sözü olmadan yapılmayacaklar.
3. **Kurallar.** Test önce, bağımlılık yönü, sürüm sabitleme.
4. **Günlük komutlar.** Komut ve tek satır açıklama. Ayrıntı ayrı dosyada; sohbet oraya adını arayarak bakar.
5. **Harita.** Klasör ve ne olduğu.
6. **Sık düşülen tuzaklar.** Birden çok kez zaman kaybettirmiş olanlar.

Komut ya da mimari değişince aynı commit'te güncellenir. Tarihçe, durum ve karar metni buraya girmez.

## Kalıcı bellek

Claude Code proje başına bir bellek klasörü tutabilir. Düzeni:

- **Bir dosya, bir bilgi.** Kısa ad ve tek satır açıklama taşır.
- **`MEMORY.md` yalnız dizindir.** Her not için tek satır: başlık ve ne zaman lazım olduğu. İçerik buraya yazılmaz, yoksa dizin her sohbeti ağırlaştırır.
- Düzeltme notlarında üç parça bulunur: kural, **neden**, nasıl uygulanır. Nedeni olmayan kural ilk istisnada yanlış uygulanır.
- Kullanıcının sözü ile senin yorumun ayrı yazılır.
- "Dün", "gelecek hafta" yerine tarih yazılır.
- Yazmadan önce aynı konuda not var mı diye bakılır; varsa o güncellenir. Yanlış çıkan not silinir.
- Depodan okunabilen bilgi, parola, anahtar ve başka sistemden gelen veri belleğe yazılmaz.

Bellek o anı anlatır. Nottaki dosya, komut ya da sayı kullanılmadan önce hâlâ geçerli mi diye bakılır. Bellek makineye özeldir; iki bilgisayarda ortak olması gereken kural belleğe değil, CLAUDE.md'ye ya da plan klasörüne yazılır. Belleği iki yönlü eşitleme: iki makine `MEMORY.md` dizinine aynı anda yazınca çakışma kopyası çıkar.

## Çalıştığını nasıl anlarsın

- Son on işin dökümünde brifteki becerilerin gerçekten çağrıldığını say.
- Aynı hata ikinci kez olduysa dersin "nasıl yakalanır" satırı ya yoktur ya da koşulmamıştır.
