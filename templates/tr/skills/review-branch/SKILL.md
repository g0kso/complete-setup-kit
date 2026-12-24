---
name: review-branch
description: Başka bir sohbetin yazdığı dalı bağımsız gözle inceler ve hüküm dosyası yazar (ALINIR, ŞARTLI, ALINMAZ). "Şu dalı incele", "hüküm ver" denince kullan. Dalı kendin yazdıysan kullanma.
argument-hint: "<dal> <brif yolu>"
---

# Dalı incele

Bu dalı sen yazdıysan dur ve söyle: yazan inceleyemez. Ürün kodunu değiştirme, birleştirme, `git push` yapma.

1. **Kimlik.** Dalın ucu ve ortak atası kutudaki satırla aynı mı? Değilse dur.
2. **Oku.** Brif, `<proje>-lessons`, sonra fark: `git diff <taban>...<dal>`. Yazan sohbetin görüşünü en son oku.
3. **Kapsam.** Farkta brifte olmayan dosya var mı? Değişen test beklentisi ya da eşik var mı, izni nerede?
4. **Birleşimde dene.** Ayrı ve geçici bir ağaçta birleşim ucuyla birleştir. Dalın tek başına yeşil olması yetmez.
5. **Koş.** Önce kilit ve kapı. Hangi kümeyi koştuğunu ve **koşmadığını** adıyla yaz. Geçen, düşen, atlanan ayrı.
6. **Kuralı sök.** Onarımın her parçasını geçici ağaçta tek tek kaldır. Hiçbir test kızarmıyorsa o parça sınanmıyordur; bulgu yaz.
7. **En kötüyü ara.** Ortalamaya değil en kötü üç duruma bak.
8. **Hüküm.** `<yöntem>/templates/tr/review-verdict.md` biçiminde `<plan>/reports/<iş>/` altına. Her bulguda dosya ve satır, tetikleyen adım, kullanıcının gördüğü etki.
9. **Haber.** Kutuya tek satır: `İNCELEME · <iş> · <hüküm> · <dosya yolu>`.

Kanıtlayamadığın şey bulgu değildir; "şüphe" diye ayrı yaz.
