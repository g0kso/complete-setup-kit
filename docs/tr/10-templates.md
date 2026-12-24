# 10. Şablonlar

Şablonların Türkçesi `templates/tr/`, İngilizcesi `templates/en/` klasöründedir; betikler ortaktır. Çoğunu [install.py](../../install.py) yerine koyar (`--lang tr`). `<böyle>` yazan yer doldurulur. Uymayan bölüm "yok" ya da "uygulanmaz" diye yazılır; sessizce silinmez, çünkü okuyan eksik mi yoksa gereksiz mi olduğunu bilemez.

| Şablon | Ne zaman | Kim doldurur | Nereye |
|---|---|---|---|
| [project-CLAUDE.md](../../templates/tr/project-CLAUDE.md) | Proje başında bir kez | Kullanıcı ve organizatör | `<proje>/CLAUDE.md` |
| [status.md](../../templates/tr/status.md) | Proje başında; sonra her kayıtta | Organizatör | `<plan>/STATUS.md` |
| [decisions.md](../../templates/tr/decisions.md) | Proje başında; sonra her kararda | Ana organizatör | `<plan>/DECISIONS.md` |
| [inbox.md](../../templates/tr/inbox.md) | Proje başında; makine başına bir tane | Bütün sohbetler ekler | `<plan>/INBOX-<makine>.md` |
| [task-brief.md](../../templates/tr/task-brief.md) | Her sohbet açılmadan önce | Organizatör | `<plan>/briefs/<iş>.md` |
| [review-verdict.md](../../templates/tr/review-verdict.md) | Her inceleme sonunda | Bağımsız göz | `<plan>/reports/<iş>/` |
| [handover.md](../../templates/tr/handover.md) | Sohbet dolunca, rol değişince | Devreden | `<plan>/HANDOVER-<konu>.md` |
| [lesson.md](../../templates/tr/lesson.md) | Hata yaşanınca | İş sohbeti önerir, ders yazarı ekler | `<proje>-lessons` becerisi |
| [skill-map.md](../../templates/tr/skill-map.md) | İlk beceri kurulunca | Organizatör | `<plan>/SKILL-MAP.md` |
| [lock-line.md](../../templates/tr/lock-line.md) | Ağır iş kilidi kurulurken | Kilidi alan | `<kilit-klasörü>/owner.txt` |
| [gate.py](../../templates/gate.py) | Ağır iş kilidi kurulurken | Değişmeden kullanılır | `<kilit-kökü>/gate.py` |
| [first-messages.md](../../templates/tr/first-messages.md) | Her sohbet açılırken | Açan kişi | Yeni sohbetin ilk iletisi |
| [image-brief.md](../../templates/tr/image-brief.md) | Görsel üretilmeden önce | Organizatör; istemi üreten sohbet ekler | `<plan>/briefs/<iş>.md` |
| [gpt-task.md](../../templates/tr/gpt-task.md) | GPT'ye iş verilmeden önce | Organizatör ya da iş sohbeti | `<plan>/briefs/<iş>-gpt.md` |
| [skills/](../../templates/tr/skills/) | Proje başında bir kez | `install.py`; dersleri ders yazarı büyütür | `<depo>/.claude/skills/` |
| [agents/](../../templates/tr/agents/) | Proje başında bir kez | `install.py` | `<depo>/.claude/agents/` |
| [stignore.txt](../../templates/stignore.txt) | İkinci bilgisayar kurulurken | Kullanıcı | Eşitlenen klasörün kökü, `.stignore` |
| [backup.py](../../templates/backup.py) | İş sonu kaydında; haftada bir gerçekten yedek alır | Değişmeden kullanılır | Yerinden koşar |
| [health-check.py](../../templates/health-check.py) | Düzenli, iki makinede | Değişmeden kullanılır | Yerinden koşar |

## İyi brif

İş sohbeti senin bildiğini bilmez; yalnız brifi görür. Göndermeden önce şu beş soruya bak:

1. Bu brifi hiç bilmeyen biri okusa ilk komutunu yazabilir mi?
2. Bitti ölçüsünün her maddesi ölçülebilir mi?
3. Neyi **yapmayacağı** yazıyor mu?
4. Kullanıcının sözü aynen duruyor mu?
5. Denenip tutmayan yol yazıyor mu?

Brif uzunsa iş büyüktür. Metni kısaltmak yerine işi böl.

## İyi hüküm

- İlk satırdan karar anlaşılır.
- Yalnız ilk bölümü okuyan organizatör doğru karar verebilir.
- "Koşmadıklarım" boş değildir.
- Başka biri "yeniden üretme" bölümündeki komutla aynı sayıya ulaşır.

## İyi devir notu

- Yeni sohbet, eskisine soru sormadan ilk adımını atabilir.
- Doğrulanmamış bilgi ayrı başlıktadır.
- Dosya yolları açık, commit kimlikleri komut çıktısından kopyalanmıştır.

## Şablonu değiştirmek

Şablon da yaşar. Aynı bölüm üst üste birkaç işte boş kalıyorsa kaldır. Aynı bilgi teslimlerde sürekli eksik çıkıyorsa bölüm ekle. Değişikliği karar listesine tek satır yaz; yoksa sohbetler farklı biçimlerle çalışır.

## Paylaşmadan önce

Doldurulmuş şablon artık şablon değildir: kişi adı, yol, bilgisayar adı ve kullanıcı sözü taşır. Bu depoyu kendi projenden güncelleyip paylaşacaksan yalnız boş hâlini koy ve şunları ara: proje adı, kişi adları, e-posta, kullanıcı klasörü yolu, IP adresi, uzun rastgele dizgi, gerçek karar numarası, tarihli kutu satırı.
