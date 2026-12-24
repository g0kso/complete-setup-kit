# 14. Beceri kataloğu

Bu düzeni kurarken yüklediğimiz bütün herkese açık beceriler, asıl adresleriyle: 132 satır, 29 depo. Dosyaları burada **yok**; bağlantı asıl yerine gider. Bağlantıların hepsi 24 Aralık 2026'da açılıyordu.

## Önce şunu oku

- **Hepsini kurma.** Benzer iki beceri aynı işte yarışır, uzun liste de her sohbeti ağırlaştırır. Alan başına bir tane seç, [beceri haritasına](08-skills-and-memory.md) yaz.
- **Başlangıç için üç tane yeter:** karpathy-guidelines (sade değişiklik), graphify (kod haritası), security-audit (güvenlik).
- **Listede olmak onay değildir.** Kurmadan önce dosyasını oku: betik, ağ çağrısı, dış hizmet ve lisans.
- **Beceri değişir.** Bir bölümü biz kurduktan sonra yeniden yazılmış. Kurduğun sürümün commit kimliğini haritaya yaz.
- Bazıları ücretli ya da hesap isteyen dış hizmete bağlanır. Anahtarı sohbete yapıştırma.

## Nasıl kurulur

1. Bağlantıyı aç, `SKILL.md` ve yanındaki klasörleri oku.
2. Klasörü bütün olarak `~/.claude/skills/<ad>/` (her proje) ya da `<depo>/.claude/skills/<ad>/` (tek proje) altına koy.
3. Yeni sohbet aç, `/` yazınca adının göründüğünü denetle.

Depo bir eklenti olarak da sunuluyorsa kendi OKU dosyasındaki yolu izle. Toplu arama ve kurma için [vercel-labs/skills](https://github.com/vercel-labs/skills) aracı vardır.

## Kod, inceleme ve güvenlik

| Beceri | Ne işe yarar | Depo |
|---|---|---|
| [karpathy-guidelines](https://github.com/multica-ai/andrej-karpathy-skills/tree/HEAD/skills/karpathy-guidelines) | Sade, dar kapsamlı kod değişikliği; varsayımı söyletir | [multica-ai](https://github.com/multica-ai/andrej-karpathy-skills) |
| [graphify](https://github.com/safishamsi/graphify/tree/HEAD/skills/graphify) | Kodun haritasını çıkarır, dosya açmadan soru sordurur | [safishamsi](https://github.com/safishamsi/graphify) |
| [security-audit](https://github.com/cloudflare/security-audit-skill/tree/HEAD/skills/security-audit) | Kod tabanında güvenlik incelemesi | [cloudflare](https://github.com/cloudflare/security-audit-skill) |
| [security-audit](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/security-audit) | Güvenlik denetimi adımlarını tek akışta toplar | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [claude-settings-audit](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/claude-settings-audit) | Depoya bakıp Claude Code izin önerisi çıkarır | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [llm-council](https://github.com/tenfoldmarc/llm-council-skill) | Zor kararı birkaç ayrı bakışla tarttırır | [tenfoldmarc](https://github.com/tenfoldmarc/llm-council-skill) |
| [caveman](https://github.com/JuliusBrussee/caveman/tree/HEAD/skills/caveman) | Cevapları kısaltır, jeton harcamasını düşürür | [JuliusBrussee](https://github.com/JuliusBrussee/caveman) |
| [ultracave](https://github.com/JuliusBrussee/caveman/tree/HEAD/skills/ultracave) | Aynı fikrin daha da kısa hâli | [JuliusBrussee](https://github.com/JuliusBrussee/caveman) |
| [find-skills](https://github.com/vercel-labs/skills/tree/HEAD/skills/find-skills) | İşe uygun beceriyi arayıp kurdurur | [vercel-labs](https://github.com/vercel-labs/skills) |
| [claude-wrapped](https://github.com/nateherkai/claude-wrapped) | Claude Code kullanımının özetini çıkarır | [nateherkai](https://github.com/nateherkai/claude-wrapped) |

## Web, araştırma ve notlar

| Beceri | Ne işe yarar | Depo |
|---|---|---|
| [browser-harness](https://github.com/browser-use/browser-harness/tree/HEAD/skills/browser-harness) | Tarayıcıyı ajana kullandırır | [browser-use](https://github.com/browser-use/browser-harness) |
| [agent-reach](https://github.com/Panniantong/Agent-Reach) | Sosyal ağ, video ve web kaynaklarından veri getirir | [Panniantong](https://github.com/Panniantong/Agent-Reach) |
| [seek-and-analyze-video](https://github.com/kennyzheng-builds/seek-and-analyze-video) | Video arar ve içeriğini çözümler (dış hizmet ister) | [kennyzheng-builds](https://github.com/kennyzheng-builds/seek-and-analyze-video) |
| [defuddle](https://github.com/kepano/obsidian-skills/tree/HEAD/plugins/obsidian/skills/defuddle) | Web sayfasını temiz metne çevirir | [kepano](https://github.com/kepano/obsidian-skills) |
| [obsidian-markdown](https://github.com/kepano/obsidian-skills/tree/HEAD/plugins/obsidian/skills/obsidian-markdown) | Obsidian not biçimi | [kepano](https://github.com/kepano/obsidian-skills) |
| [obsidian-bases](https://github.com/kepano/obsidian-skills/tree/HEAD/plugins/obsidian/skills/obsidian-bases) | Obsidian veri görünümleri | [kepano](https://github.com/kepano/obsidian-skills) |
| [obsidian-cli](https://github.com/kepano/obsidian-skills/tree/HEAD/plugins/obsidian/skills/obsidian-cli) | Kasayı komut satırından yönetir | [kepano](https://github.com/kepano/obsidian-skills) |
| [json-canvas](https://github.com/kepano/obsidian-skills/tree/HEAD/plugins/obsidian/skills/json-canvas) | Bağlantılı tuval dosyaları | [kepano](https://github.com/kepano/obsidian-skills) |

## Arayüz ve marka tasarımı

| Beceri | Ne işe yarar | Depo |
|---|---|---|
| [frontend-design](https://github.com/anthropics/skills/tree/HEAD/skills/frontend-design) | Kalıptan uzak, özenli arayüz | [anthropics](https://github.com/anthropics/skills) |
| [shadcn](https://github.com/shadcn-ui/ui/tree/HEAD/skills/shadcn) | shadcn/ui bileşenleriyle çalışma | [shadcn-ui](https://github.com/shadcn-ui/ui) |
| [brand](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/HEAD/.claude/skills/brand) | Marka dili ve kuralları | [nextlevelbuilder](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) |
| [design](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/HEAD/.claude/skills/design) | Logo, kimlik ve görsel tasarım | [nextlevelbuilder](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) |
| [design-system](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/HEAD/.claude/skills/design-system) | Renk, yazı ve aralık değişkenleri | [nextlevelbuilder](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) |
| [ui-styling](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/HEAD/.claude/skills/ui-styling) | Arayüz biçimlendirme | [nextlevelbuilder](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) |
| [banner-design](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/HEAD/.claude/skills/banner-design) | Afiş ve kapak görselleri | [nextlevelbuilder](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) |
| [slides](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/HEAD/.claude/skills/slides) | HTML sunum | [nextlevelbuilder](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) |
| [kpi-dashboard-design](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/kpi-dashboard-design) | Gösterge paneli tasarımı | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [emil-design-eng](https://github.com/emilkowalski/skills/tree/HEAD/skills/emil-design-eng) | Arayüzde ince işçilik kuralları | [emilkowalski](https://github.com/emilkowalski/skills) |
| [apple-design](https://github.com/emilkowalski/skills/tree/HEAD/skills/apple-design) | Akıcı, fiziğe dayalı arayüz ilkeleri | [emilkowalski](https://github.com/emilkowalski/skills) |
| [break-ui](https://github.com/emilkowalski/skills/tree/HEAD/skills/break-ui) | Arayüzü en kötü veriyle zorlar | [emilkowalski](https://github.com/emilkowalski/skills) |
| [pick-ui-library](https://github.com/emilkowalski/skills/tree/HEAD/skills/pick-ui-library) | Arayüz kitaplığı seçimi | [emilkowalski](https://github.com/emilkowalski/skills) |
| [prototype](https://github.com/emilkowalski/skills/tree/HEAD/skills/prototype) | Aynı ekranın birkaç taslağını yan yana kurar | [emilkowalski](https://github.com/emilkowalski/skills) |
| [mobile-native](https://github.com/emilkowalski/skills/tree/HEAD/skills/mobile-native) | Web uygulamasını telefonda doğal hissettirir | [emilkowalski](https://github.com/emilkowalski/skills) |
| [gestures](https://github.com/emilkowalski/skills/tree/HEAD/skills/gestures) | Sürükleme ve kaydırma hareketleri | [emilkowalski](https://github.com/emilkowalski/skills) |

## Arayüz canlandırması

| Beceri | Ne işe yarar | Depo |
|---|---|---|
| [animate](https://github.com/emilkowalski/skills/tree/HEAD/skills/animate) | Doğru canlandırmayı seçip yazar | [emilkowalski](https://github.com/emilkowalski/skills) |
| [choreograph](https://github.com/emilkowalski/skills/tree/HEAD/skills/choreograph) | Çok parçalı geçişleri sıraya koyar | [emilkowalski](https://github.com/emilkowalski/skills) |
| [animation-performance](https://github.com/emilkowalski/skills/tree/HEAD/skills/animation-performance) | Canlandırmayı kare bütçesinde tutar | [emilkowalski](https://github.com/emilkowalski/skills) |
| [animation-vocabulary](https://github.com/emilkowalski/skills/tree/HEAD/skills/animation-vocabulary) | Tarif edilen hareketin adını bulur | [emilkowalski](https://github.com/emilkowalski/skills) |
| [find-animation-opportunities](https://github.com/emilkowalski/skills/tree/HEAD/skills/find-animation-opportunities) | Canlandırma gereken yeri bulur | [emilkowalski](https://github.com/emilkowalski/skills) |
| [review-animations](https://github.com/emilkowalski/skills/tree/HEAD/skills/review-animations) | Canlandırmayı inceler | [emilkowalski](https://github.com/emilkowalski/skills) |
| [improve-animations](https://github.com/emilkowalski/skills/tree/HEAD/skills/improve-animations) | Canlandırmayı iyileştirme planı | [emilkowalski](https://github.com/emilkowalski/skills) |
| [remove-animations](https://github.com/emilkowalski/skills/tree/HEAD/skills/remove-animations) | Gereksiz canlandırmayı ayıklar | [emilkowalski](https://github.com/emilkowalski/skills) |

## Yazı ve içerik

| Beceri | Ne işe yarar | Depo |
|---|---|---|
| [avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing/tree/HEAD/skills/avoid-ai-writing) | Makine kokan metni ayıklar | [conorbronsdon](https://github.com/conorbronsdon/avoid-ai-writing) |
| [copywriting](https://github.com/coreyhaines31/marketingskills/tree/HEAD/skills/copywriting) | Satış ve sayfa metni | [coreyhaines31](https://github.com/coreyhaines31/marketingskills) |
| [headline-psychologist](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/headline-psychologist) | Başlık yazımı | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [subject-line-psychologist](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/subject-line-psychologist) | E-posta konu satırı | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [social-content](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/social-content) | Sosyal medya içeriği | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [docx](https://github.com/anthropics/skills/tree/HEAD/skills/docx) | Word belgesi üretme ve düzenleme | [anthropics](https://github.com/anthropics/skills) |

## Pazarlama ve büyüme

| Beceri | Ne işe yarar | Depo |
|---|---|---|
| [ad-creative](https://github.com/coreyhaines31/marketingskills/tree/HEAD/skills/ad-creative) | Reklam metni ve görsel fikri | [coreyhaines31](https://github.com/coreyhaines31/marketingskills) |
| [paid-ads](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/paid-ads) | Ücretli reklam kampanyası | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [cold-email](https://github.com/coreyhaines31/marketingskills/tree/HEAD/skills/cold-email) | İlk temas e-postası | [coreyhaines31](https://github.com/coreyhaines31/marketingskills) |
| [email-sequence](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/email-sequence) | Sıralı e-posta akışı | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [lead-magnets](https://github.com/coreyhaines31/marketingskills/tree/HEAD/skills/lead-magnets) | Kayıt karşılığı verilen içerik | [coreyhaines31](https://github.com/coreyhaines31/marketingskills) |
| [referral-program](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/referral-program) | Tavsiye programı | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [launch-strategy](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/launch-strategy) | Çıkış planı | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [pricing-strategy](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/pricing-strategy) | Fiyat ve paket | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [marketing-psychology](https://github.com/coreyhaines31/marketingskills/tree/HEAD/skills/marketing-psychology) | Alıcı davranışı ilkeleri | [coreyhaines31](https://github.com/coreyhaines31/marketingskills) |
| [growth-engine](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/growth-engine) | Büyüme döngüleri | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [viral-generator-builder](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/viral-generator-builder) | Paylaşılan küçük araçlar | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [market-sizing-analysis](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/market-sizing-analysis) | Pazar büyüklüğü hesabı | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [app-store-optimization](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/app-store-optimization) | Uygulama mağazası görünürlüğü | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [page-cro](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/page-cro) | Sayfa dönüşümü | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [form-cro](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/form-cro) | Form dönüşümü | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [signup-flow-cro](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/signup-flow-cro) | Kayıt akışı dönüşümü | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [onboarding-cro](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/onboarding-cro) | İlk kullanım akışı | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [onboarding-psychologist](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/onboarding-psychologist) | İlk kullanımda alışkanlık kurma | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |

## Arama motoru ve yapay zekâ aramaları

| Beceri | Ne işe yarar | Depo |
|---|---|---|
| [seo-audit](https://github.com/coreyhaines31/marketingskills/tree/HEAD/skills/seo-audit) | Site arama denetimi | [coreyhaines31](https://github.com/coreyhaines31/marketingskills) |
| [ai-seo](https://github.com/coreyhaines31/marketingskills/tree/HEAD/skills/ai-seo) | Yapay zekâ cevaplarında görünme | [coreyhaines31](https://github.com/coreyhaines31/marketingskills) |
| [programmatic-seo](https://github.com/coreyhaines31/marketingskills/tree/HEAD/skills/programmatic-seo) | Şablondan çok sayfa | [coreyhaines31](https://github.com/coreyhaines31/marketingskills) |
| [site-architecture](https://github.com/coreyhaines31/marketingskills/tree/HEAD/skills/site-architecture) | Sayfa düzeni ve gezinme | [coreyhaines31](https://github.com/coreyhaines31/marketingskills) |
| [schema-markup](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/schema-markup) | Yapısal veri | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [seo-keyword-strategist](https://github.com/sickn33/agentic-awesome-skills/tree/HEAD/skills/seo-keyword-strategist) | Anahtar sözcük planı | [sickn33](https://github.com/sickn33/agentic-awesome-skills) |
| [seo-technical](https://github.com/AgriciDaniel/claude-seo/tree/HEAD/skills/seo-technical) | Teknik arama denetimi | [AgriciDaniel](https://github.com/AgriciDaniel/claude-seo) |
| [seo-geo](https://github.com/AgriciDaniel/claude-seo/tree/HEAD/skills/seo-geo) | Yapay zekâ aramasına uyum | [AgriciDaniel](https://github.com/AgriciDaniel/claude-seo) |

## Three.js ve web oyunu

| Beceri | Ne işe yarar | Depo |
|---|---|---|
| [threejs-fundamentals](https://github.com/CloudAI-X/threejs-skills/tree/HEAD/skills/threejs-fundamentals) | Sahne, kamera, çizici | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills) |
| [threejs-animation](https://github.com/CloudAI-X/threejs-skills/tree/HEAD/skills/threejs-animation) | Canlandırma ve klip karışımı | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills) |
| [threejs-asset-pipeline](https://github.com/CloudAI-X/threejs-skills/tree/HEAD/skills/threejs-asset-pipeline) | Model küçültme ve sıkıştırma | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills) |
| [threejs-loaders](https://github.com/CloudAI-X/threejs-skills/tree/HEAD/skills/threejs-loaders) | Model ve doku yükleme | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills) |
| [threejs-materials](https://github.com/CloudAI-X/threejs-skills/tree/HEAD/skills/threejs-materials) | Malzemeler | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills) |
| [threejs-textures](https://github.com/CloudAI-X/threejs-skills/tree/HEAD/skills/threejs-textures) | Dokular | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills) |
| [threejs-lighting](https://github.com/CloudAI-X/threejs-skills/tree/HEAD/skills/threejs-lighting) | Işık ve gölge | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills) |
| [threejs-geometry](https://github.com/CloudAI-X/threejs-skills/tree/HEAD/skills/threejs-geometry) | Geometri | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills) |
| [threejs-interaction](https://github.com/CloudAI-X/threejs-skills/tree/HEAD/skills/threejs-interaction) | Tıklama, seçme, kamera denetimi | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills) |
| [threejs-postprocessing](https://github.com/CloudAI-X/threejs-skills/tree/HEAD/skills/threejs-postprocessing) | Son işleme etkileri | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills) |
| [threejs-shaders](https://github.com/CloudAI-X/threejs-skills/tree/HEAD/skills/threejs-shaders) | Gölgelendiriciler | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills) |
| [threejs-performance](https://github.com/CloudAI-X/threejs-skills/tree/HEAD/skills/threejs-performance) | Hız ölçme ve iyileştirme | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills) |
| [threejs-react-three-fiber](https://github.com/CloudAI-X/threejs-skills/tree/HEAD/skills/threejs-react-three-fiber) | React ile Three.js | [CloudAI-X](https://github.com/CloudAI-X/threejs-skills) |
| [threejs-game-director](https://github.com/majidmanzarpour/threejs-game-skills/tree/HEAD/skills/threejs-game-director) | Oyun işini öteki becerilere dağıtır | [majidmanzarpour](https://github.com/majidmanzarpour/threejs-game-skills) |
| [threejs-gameplay-systems](https://github.com/majidmanzarpour/threejs-game-skills/tree/HEAD/skills/threejs-gameplay-systems) | Oynanış sistemleri | [majidmanzarpour](https://github.com/majidmanzarpour/threejs-game-skills) |
| [threejs-aaa-graphics-builder](https://github.com/majidmanzarpour/threejs-game-skills/tree/HEAD/skills/threejs-aaa-graphics-builder) | Görsel kaliteyi yükseltir | [majidmanzarpour](https://github.com/majidmanzarpour/threejs-game-skills) |
| [threejs-aaa-vfx-builder](https://github.com/majidmanzarpour/threejs-game-skills/tree/HEAD/skills/threejs-aaa-vfx-builder) | Görsel efektler | [majidmanzarpour](https://github.com/majidmanzarpour/threejs-game-skills) |
| [threejs-game-ui-designer](https://github.com/majidmanzarpour/threejs-game-skills/tree/HEAD/skills/threejs-game-ui-designer) | Oyun arayüzü | [majidmanzarpour](https://github.com/majidmanzarpour/threejs-game-skills) |
| [threejs-3d-generator](https://github.com/majidmanzarpour/threejs-game-skills/tree/HEAD/skills/threejs-3d-generator) | Yapay zekâyla 3B varlık (dış hizmet ister) | [majidmanzarpour](https://github.com/majidmanzarpour/threejs-game-skills) |
| [threejs-debug-profiler](https://github.com/majidmanzarpour/threejs-game-skills/tree/HEAD/skills/threejs-debug-profiler) | Hata ayıklama ve ölçüm | [majidmanzarpour](https://github.com/majidmanzarpour/threejs-game-skills) |
| [threejs-qa-release](https://github.com/majidmanzarpour/threejs-game-skills/tree/HEAD/skills/threejs-qa-release) | Sınama ve yayın | [majidmanzarpour](https://github.com/majidmanzarpour/threejs-game-skills) |
| [threejs-testing](https://github.com/cesartevisual/threejs-skills/tree/HEAD/skills/threejs-testing) | 3B özelliklerin sınanması | [cesartevisual](https://github.com/cesartevisual/threejs-skills) |
| [threejs-accessibility](https://github.com/cesartevisual/threejs-skills/tree/HEAD/skills/threejs-accessibility) | 3B sahnede erişilebilirlik | [cesartevisual](https://github.com/cesartevisual/threejs-skills) |
| [threejs-debugging](https://github.com/cesartevisual/threejs-skills/tree/HEAD/skills/threejs-debugging) | Boş ekran, yanlış renk teşhisi | [cesartevisual](https://github.com/cesartevisual/threejs-skills) |
| [colyseus](https://github.com/colyseus/skill) | Çok oyunculu sunucu (resmî beceri) | [colyseus](https://github.com/colyseus/skill) |

## Oyun tasarımı ve yayını

| Beceri | Ne işe yarar | Depo |
|---|---|---|
| [game-feel](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/HEAD/skills/disciplines/game-feel) | Vuruş ve hareket hissi | [gamedev-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) |
| [game-ui-ux](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/HEAD/skills/disciplines/game-ui-ux) | Oyun menüsü ve göstergesi | [gamedev-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) |
| [camera-systems](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/HEAD/skills/disciplines/camera-systems) | Oyun kamerası | [gamedev-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) |
| [input-systems](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/HEAD/skills/disciplines/input-systems) | Girdi düzeni | [gamedev-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) |
| [level-design](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/HEAD/skills/disciplines/level-design) | Bölüm tasarımı | [gamedev-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) |
| [procedural-gen](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/HEAD/skills/disciplines/procedural-gen) | Kurallı üretim | [gamedev-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) |
| [save-systems](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/HEAD/skills/disciplines/save-systems) | Kayıt ve yükleme | [gamedev-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) |
| [audio-design](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/HEAD/skills/disciplines/audio-design) | Oyun sesi | [gamedev-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) |
| [performance-optimization](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/HEAD/skills/disciplines/performance-optimization) | Kare hızı | [gamedev-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) |
| [platformer](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/HEAD/skills/genres/platformer) | Zıplama ve koşma hissi | [gamedev-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) |
| [threejs-scene-setup](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/HEAD/skills/web-engines/threejs-scene-setup) | Three.js sahne kurulumu | [gamedev-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) |
| [threejs-gltf-loading](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/HEAD/skills/web-engines/threejs-gltf-loading) | Three.js model yükleme | [gamedev-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) |
| [threejs-materials-lighting](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/HEAD/skills/web-engines/threejs-materials-lighting) | Three.js malzeme ve ışık | [gamedev-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) |
| [steam-publish](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/HEAD/skills/workflows/steam-publish) | Steam'e çıkarma | [gamedev-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) |
| [game-accessibility-specialist](https://github.com/AlterLab-IEU/AlterLab_GameForge/tree/HEAD/skills/agents/game-accessibility-specialist) | Oyunda erişilebilirlik | [AlterLab-IEU](https://github.com/AlterLab-IEU/AlterLab_GameForge) |
| [game-localization-manager](https://github.com/AlterLab-IEU/AlterLab_GameForge/tree/HEAD/skills/workflows/game-localization-manager) | Oyun çevirisi | [AlterLab-IEU](https://github.com/AlterLab-IEU/AlterLab_GameForge) |
| [game-launch](https://github.com/AlterLab-IEU/AlterLab_GameForge/tree/HEAD/skills/workflows/game-launch) | Yayın öncesi hazırlık | [AlterLab-IEU](https://github.com/AlterLab-IEU/AlterLab_GameForge) |
| [game-playtest](https://github.com/jrejaud/claude-game-playtest-skills/tree/HEAD/plugins/game-playtest-skills/skills/game-playtest) | Kayıttan oyun testi | [jrejaud](https://github.com/jrejaud/claude-game-playtest-skills) |
| [web-playtest](https://github.com/jrejaud/claude-game-playtest-skills/tree/HEAD/plugins/game-playtest-skills/skills/web-playtest) | Tarayıcıda gerçek girdiyle oyun testi | [jrejaud](https://github.com/jrejaud/claude-game-playtest-skills) |
| [Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios) | Oyun stüdyosu düzeni; biz yalnız kontrol listelerini okuyoruz | [Donchitos](https://github.com/Donchitos/Claude-Code-Game-Studios) |

## Blender

| Beceri | Ne işe yarar | Depo |
|---|---|---|
| [asset-optimization](https://github.com/arjun988/blender-skills/tree/HEAD/.claude/skills/asset-optimization) | Model denetimi ve küçültme | [arjun988](https://github.com/arjun988/blender-skills) |
| [environment-artist](https://github.com/arjun988/blender-skills/tree/HEAD/.claude/skills/environment-artist) | Çevre modelleme | [arjun988](https://github.com/arjun988/blender-skills) |
| [export-pipeline](https://github.com/arjun988/blender-skills/tree/HEAD/.claude/skills/export-pipeline) | Dışa aktarma | [arjun988](https://github.com/arjun988/blender-skills) |
| [lod-pipeline](https://github.com/arjun988/blender-skills/tree/HEAD/.claude/skills/lod-pipeline) | Uzaklığa göre sade modeller | [arjun988](https://github.com/arjun988/blender-skills) |
| [stylized-style](https://github.com/arjun988/blender-skills/tree/HEAD/.claude/skills/stylized-style) | Gerçekçi olmayan görünüş | [arjun988](https://github.com/arjun988/blender-skills) |
| [texture-workflow](https://github.com/arjun988/blender-skills/tree/HEAD/.claude/skills/texture-workflow) | Doku hazırlama | [arjun988](https://github.com/arjun988/blender-skills) |
| [uv-workflow](https://github.com/arjun988/blender-skills/tree/HEAD/.claude/skills/uv-workflow) | UV açma | [arjun988](https://github.com/arjun988/blender-skills) |
| [vegetation-artist](https://github.com/arjun988/blender-skills/tree/HEAD/.claude/skills/vegetation-artist) | Bitki örtüsü | [arjun988](https://github.com/arjun988/blender-skills) |

## Grafik izleme (TradingView)

| Beceri | Ne işe yarar | Depo |
|---|---|---|
| [chart-analysis](https://github.com/rajmaurya0904/tradingview-mcp/tree/HEAD/skills/chart-analysis) | Grafik okuma | [rajmaurya0904](https://github.com/rajmaurya0904/tradingview-mcp) |
| [multi-symbol-scan](https://github.com/rajmaurya0904/tradingview-mcp/tree/HEAD/skills/multi-symbol-scan) | Çok simge tarama | [rajmaurya0904](https://github.com/rajmaurya0904/tradingview-mcp) |
| [pine-develop](https://github.com/rajmaurya0904/tradingview-mcp/tree/HEAD/skills/pine-develop) | Pine betiği yazma | [rajmaurya0904](https://github.com/rajmaurya0904/tradingview-mcp) |
| [replay-practice](https://github.com/rajmaurya0904/tradingview-mcp/tree/HEAD/skills/replay-practice) | Geçmiş veriyle alıştırma | [rajmaurya0904](https://github.com/rajmaurya0904/tradingview-mcp) |
| [strategy-report](https://github.com/rajmaurya0904/tradingview-mcp/tree/HEAD/skills/strategy-report) | Strateji raporu | [rajmaurya0904](https://github.com/rajmaurya0904/tradingview-mcp) |

## Kaynağı eksik olanlar

| Beceri | Durum |
|---|---|
| controlling-mobile-devices, developing-mobile-apps | Telefon ve tablet denetimi. [MobAI-App/mobai-marketplace](https://github.com/MobAI-App/mobai-marketplace) ile çalışır; bu iki becerinin dosyası bugün o depoda görünmüyor, asıl bağlantı eklenecek |

`sickn33/agentic-awesome-skills` bir derlemedir. İçindeki beceriyi başkası yazmış olabilir; dosyanın başındaki `source` satırına bak.

## Hazır gelenler

- Claude Code'un kendi komutları ve becerileri sohbette `/` yazınca görünür: [Claude Code belgeleri](https://code.claude.com/docs).
- Anthropic'in örnek becerileri (belge, tablo, sunum, PDF, beceri yazma): [anthropics/skills](https://github.com/anthropics/skills).
- GPT tarafı için: [openai/skills](https://github.com/openai/skills). Bağlama usulü [bölüm 16](16-connecting-gpt.md).
- Bu deponun kendi becerileri: [templates/tr/skills/](../../templates/tr/skills/).
