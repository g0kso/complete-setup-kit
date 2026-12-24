---
name: write-brief
description: Yeni bir iş sohbeti açmadan önce brif yazar ve açılış iletisini hazırlar. "Şu işi başka sohbete ver", "sohbet aç", "brif yaz" denince kullan. İşin kendisini yapmaz.
argument-hint: "<iş adı>"
---

# Brif yaz

1. **Gerekli mi?** Birkaç araç çağrısıyla bitecekse brif yazma, bunu söyle.
2. **Topla.** `<plan>/STATUS.md`, ilgili kararlar ve `<plan>/SKILL-MAP.md`. Kaynak kodu baştan sona okuma.
3. **Çakışma.** "Süren işler" tablosunda aynı dosyalara yazan iş var mı? Varsa sıraya koy ve nedenini yaz.
4. **Taban.** `STATUS.md` içindeki birleşim ucunu al, `git rev-parse <ana dal>` ile karşılaştır. Kimliği komut çıktısından kopyala, elle yazma.
5. **Yaz.** `<yöntem>/templates/tr/task-brief.md` biçiminde `<plan>/briefs/<iş>.md`. Kullanıcının sözü aynen; yorum ayrı cümlede. Haritadan, işin değdiği her satırın becerileri.
6. **Sına.** Hiç bilmeyen biri ilk komutunu yazabilir mi? Bitti ölçüsünün her maddesi ölçülebilir mi? Yapmayacakları yazıyor mu? Üçünden birine "hayır" diyorsan brif bitmedi.
7. **Ver.** Kullanıcıya açılış satırı: sohbet adı, model, efor, klasör ve ilk ileti ("`<plan>/briefs/<iş>.md` dosyasını oku ve uygula").

İş iki ayrı teslim çıkarıyorsa iki brif yaz.
