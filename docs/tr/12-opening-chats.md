# 12. Sohbet açma

Sohbet açmak kolaydır; doğru sohbeti doğru bilgiyle açmak iş ister. Bu bölüm sırayı, her türün ilk iletisini ve kapanışı anlatır. Hazır iletiler: [first-messages.md](../../templates/tr/first-messages.md).

## Önce sor: ayrı sohbet gerekiyor mu

- Birkaç araç çağrısıyla bitecekse açma, olduğun yerde yap.
- Sonucu bu turda lazımsa alt ajan kullan.
- Kendi dalı, teslimi ya da kullanıcıyla konuşması olacaksa ayrı sohbet aç.
- Aynı konunun devamıysa eski sohbete ver. Bağlamı dolmuşsa devir notuyla yenisini aç.

## Açma sırası

1. **Brif.** `<plan>/briefs/<iş>.md` yazılır. Brifsiz sohbet açılmaz.
2. **Çakışma.** Bu işin dosyalarına başka sohbet yazıyor mu? Yazıyorsa sıraya konur.
3. **Yer.** Kod yazacaksa kendi çalışma ağacı. Yalnız okuyacaksa ağaç gerekmez.
4. **Ad, model, efor.** Üçü de açık yazılır.
5. **İlk ileti.** Brifin yolu verilir, brif iletiye yapıştırılmaz. Dosya tek, güncel ve sonradan okunabilir kalır.
6. **Açılış denetimi.** Sohbet ilk işinde model ve eforunu, klasörünü, dalını ve taban commit'ini söyler. Brifle uyuşmuyorsa durur.
7. **Kayıt.** Organizatör `STATUS.md` içindeki "Süren işler" tablosuna satır ekler.

Terminalden:

```bash
cd <depo>
git worktree add -b work/<iş> <ağaçlar>/<iş> <taban>
cd <ağaçlar>/<iş>
claude --name "<iş> · yapım" --model opus --effort high --add-dir "<plan>" "<kilit-kökü>" "<yöntem>"
```

`claude --worktree <iş>` aynı işi kısa yoldan yapar; ağacı `<depo>/.claude/worktrees/` altına, dalı `worktree-<iş>` adıyla kurar. Masaüstü uygulamasında klasör, model ve efor yeni sohbet ekranından seçilir. Yeni ağaçta bağımlılıklar yoktur; ilk iş onları kurmaktır.

## Sohbet türleri

| Tür | Ad örneği | Model, efor | Ağaç | Ömrü |
|---|---|---|---|---|
| Organizatör | `ORG · <proje>` | karar, `high` | yok | Uzun; bağlam yarıya gelince devreder |
| İş | `014-login-form · yapım` | yapım, `high` | kendi | İş bitene kadar |
| Bağımsız göz | `014-login-form · inceleme` | yapım, `xhigh` | ayrı, geçici | Hükme kadar |
| Birleştirme kolu | `BİRLEŞTİRME · <proje>` | yapım, `high` | birleşim ağacı | Uzun |
| Tarama | `TARAMA · <konu>` | basit, `high` | yok | Rapora kadar |
| Takip | `TAKİP · <proje>` | basit, `medium` | yok | Uzun |
| Kutu izleyici | `KUTU · <makine>` | basit, `low` | yok | Belirlenen saate kadar |

Ad, kullanıcının listede gözle aradığı şeydir. Önce iş, sonra rol yazılır. "Yeni sohbet 7" adıyla sohbet bırakılmaz.

## Kim açar

- Yeni işi organizatör açar ya da kullanıcıya hazır iletiyi verir.
- İş sohbeti kendi başına yeni sohbet açmaz; ihtiyacı kutuya yazar.
- Bağımsız gözü, işi yazan sohbet açmaz. Açarsa ona kendi görüşünü de taşır.
- Bir sohbet başka sohbeti başlatırsa, açılan sohbetin gerçek model ve eforuna bakılır. İstenen efor uygulanmamış olabilir.

## Aynı anda kaç sohbet

Sayıyı makine değil, **senin takip edebildiğin** belirler.

- Başlangıç: bir organizatör, iki iş, bir göz.
- Kutuda cevapsız satır birikiyorsa yeni sohbet açma; önce biriken kapanır.
- Yan yana iki iş yalnız dosyaları ayrıysa açılır. Aynı dosyada iki sohbet hızlandırmaz, birleştirmede geri alınır.
- Ağır testler zaten sıraya girer ([bölüm 4](04-heavy-work-lock.md)). Sohbet sayısı testi hızlandırmaz.

## Süren sohbete söz söylemek

- Küçük düzeltme aynı sohbete yazılır. Kapsamı değiştiren söz önce brife işlenir, sonra sohbete "brif değişti, şu bölümü oku" denir.
- "Dur" iletisi, sohbet cevap verene kadar durdurulmuş sayılmaz. Sohbet uzun bir komutun içindeyse iletiyi sonra görür.
- Bir sohbetten ötekine giden bilgi kutu satırı ve dosya yoluyla gider. Kopyala yapıştır ile taşınan metin eskir.

## Devir

Bağlam yüzde 60 dolunca (organizatörde yarısında) ya da rol değişince:

1. Eski sohbet [devir notunu](../../templates/tr/handover.md) yazar, elindeki işi commit eder.
2. Yeni sohbet devir notunun yoluyla açılır.
3. Yeni sohbet ilk iletisinde "şu an, sıradaki adım, bilmediğim" diye üç satır yazar.
4. Eski sohbet bunu doğrular ve durur. İki sohbet aynı anda aynı rolü taşımaz.

## Kapatma

Teslim alındı, açık maddeler başka bir işe bağlandı, `STATUS.md` güncellendi: ancak o zaman arşivlenir. Ayrıntı: [bölüm 5, "Biten sohbet"](05-record-keeping.md).

## Çalıştığını nasıl anlarsın

- Sohbet listesine bakınca her birinin işini ve rolünü adından söyleyebiliyorsun.
- Açılan sohbetin ilk iletisi soru değil, doğru dalda koşan ilk komuttur.
