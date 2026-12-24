---
name: <proje>-lessons
description: Bu projede yaşanmış hatalar ve tekrarını önleyen kurallar. Her işe başlarken ve "bitti" ya da "DAL YAZILDI" demeden önce yükle.
---

# Dersler: <proje>

**Kullanım:** İşe başlarken alanının derslerini oku. Teslimden önce aynı derslerin "NASIL YAKALANIR" satırını kendi işine uygula, sonucu teslimde yaz.

| İşin | Oku |
|---|---|
| Her iş | 1, 2, 3 |
| <alan> | <ders numaraları> |

### 1. Yeşil test boş çıktı

- **HATA:** Onarım sökülünce de test yeşil kaldı; test onarılan yere hiç uğramıyordu.
- **KURAL:** Onarımın testi, onarım yokken kırmızı görülür.
- **NASIL YAKALANIR:** Onarımı geçici olarak geri al ve testi koş. Kızarmıyorsa test kanıt değildir.

### 2. Taban varsayıldı

- **HATA:** Brifteki commit ile ağacın ucu farklıydı; iş eski kodun üstüne yazıldı.
- **KURAL:** İlk komut `git rev-parse HEAD` olur, brifle karşılaştırılır.
- **NASIL YAKALANIR:** Teslimde taban ve uç yazıyor mu, `git merge-base` brifteki tabanı veriyor mu?

### 3. "Ölçülmedi" yazan madde içeri girdi

- **HATA:** Teslimde "ölçülmedi" yazıyordu, kimse sormadan birleşti.
- **KURAL:** Her "ölçülmedi" ve "doğrulanmadı" ya ölçülür ya da sahibi belli bir iş olur.
- **NASIL YAKALANIR:** Birleştirmeden önce raporda bu iki sözcüğü ara.

## Ders eklemek

1. İş sohbeti teslimine `## DERS` yazar; hata yoksa "yok" der.
2. Bu dosyaya tek sohbet yazar. Biçim: HATA, KURAL, NASIL YAKALANIR.
3. Hata yaşanmış, kanıtlı ve başka işte tekrarlanabilir olmalı.
4. Aynı kökten gelen hata var olan derse eklenir. Dosya 150 satırı aşınca birleştirilir.
