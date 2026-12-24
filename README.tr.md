# Complete Setup Kit

### Claude Code için tam kapsamlı kurulum seti: çok sohbet, iki bilgisayar, tek kule

[English](README.md) · **Türkçe**

**Bir projeyi çok sayıda Claude Code sohbetiyle yürütmek için gereken her şey: beceriler, alt ajanlar, kayıt, yedek, ikinci bilgisayar ve GPT.** Çekirdeği tek komutla kurulur.

| Sette ne var | |
|---|---|
| **Tek komutla kurulan** | 4 beceri, 4 alt ajan, `CLAUDE.md` iskeleti, durum, karar ve gelen kutusu dosyaları, beceri haritası, ağır iş kapısı |
| **Çalıştırmaya ya da kopyalamaya hazır** | doğrulanan yedek, sağlık denetimi, 9 sohbet türü için ilk ileti, brif, inceleme ve görsel şablonları |
| **Rehberle kurulan** | ortak dosya, klavye ve fareyle ikinci bilgisayar; ikinci göz olarak GPT (Codex); bağlantılarıyla 132 herkese açık beceri |
| **Anlatılan** | 16 kısa bölüm, İngilizce ve Türkçe |

Tek sohbet kolaydır. Altı sohbet olunca ikisi aynı dosyayı değiştirir, biri dünkü plana göre çalışır, biri testleri koşmadan "bitti" der, beklediğin ölçüm de başka bir sohbet derleme başlattığı için bozulur.

Sorun sohbetlerde değil. Kulede kimse yok. Bu set o kuledir: bir projede çok sohbeti, bir ya da iki bilgisayarda birlikte çalıştıran roller, dosyalar, beceriler ve küçük betikler.

```
                      SEN                 havayolunun sahibi, son söz sende
                       |
                      KULE                tek organizatör sohbet: karar verir, kod yazmaz
                 /     |     \
              uçuş    uçuş    uçuş        tek sohbet, tek iş, kendi dalı
                 \     |     /
                      PİST                aynı anda tek ağır iş
                       |
                    DENETİM               işi yazmamış bir sohbet
                       |
                    ANA DAL
```

## Havaalanı nasıl işliyor

| Havaalanında | Burada | Dosya ya da klasör |
|---|---|---|
| Kule | Organizatör sohbet. Numaralı karar verir | `DECISIONS.md` |
| Uçuş planı | Sohbetin işe başlamadan aldığı brif | `briefs/` |
| Uçuş | Kendi dalı ve klasörü olan iş sohbeti | git worktree |
| Telsiz | Bilgisayar başına bir gelen kutusu, ileti başına tek satır | `INBOX-PC-A.md` |
| Pist | Ağır işin kilidi: test, derleme, ölçüm | `heavy-lock/` |
| Bekleme turu | Kilidin önündeki sıra | `queue/` |
| Denetim | Bağımsız sohbet: ALINIR, ŞARTLI ya da ALINMAZ | `reports/` |
| Uçuş defteri | Yeni sohbetin okuyup sürdürdüğü durum | `STATUS.md` |
| Kara kutu | Alınırken doğrulanan yedek | `backup.py` |
| Olay raporları | Yaptığımız hatalar ve her birinin bıraktığı kural | [bölüm 9](docs/tr/09-mistakes.md) |
| İkinci havaalanı | Öteki bilgisayarın | [bölüm 13](docs/tr/13-two-computer-setup.md) |

Havaalanı yalnız fikri akılda tutmak için. Bölümlerde düz sözler geçer: organizatör, iş sohbeti, kilit, kayıt.

## Önce ve sonra

| Kule yokken | Kule varken |
|---|---|
| İki sohbet aynı dosyayı değiştirir | Her işin yazabileceği dosyalar bellidir, dalı ayrıdır |
| "Bitti" denir, kimse bakmaz | "Yapıldı" ile "doğrulandı" ayrı sözdür; kanıt test satırıdır |
| Kodu yazan sohbet kendi işini onaylar | Hükmü o kodu yazmamış bir sohbet verir |
| Ölçümün ortasında derleme başlar | `gate.py` ağır işten önce `OPEN` ya da `CLOSED` der |
| Bağlam dolar, plan kaybolur | Yeni sohbet `STATUS.md` dosyasını okur, sürdürür |
| Her işi en pahalı model yapar | Toplama, yapma ve karar ayrı modellere gider |

## Bir iş, baştan sona

1. Ne istediğini organizatöre söylersin.
2. `/write-brief` bunu uçuş planına çevirir: amaç, yazılabilecek dosyalar, ölçülebilir bitiş, model.
3. Yeni bir sohbet işi kendi dalında yapar. Testlerden önce kapıya sorar.
4. Kutuya tek satır, rapora da **doğrulamadığı** şeyleri yazar.
5. Başka bir sohbet `/review-branch` ile bakar, hükmü yazar.
6. Dal birleştirilir, `/save-record` defteri günceller.

## İçinde ne var

| Parça | Nerede |
|---|---|
| Tek komutluk kurucu; var olan dosyanın üstüne yazmaz | [install.py](install.py) |
| Dört hazır beceri: kayıt, brif, dal inceleme, dersler | [templates/skills/](templates/tr/skills/) |
| Dört alt ajan: yazan, inceleyen, hafif inceleyen, test koşan | [templates/agents/](templates/tr/agents/) |
| Dokuz sohbet türü için hazır ilk ileti | [first-messages.md](templates/tr/first-messages.md) |
| İki bilgisayar: Syncthing, Deskflow, kod teslimi, adım adım | [bölüm 13](docs/tr/13-two-computer-setup.md) |
| Betikler: ağır iş kapısı, sağlık denetimi, doğrulanan yedek | [gate.py](templates/gate.py), [health-check.py](templates/health-check.py), [backup.py](templates/backup.py) |
| Hangi işin hangi adımı hangi modelde | [bölüm 7](docs/tr/07-models-and-effort.md) |
| Kullandığımız bütün herkese açık beceriler, asıl bağlantılarıyla | [bölüm 14](docs/tr/14-skill-catalog.md) |
| Görsel üretme, sürüm, onay ve arşiv düzeni | [bölüm 15](docs/tr/15-images.md) |
| GPT'yi (Codex) ikinci göz ve ek kol olarak bağlama | [bölüm 16](docs/tr/16-connecting-gpt.md) |
| Yaşanmış yöntem hataları ve kuralları | [bölüm 9](docs/tr/09-mistakes.md) |

## Kime

- Tek başına çalışan, ama aynı anda birkaç sohbete iş verdiren kişiye.
- Sohbetleri birbirinin işini bozan, eski bilgiyle çalışan ya da "bitti" deyip bitirmemiş olan kişiye.
- İkinci bir bilgisayarı işe katmak isteyen kişiye.

Tek sohbetle biten küçük bir işin varsa bu düzene ihtiyacın yok. Yalnız [proje CLAUDE.md iskeletini](templates/tr/project-CLAUDE.md) ve [kayıt sırasını](docs/tr/05-record-keeping.md) al.

## Beş temel fikir

1. **Karar tek yerden çıkar.** Sohbetler iş yapar, öneri getirir. Bağlayıcı kararı tek bir organizatör verir ve numaralar.
2. **Sohbet unutur, dosya kalır.** Durum, karar ve teslim dosyaya yazılır. Yeni açılan sohbet yalnız dosyaları okuyarak devam edebilmelidir.
3. **Yazan incelemez.** Her değişikliğe, onu yazmamış bir sohbet bakar.
4. **"Yapıldı" ile "doğrulandı" ayrı sözlerdir.** Kanıtı olmayan iş "doğrulanmadı" diye yazılır.
5. **Makine ortak maldır.** Ağır iş sıraya girer; ölçüm sürerken kimse makineyi yormaz.

## Hızlı kurulum

**Gerekenler:** Claude Code, Git 2.38 ya da üstü, Python 3. Windows'ta Git Bash de gerekir (Git ile gelir). Bu sıra tek bilgisayar içindir; ikinci bilgisayarı düzen oturduktan sonra [bölüm 13](docs/tr/13-two-computer-setup.md) ile ekle.

1. **Dört yer seç.** `<yöntem>`: bu deponun kopyası; kalıcı bir yerde dursun, kurulan dosyalar ona yol verir. `<depo>`: projen. `<plan>`: durum, karar, kutu ve raporlar; deponun dışında yeni bir klasör. `<kilit-kökü>`: ağır iş kilidinin yeri; deponun ve eşitlenen klasörlerin dışında.
2. **Önce dene.** Komut ne yazacağını listeler, hiçbir şey yazmaz (macOS ve Linux'ta `python3`):

   ```bash
   cd "<yöntem>"
   python -I install.py --name my-app --machine PC-A --repo "<depo>" --plan "<plan>" --lock "<kilit-kökü>" --backup "<yedek>" --lang tr
   ```

   `<yedek>` başka bir diskteki klasördür; henüz yoksa `--backup` yazma.

3. **Kur.** Aynı komutu `--apply` ile koş. Var olan dosyaya dokunmaz; projede zaten `CLAUDE.md` varsa [iskeletten](templates/tr/project-CLAUDE.md) gerekeni içine kendin ekle.
4. **CLAUDE.md'yi doldur.** Önce kırmızı çizgiler, sonra denetim komutun. Kurmadığın parçanın satırını sil. Sonra commit et; commit edilmeyen dosya ayrı çalışma ağaçlarında bulunmaz.
5. **Kapıyı dene.** `python -I "<kilit-kökü>/gate.py" light deneme` komutu `OPEN` demeli. `heavy-lock` klasörünü elle açma: onun varlığı "kilit alındı" demektir.
6. **Klasörlere erişim ver.** `<plan>`, `<kilit-kökü>` ve `<yöntem>` projenin dışındadır, sohbet izin sorar. Yalnız bu üçünü, yedek klasörü verdiysen onu da ekle: `claude --add-dir "<plan>" "<kilit-kökü>" "<yöntem>"` ya da ayarlarda `permissions.additionalDirectories`. İzinleri topluca kapatma.
7. **Organizatörü aç.** Projede yeni sohbet; [ilk iletisi](templates/tr/first-messages.md) hazır. `/` yazınca `save-record`, `write-brief` ve `review-branch` görünmeli.
8. **İlk işi ver.** Organizatör `write-brief` ile brif yazar, iş ayrı bir sohbette yürür, üçüncü bir sohbet `review-branch` ile inceler. Hüküm ALINIR ise dal birleştirilir, `save-record` ile kaydedilir.

Bu çalışınca sırayla ekle: ağır iş sırası, dersler, beceri haritası, takip sohbeti, GPT, ikinci bilgisayar. Hepsini ilk gün kullanma; her parça, yokluğunun yarattığı bir sorunu çözer.

## Klasör haritası

| Yol | Ne |
|---|---|
| [docs/01-architecture-and-roles.md](docs/tr/01-architecture-and-roles.md) | Roller, kim neye karar verir, "baş tektir" |
| [docs/02-communication.md](docs/tr/02-communication.md) | Gelen kutusu, karar numarası, durum dosyası, devir |
| [docs/03-two-computers.md](docs/tr/03-two-computers.md) | Dosya eşitleme, tek klavye ve fare, iş bölümü, kod teslimi |
| [docs/04-heavy-work-lock.md](docs/tr/04-heavy-work-lock.md) | Ağır ve hafif iş, kilit, sıra, kapı betiği |
| [docs/05-record-keeping.md](docs/tr/05-record-keeping.md) | İş sonu kaydı, ara kayıt, döküm, arşiv, yedek |
| [docs/06-review-and-scanning.md](docs/tr/06-review-and-scanning.md) | Tam tarama, bağımsız inceleme, hüküm dosyası |
| [docs/07-models-and-effort.md](docs/tr/07-models-and-effort.md) | Hangi iş hangi modelde, efor, kullanım hakkı |
| [docs/08-skills-and-memory.md](docs/tr/08-skills-and-memory.md) | Beceri haritası, dersler, CLAUDE.md, kalıcı bellek |
| [docs/09-mistakes.md](docs/tr/09-mistakes.md) | Yaşanmış yöntem hataları ve kuralları |
| [docs/10-templates.md](docs/tr/10-templates.md) | Hangi şablon ne zaman, nasıl doldurulur |
| [docs/11-folder-layout.md](docs/tr/11-folder-layout.md) | Bütün klasör ağacı, neyin nerede durduğu |
| [docs/12-opening-chats.md](docs/tr/12-opening-chats.md) | Sohbet türleri, açma sırası, devir, kapatma |
| [docs/13-two-computer-setup.md](docs/tr/13-two-computer-setup.md) | İkinci bilgisayarı adım adım kurma |
| [docs/14-skill-catalog.md](docs/tr/14-skill-catalog.md) | Beceri kataloğu ve kurulumu |
| [docs/15-images.md](docs/tr/15-images.md) | Görsel brifi, klasör, seçim, kabul, ücretli araç |
| [docs/16-connecting-gpt.md](docs/tr/16-connecting-gpt.md) | GPT'yi bağlama, iş verme, sınama |
| [templates/](templates/) | Şablonlar, beceriler, alt ajanlar, betikler |

## Sözlük

| Söz | Anlamı |
|---|---|
| Kullanıcı | Projenin sahibi olan insan. Son söz onundur. |
| Organizatör | İşi dağıtan ve karar veren sohbet. Kod yazmaz. |
| İş sohbeti | Tek bir işi yapan sohbet. |
| Bağımsız göz | İşi yazmamış, yalnız inceleyen sohbet. |
| Karar | Organizatörün numaralayıp yazdığı bağlayıcı cümle. |
| Hüküm | Bağımsız gözün inceleme sonucu: ALINIR, ŞARTLI ya da ALINMAZ. |
| Birleştirme kolu | Dalları ana dala alan sohbet. |
| Taban | İşin üstüne kurulduğu commit; dalın ayrıldığı yer. |
| Uç | Dalın son commit'i. |
| Birleşim ucu | Alınan dalların toplandığı güncel commit. |
| Kilit | Ağır işin makineyi tuttuğunu gösteren klasör (`heavy-lock`). Varsa kilit alınmıştır. |
| Yöntem klasörü | Bu deponun bilgisayarındaki kopyası (`<yöntem>`). |
| Çalışma ağacı | Aynı deponun, kendi dalı olan ayrı klasörü (git worktree). |
| Kilit kökü | Kilidin, sıranın ve kapı betiğinin durduğu klasör. Hep vardır. |

## Neyi denedik, neyi denemedik

- **Denendi:** Kurucu, kapı, sağlık denetimi ve yedek, geri yükleme dahil, Windows'ta geçici klasörlerde koşuldu. Betikleri yazmamış bir sohbet onları bozmaya çalıştı; buldukları düzeltildi.
- **Denendi:** Beceri kataloğundaki bütün bağlantılar 24 Aralık 2026'da açılıyordu.
- **Denenmedi:** macOS ve Linux. Codex komutları resmî belgeye göre yazıldı, bu depo için koşulmadı.
- **Ölçülmedi:** Seni ne kadar hızlandıracağı. Sayımız yok, o yüzden sayı vermiyoruz.

## Uyarlarken

- Dosya adları ve sayılar (15 dakika, yüzde 60 gibi) başlangıç değeridir. Kendi projende ölç, değiştir.
- `bash` diye işaretli komutlar Git Bash, `powershell` diye işaretli olanlar PowerShell içindir.
- `<böyle>` yazan her yer senin dolduracağın yerdir.
- Claude Code'un komutları ve ayarları değişir. Güncel bilgi: [Claude Code belgeleri](https://code.claude.com/docs).

## Lisans

[MIT](LICENSE): kullan, değiştir, paylaş; lisans metnini koru. Bölüm 14'teki beceriler yazarlarına aittir, kendi lisansları vardır.

Bu bağımsız bir çalışmadır; Anthropic'in ya da OpenAI'nin ürünü değildir ve onlarla bağı yoktur.
