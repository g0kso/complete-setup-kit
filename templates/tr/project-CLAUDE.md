# <proje>

<!-- Henüz kurmadığın parçanın satırını sil: kapı, dersler becerisi, COMMANDS.md. -->

<Tek cümle: ne, kimin için.> Plan ve durum: `<plan>/STATUS.md`. Ayrıntılı komutlar: `docs/COMMANDS.md` (baştan sona okuma, adını ara).

## Kırmızı çizgiler

- Silme, ödeme, hesap açma, yayınlama ve `git push` yalnız kullanıcının açık sözüyle.
- Gizli anahtar, `.env*` ve kişisel veri depoya girmez.
- Eşik, beklenen sonuç ve iddia test geçsin diye değişmez.
- Reddedilen işlem başka yoldan denenmez.
- <projeye özel>

## Kurallar

- `<denetim komutu>` her işin ilk ve son adımıdır. Kırmızıyken yeni iş başlamaz, "bitti" yazılmaz.
- Önce test, sonra kod.
- Kanıtı olmayan sonuç "doğrulanmadı" diye yazılır.
- Bir saniyeden uzun komuttan önce kapı: `python -I "<kilit-kökü>/gate.py" light <ad>`
- Ağır komut (denetim komutunun tamamı, derleme, ölçüm): önce kilit alınır, sonra `gate.py heavy <ad>`; bitince kilit bırakılır. Usul: `<yöntem>/docs/tr/04-heavy-work-lock.md`
- İşe başlarken ve teslimden önce `<proje>-lessons` becerisi. Brif için `write-brief`, inceleme için `review-branch`, kayıt için `save-record`.
- Bağımlılık yönü: <hangi katman hangisine bağlanır>
- Sürümler sabittir; yükseltme ayrı commit.

## Günlük komutlar

| Komut | Ne yapar |
|---|---|
| `<denetim komutu>` | <tip, biçim, test> |
| `<tek test komutu>` | |
| `<çalıştırma komutu>` | |

## Harita

| Klasör | Ne |
|---|---|
| `<klasör>` | |

## Sık düşülen tuzaklar

- <birden çok kez zaman kaybettiren şey ve doğrusu>
