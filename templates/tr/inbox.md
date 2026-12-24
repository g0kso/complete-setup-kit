# Gelen kutusu: <makine>

Bu dosyaya yalnız `<makine>` üstündeki sohbetler yazar; herkes okur.

- Yalnız sona, tek satır eklenir. Eski satır değişmez ve silinmez.
- Saat, satırdan hemen önce ölçülür. Ölçülmediyse "saat ölçülmedi" yazılır.
- Commit kimliği komut çıktısından kopyalanır.
- Ayrıntı rapora gider, satırda yolu durur.
- Yanlış satır, yeni bir DÜZELTME satırıyla düzeltilir.

Türler: BAŞLADI · HAZIR · DAL YAZILDI · İNCELEME · YENİ TABAN · KARAR GEREK · KARAR (kabule bağlı) · BİLGİ · DÜZELTME · DAL ALINDI · ATLANDI · BEYAN · OKUDUM

Genel biçim:

`- <gün saat> · <kimden> → <kime> · <TÜR> · <sonuç, dosya yolu>`

Kod teslimi:

`- <gün saat> · <kimden> → <kime> · DAL YAZILDI · <dal> @ <uç> · taban <taban> · <paket dosyası> · SHA-256 <özet> · koşmadı: <test grupları>`

Karar isteği:

`- <gün saat> · <kimden> → <kime> · KARAR GEREK · <soru> · önerim: <öneri> · <dosya yolu> · beklerken: <süren iş>`

---

<!-- satırlar bu çizginin altına -->
