---
name: save-record
description: Projenin kayıt sırası. Kullanıcı "kayıt yap", "kaydet" dediğinde, iş bittiğinde ya da bağlam dolmadan önce kullan. Yalnız kayıt yapar, yeni iş açmaz.
argument-hint: "[ara | tam]"
---

# Kayıt

Yalnız kayıt yap. Yeni iş, araştırma ya da düzeltme açma. Her dosyanın son hâlini düzenlemeden önce oku. `PLAN.md`, `LOG.md` ya da `USER-WORDS.md` henüz yoksa tek başlıkla oluştur.

- **ara** (iş yarıda, bağlam dolacak): adım 1, 2 ve "kaldığı yer".
- **tam** (iş bitti): bütün adımlar. Değişmeyen dosyaya dokunma.

**Rolün ne?** İş sohbetiysen `STATUS.md`, `PLAN.md` ve `LOG.md` dosyalarına yazma: adım 1, 2 ve 3'ü yap, yeni hata varsa ders öner (adım 8), sonucu `<plan>/reports/<iş>/` raporuna ve kutuya tek satır yaz. Organizatörsen adım 4'ten sürdür.

1. **Test kanıtı.** Bu bir ağır iştir: önce kilit alınır, `gate.py heavy <ad>` OPEN demelidir. Denetim komutunu koş. Tek satır: ölçülen saat, geçen, düşen, atlanan. Kırmızıysa iş "sürüyor" kalır, ilk hatanın adını yaz.
2. **Commit.** `git status --short` ile bak: anahtar, `.env*`, kişisel veri, büyük dosya var mı? Yalnız bu işin dosyalarını adıyla ekle. `git push` yapma.
3. **Kod haritası.** Araç kuruluysa ve makine boşsa güncelle; yoksa atla.
4. **`<plan>/STATUS.md`.** Üst blok: şu an, son denetim, kullanıcıda bekleyen, sıradaki, kaldığı yer, engel, doğrulanmadı.
5. **`<plan>/PLAN.md`.** İşin satırı: bekliyor, sürüyor, kullanıcıda, bitti ve tarih.
6. **`<plan>/LOG.md`.** Sona tarihli blok: yapılan, karar numaraları, test satırı, commit, doğrulanmadı, bekleyen.
7. **`<plan>/USER-WORDS.md`.** Yeni karar ve yön sözleri tarihli ve aynen. Takip sohbeti varsa bu dosyaya o yazar.
8. **Ders ve bellek.** Yeni hata varsa derse öner. Yoksa atla.
9. **Yedek.** Organizatör ya da onun görevlendirdiği sohbet: `python -I "<yöntem>/templates/backup.py" --repo "<depo>" --plan "<plan>" --to "<yedek>"`. Yeni yedek varsa kendisi atlar. Büyük aşama bittiyse `--force` ekle. `WARN` ve `ERROR` satırlarını rapora yaz.
10. **Rapor.** Kullanıcıya en çok beş satır: ne bitti, ne doğrulanmadı, ondan ne bekleniyor.

"Yapıldı" ile "doğrulandı" ayrı yazılır. Kaydet sözü arşivleme, silme ya da yayınlama izni değildir.
