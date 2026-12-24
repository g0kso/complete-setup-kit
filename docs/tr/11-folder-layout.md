# 11. Klasör düzeni

Sohbetler dosyayı aramakla vakit kaybetmesin diye her şeyin tek ve belli bir yeri vardır. Düzen altı köke ayrılır. Ayrı durmalarının nedeni şudur: biri `git` ile, biri eşitlemeyle taşınır, ötekiler hiç taşınmaz.

## Altı kök

| Kök | Ne durur | Nasıl taşınır |
|---|---|---|
| `<depo>` | Yalnız kod, test ve proje kuralları | `git` |
| `<plan>` | Durum, karar, kutu, brif, rapor | Eşitleme |
| `<ağaçlar>` | Sohbet başına bir çalışma ağacı | Taşınmaz, yeniden kurulur |
| `<kilit-kökü>` | Ağır iş kilidi, sıra, kapı betiği | Taşınmaz, her makinede ayrı |
| `<yöntem>` | Bu deponun kopyası: belgeler, şablonlar | `git` ya da elden; iki makinede aynı yolda |
| `<büyük-veri>` | Video, ham ölçüm, paket, döküm, yedek | Elden, özet karşılaştırılarak |

## Bütün ağaç

```
<depo>/
  CLAUDE.md                     her sohbetin okuduğu kurallar
  .claude/
    skills/<beceri>/SKILL.md    proje becerileri
    agents/<ajan>.md            alt ajan tanımları
  docs/COMMANDS.md              uzun komut açıklamaları
  <kaynak ve test klasörleri>

<plan>/
  STATUS.md                     ön kapı: şu an ne durumdayız
  PLAN.md                       işler, sıra, durum, değişiklik günlüğü
  DECISIONS.md                  numaralı kararlar
  SKILL-MAP.md                  hangi işte hangi beceri
  LOG.md                        tarihli günlük, yalnız sona eklenir
  USER-WORDS.md                 kullanıcının sözleri, aynen
  INBOX-PC-A.md                 PC-A'nın yazdığı kutu
  INBOX-PC-B.md                 PC-B'nin yazdığı kutu
  HEARTBEAT-PC-A.txt            "yaşıyorum" satırı, makine başına bir tane
  HANDOVER-<konu>.md            devir notları
  briefs/<iş>.md                sohbet açmadan önce yazılan brif
  reports/<iş>/                 rapor, hüküm, ölçüm tablosu, küçük görsel
  outgoing-PC-A/                PC-A'nın teslim ettiği paketler
  outgoing-PC-B/                PC-B'nin teslim ettiği paketler
  setup/                        iki makinenin kurulum notu ve betikleri
  archive/<yıl-ay>/             kapanan işlerin brif ve raporları

<ağaçlar>/<iş>/                 bir dal, bir sohbet
<ağaçlar>/gpt-<iş>/             GPT'nin çalıştığı ayrı kopya

<kilit-kökü>/
  gate.py
  queue/                        sıradaki ağır işler
  heavy-lock/                   yalnız kilit alınmışken vardır

<büyük-veri>/
  images/<iş>/                  prompts/ refs/ candidates/ approved/ IMAGES.md
  recordings/  measurements/  packages/  transcripts/  backup/
```

Hepsini ilk gün açma. [install.py](../../install.py) yalnız gerekenleri kurar: `STATUS.md`, `DECISIONS.md`, `SKILL-MAP.md`, kutu, `briefs/`, `reports/` ve kapı betiği. Ötekiler ilk ihtiyaçta açılır.

## Kurallar

- **Plan kod deposunun dışında durur.** Durum notu her kod dalında başka görünürse kimse doğrusunu bilemez. Dışarıda tek kopyası vardır ve commit beklemez.
- **Bir işin bütün izi aynı adla durur.** Brif `briefs/<iş>.md`, rapor `reports/<iş>/`, ağaç `<ağaçlar>/<iş>/`, dal `work/<iş>`. İşin adını bilen her parçasını bulur.
- **İş adı kısa ve düzdür:** sıra numarası ve konu, örneğin `014-login-form`. Türkçe karakter ve boşluk kullanılmaz; bazı araçlar takılır.
- **`STATUS.md` ön kapıdır.** Uzun metin taşımaz, yol gösterir. Bir dosyaya hiçbir yerden bağlantı yoksa o dosya kaybolmuş sayılır.
- **Ağır dosya plana girmez.** Eşitleme her makineye kopyalar. Raporda yalnız yolu ve özeti yazar.
- **Biten iş silinmez, `archive/` altına iner.** Silme kullanıcının sözüyle olur.
- **Yazma hakkı bellidir.** `STATUS.md`, `PLAN.md` ve `DECISIONS.md` dosyalarına yalnız ana organizatör; `reports/<iş>/` içinde raporu o işin sohbeti, hükmü bağımsız göz yazar.

## Claude Code'un kendi klasörleri

| Yol | Ne |
|---|---|
| `~/.claude/skills/` | O makinedeki bütün projelerin gördüğü beceriler |
| `~/.claude/agents/` | O makinedeki bütün projelerin gördüğü alt ajanlar |
| `~/.claude/projects/<proje>/memory/` | Kalıcı bellek; `MEMORY.md` dizini burada |
| `<depo>/.claude/` | Yalnız bu projenin becerileri, ajanları, ayarları |

Projeye özel beceri ve ajan `<depo>/.claude/` altında tutulup commit edilir. Böylece ikinci bilgisayara ve her çalışma ağacına kendiliğinden gider.

## Bir projeden çoğa

Birden çok proje varsa ortak bir kök altında her projeye bir `<plan>` klasörü açılır. Bütün projelerde geçen kural (model ve efor tablosu gibi) ortak kökte **tek** dosyada durur, projeler ona bağlanır. Kopyalanan kural iki hafta içinde ayrışır.

## Çalıştığını nasıl anlarsın

- Bir iş adını ver; sohbet brifi, raporu ve dalı arama yapmadan bulmalı.
- [health-check.py](../../templates/health-check.py) plan klasöründe `.git`, `.env` ya da çakışma kopyası bulmamalı.
