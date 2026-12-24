# 13. İki bilgisayarın kurulumu

[Bölüm 3](03-two-computers.md) neden ve kuralları anlatır; burası sırayla ne yapacağını. Makineler `PC-A` (ana) ve `PC-B` (yardımcı). Yaklaşık bir saat ayır. Program kurma ve izin ekranlarını kullanıcı onaylar; Claude hazırlar, denetler.

## 0. Başlamadan

- İki makine aynı güvenilen yerel ağda olsun.
- PC-A'daki düzen tek başına çalışıyor olsun. Çalışmayan düzeni ikiye bölmek sorunu ikiye katlar.
- **Dört yol iki makinede aynı olsun:** `<depo>`, `<plan>`, `<kilit-kökü>`, `<yöntem>`. Kurulan CLAUDE.md ve beceriler bu yolları açık yazar; farklı olursa PC-B'de kapı ve şablonlar bulunamaz. Kullanıcı adları farklıysa yolları kullanıcı klasörünün dışında seç.
- PC-B'ye kendi klavyesini bir süre takılı bırak.

## 1. PC-B'ye araçlar

Git, Python 3, Claude Code ve projenin kendi araçları, PC-A ile **aynı sürümde**. Sürümler farklıysa bir makinede geçen test ötekinde düşer. Claude Code'a PC-B'de ayrıca giriş yapılır; oturum ve kimlik dosyası kopyalanmaz. Bu yöntem deposunu da PC-B'de aynı `<yöntem>` yoluna koy.

## 2. Syncthing

1. İki makineye [Syncthing](https://syncthing.net) kur, çalıştır. Yönetim sayfası yalnız o makineden açılır: `127.0.0.1:8384`. Bu adresi ağa açma.
2. PC-A'da "Uzak cihaz ekle", PC-B'nin cihaz kimliğini gir. PC-B'de gelen isteği onayla. Kimliği herkese açık yere yazma.
3. İstersen yalnız ev ağında kalsın: ayarlarda küresel keşif ve aktarma (relay) kapatılır.
4. Güvenlik duvarı sorarsa izin **yalnız özel ağ** için ve yalnız bu program için verilir. Syncthing 22000 (TCP, UDP) ve 21027 (UDP) kapılarını kullanır. Bu izni vermek kullanıcının kararıdır.
5. **Paylaşmadan önce** iki makinede de dışarıda bırakma listesini kur: [stignore.txt](../../templates/stignore.txt), eşitlenecek her klasörün köküne `.stignore` adıyla. Klasör paylaşılınca tarama hemen başlar; sonradan eklenen liste, karşıya geçmiş anahtarı geri almaz.
6. PC-B'deki `<plan>` klasörü boş başlasın (yalnız `.stignore`). İki dolu klasörü birleştirme.
7. Klasörleri ekle:

| Klasör | PC-A | PC-B |
|---|---|---|
| `<plan>` | Gönder ve al | Gönder ve al |
| `<plan>/outgoing-PC-A` | Yalnız gönder | Yalnız al |
| `<plan>/outgoing-PC-B` | Yalnız al | Yalnız gönder |
| `~/.claude/skills`, `~/.claude/agents` | Yalnız gönder | Yalnız al |

   `outgoing-` klasörleri ayrı eşitlendiği için `<plan>` listesinde dışarıda kalır. PC-B'de zaten kendi becerileri varsa önce kopyasını al.
8. `<plan>` için iki tarafta dosya sürümlemesini aç ("Basit", 5 sürüm). Yanlış silinen notu geri getirir. Yalnız öteki makineden gelen değişiklikte çalışır; kendi sildiğini saklamaz, yedek yerine geçmez.
9. İki tarafta da "Güncel" yazana kadar bekle. PC-B'de `STATUS.md` görünmeden sonraki adıma geçme.
10. Açılışta kendiliğinden başlasın mı, kullanıcı seçer.

Beceriler projeye özelse eşitlemeye gerek yoktur; `<depo>/.claude/` içinde commit edilir ve `git` ile gelir.

**Basılmayacak iki düğme:** "Override Changes" ve "Revert Local Changes". Bir tarafın dosyalarını toptan değiştirir ya da siler. Önce farkın nedeni bulunur.

## 3. PC-B'nin kutusu ve kapısı

PC-B'de, eşitleme bittikten sonra. Yalnız kendi kutusunu ve kapı betiğini kurar; `STATUS.md` gelmemişse durur.

```bash
cd "<yöntem>"
python -I install.py --name <proje> --machine PC-B --plan "<plan>" --lock "<kilit-kökü>" --lang tr
python -I install.py --name <proje> --machine PC-B --plan "<plan>" --lock "<kilit-kökü>" --lang tr --apply
```

## 4. Eşitlemeyi sına

- PC-A kutusuna satır yazar, PC-B kutusuna `OKUDUM` yazar. Sonra tersi.
- PC-B'de `outgoing-PC-A` içine deneme dosyası koy; PC-A'da görünmemeli. Sonra dosyayı kaldır.
- Bir makineyi uyut, ötekinde satır yaz, uyandır. Satır gelmeli, `sync-conflict` dosyası oluşmamalı.
- `python -I "<yöntem>/templates/health-check.py" "<plan>"` iki makinede de hatasız bitmeli.

## 5. Depoyu PC-B'ye taşı

PC-A'da (Git Bash):

```bash
cd <depo>
git status --short
git bundle create <plan>/outgoing-PC-A/start.bundle --branches --tags HEAD
cd <plan>/outgoing-PC-A && sha256sum start.bundle > start.bundle.sha256
```

PC-B'de:

```bash
cd <plan>/outgoing-PC-A && sha256sum -c start.bundle.sha256
git clone -b <ana dal> start.bundle <depo>
git -C <depo> status -sb
git -C <depo> rev-parse HEAD
```

Dal adı `<ana dal>`, son satır PC-A'daki uçla aynı olmalı. `--all` yerine bu seçenekler kullanılır, çünkü `--all` rafa kaldırılmış işi (stash) de taşır. Sonra bağımlılıklar kurulur ve denetim komutu bir kez baştan sona koşar. Kırmızı varsa iş başlamadan adıyla yazılır; yoksa ilk iş sohbeti eski bir kusuru kendi hatası sanır. Süren işlerin teslimi [bölüm 3](03-two-computers.md) "Kod teslimi" ile yürür.

## 6. Tek klavye ve fare

1. İki makineye [Deskflow](https://github.com/deskflow/deskflow) kur. Klavyenin takılı olduğu makine sunucu, öteki istemci.
2. Sunucuda ekran yerleşimini gerçek masadaki gibi diz: PC-B sağdaysa sağa.
3. İstemciye sunucunun adını yaz, ilk bağlantıda iki taraftaki parmak izini karşılaştırıp onayla. Şifreleme açık kalsın.
4. Pano paylaşımına boyut sınırı koy.

| Belirti | Önce bak |
|---|---|
| Fare hiç geçmiyor | Scroll Lock açık mı? Fareyi bir ekrana kilitler |
| Kopyalamadan sonra takılıyor | Panoda büyük görsel mi var? |
| Yalnız bazı pencerelerde çalışmıyor | Pencere yönetici olarak mı açık? O an makinenin kendi faresini kullan |
| Süreç var, bağlantı yok | İki tarafın günlüğü; güncellemeden sonra güvenlik duvarı kuralı |

## 7. İkinci makinenin düzeni

1. PC-B'de yerel organizatör sohbeti açılır; hazır iletisi [first-messages.md](../../templates/tr/first-messages.md) içindedir.
2. İlk iş küçük ve zararsız olur: bir inceleme. Kutu, dal, paket ve özet zinciri baştan sona bir kez döner.

## 8. Yaşıyorum satırı

Her makinede, kullanıcının kurduğu bir zamanlayıcı on dakikada bir koşar:

```bash
python -I "<yöntem>/templates/health-check.py" "<plan>" --beat PC-A    # PC-A üstünde
python -I "<yöntem>/templates/health-check.py" "<plan>" --beat PC-B    # PC-B üstünde
```

Betik kendi `HEARTBEAT-<makine>.txt` dosyasını yazar; öteki makinenin satırı 30 dakikadan eskiyse ya da hiç yoksa uyarır. İlk bakılacak yer eski kalan makinedir: uyudu mu, ağ mı koptu, eşitleme mi durdu?

## Kurulum bitti mi

- [ ] İki yönde de kutu satırı ve `OKUDUM`
- [ ] PC-B'deki depo ucu PC-A ile aynı, denetim komutu koştu
- [ ] PC-B'den bir dal paketle geldi, özeti tuttu, PC-A'da birleşti
- [ ] Sağlık denetimi iki makinede hatasız
- [ ] Biri kapalıyken öteki çalışmayı sürdürüyor
