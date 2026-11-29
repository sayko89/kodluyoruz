# IBM x Kodluyoruz: Sürdürülebilirlik Hackathonu Proje Şablonu

**Tema:** Sürdürülebilir Bir Gelecek İçin Teknoloji Tabanlı Yenilikçi Çözümler

## Takım Üyeleri

**Takım:** Periapsis

Safiye Özkan (Takım Lideri), Emir Metin, Uğur Furkan Yeşil

## Konu ve Proje Adı

**Konu:** 8 — Deniz ve Okyanusların Korunması, Deniz Kirliliğiyle Mücadele

**Proje Adı:** Vapurgöz — Vapurlardan Yapay Zekâ Destekli Müsilaj Erken Uyarı Ağı

*Her vapur, Marmara'nın gözü.*

## Problem / Fırsat

**Bugün:** 16–18 Kasım 2026'da Gemlik Körfezi'nde müsilaj 5–30 metre derinlikte görüntülendi. Yoğun tabaka 10 metrenin altında. Onu uydu değil dalgıçlar buldu; balıkçılar ağlarına balık yerine müsilaj çektiklerini anlatıyor. [1][2] Müsilaj sonbaharda 8–18 m'de oluşuyor, kış boyunca derinde kalıyor ve ancak ilkbahar-yazda yüzeye çıkabiliyor. Yani en tehlikeli dönemde görünmüyor.

**Problemin bedeli (kanıtlar):**

- **Balıkçılar:** 2021'de 3.447 balıkçı destek için başvurdu, yaklaşık 8,2 milyon TL ödendi. [3] Müsilaj dönemlerinde balıkçının geliri %55 düştü, gideri %276 arttı; 2025 sezonu için 500 milyon TL kayıp beklendi. [4] Balık satışları %70 düştü. [5]
- **Ekosistem:** Müsilaj sonrası Marmara'da balık türü çeşitliliği yaklaşık %25 azaldı. [6]
- **Gemiler:** Müsilaj soğutma suyu filtrelerini tıkıyor; filtre %60 tıkandığında ana makine yavaşlama moduna geçiyor. [7] İTÜ'nün TÜBİTAK 1001 projesi tıkanmayı doğruladı; uzmanlar kaza riski konusunda uyarıyor. [8][9]
- **Kamu:** İleri arıtma iş planlarının 169'undan yalnız 42'si tamamlandı; izleme istasyonları 91'den 150'ye çıktı ama sabit noktada ve seyrek ölçüyor. [10]

**Ölçüm boşluğu:** Uydular yalnız yüzeyi görüyor ve bulutta kör. Sabit istasyonlar seyrek. Uzmanlar Marmara için müsilaj erken uyarı sistemi kurulması gerektiğini söylüyor. [11] Oysa her gün aynı rotalardan geçen onlarca vapur var ve bu vapurların filtreleri müsilaja zaten tepki veriyor.

**Neden önemli:** Müsilajın üç tetikleyicisi var: yüksek deniz sıcaklığı, durgun deniz ve azot-fosfor kirlilik yükü. [12] Kontrol edilebilen tek tetikleyici kirlilik yükü. Onu azaltmak için de müsilajın nerede ve ne zaman başladığını bilmek gerekiyor.

## Proje Özeti

Vapurgöz, vapurların motor soğutma suyu filtresine takılan ucuz bir basınç farkı sensörüyle Marmara'daki her vapuru bir müsilaj ölçüm noktasına çevirir. Balıkçılar da ağlarına müsilaj geldiğinde tek tuşla bildirir. Yapay zekâ bu iki kaynağı birleştirir: aynı bölgede birden çok gemi normalinden saparsa müsilaj uyarısı verir, tek gemideki ani sıçramayı çöp sayıp alarm vermez. Sonuç, saat saat güncellenen bir harita ve her kullanıcıya tek bir öneridir.

**Hedef kitle ve ihtiyaçları:**

| Kim | İhtiyacı | Vapurgöz ne veriyor |
|---|---|---|
| Feribot ve vapur işletmeleri, kaptanlar (İDO ~50, Şehir Hatları 28, BUDO 5 gemi) [13] | Makine yavaşlamadan filtreyi temizlemek; arıza ve sefer iptalini azaltmak | Gemi başına tıkanma uyarısı, "%45'te temizle" hatırlatması, bakım raporu |
| Belediyeler, Çevre, Şehircilik ve İklim Değişikliği Bakanlığı | Müsilajı basından önce bilmek, toplama ekibini doğru yere göndermek, kaynağı bulmak | Bölge uyarısı, güven skoru, "Neden?" gerekçesi, tekrar eden noktaların haritası |
| Balıkçılar ve kooperatifler (İstanbul'da 48 kooperatif, 3.716 balıkçı, 2.698 tekne) [14] | Ağı müsilajlı yere atıp mazot yakmamak | Ücretsiz uygulama: "bugün buraya ağ atma" uyarısı |
| Üniversiteler, araştırmacılar | Sürekli ve ucuz deniz verisi | Konumlu ölçüm arşivi |

Ayrıntılı müşteri analizi, görüşme soruları ve kullanım senaryoları: [is-modeli.md](is-modeli.md).

## Çözüm Önerisi

1. **Ölç:** Filtrenin giriş ve çıkışı arasındaki basınç farkı (ΔP) 10 dakikada bir ölçülür; konum gemideki GPS'ten (pilotta AIS ile çapraz kontrol) gelir.
2. **Gönder:** Gemideki kutu veriyi mobil ağla buluta yollar; bağlantı koparsa saklar, sonra gönderir.
3. **Gemi başına anomali (yapay zekâ):** Tıkanma hızı, son 9 seyir ölçümünde ΔP'nin eğimidir. Bu hız geminin son 5 günlük normaline göre z-skoruyla (medyan / MAD) değerlendirilir; z > 3 anormaldir. Sabit eşik yok, çünkü her geminin filtresi, rotası ve bakımı farklı.
4. **Gemiler arası kümeleme (yapay zekâ):** Son 12 saatteki anormal ölçümler 10 km'lik hücrelerde kümelenir. En az 2 gemi ve 8 ölçüm aynı bölgede saparsa müsilaj uyarısı verilir. Tek gemide bir anda 40 mbar'dan büyük sıçrama poşet/çöp sayılır, alarm üretmez.
5. **Balıkçı doğrulaması:** Balıkçının ağı müsilajın yoğun olduğu 8–18 m katmanına iner. Tek tuşlu "ağıma müsilaj geldi" bildirimi konumla kaydedilir. Uyarı bölgesinde 3 gün ve 35 km içindeki her bildirim güveni artırır (simülasyonda %69 → %85). Bu bildirimler yapay zekâ için etiketli veri olur.
6. **Açıkla ve bildir:** Her uyarıda model güveni, hangi gemilerin ne kadar saptığı ve hangi bildirimlerin doğruladığı "Neden?" ekranında gösterilir. Kaptana "filtreyi temizle", belediyeye "ekibi gönder", balıkçıya "bugün buraya ağ atma" denir.

## Geliştirme Yöntemleri ve Uygulanabilirlik

**Geliştirme aşamaları:**

1. **Kapsam:** Marmara'da 7 gerçek vapur hattı ve iki müsilaj senaryosu (Adalar açığı, Mudanya–Gemlik).
2. **Simülasyon:** Gerçek kıyı çizgisi, iskele koordinatları, sefer saatleri ve hızlarıyla 17 gemi; 10 gün, 1.440 adım; gürültülü ΔP ölçümü; su altında doğup yaklaşık 3 gün sonra yüzeye çıkan müsilaj; 2 günde bir uydu geçişi, bir günü bulutlu.
3. **Yapay zekâ katmanı:** Gemi başına anomali, gemiler arası kümeleme, poşet ayıklama, balıkçı doğrulaması.
4. **Arayüz:** Butonlarla ilerleyen, az yazılı, rol bazlı ekranlar; sesli anlatım.
5. **Test:** Senaryo sonuçlarının (uyarı zamanı, yanlış alarm, güven) her derlemede kontrolü.
6. **Pilot (hackathon sonrası):** 3 ay, 5 gemi, 10 balıkçı teknesi; gerçek veriyle IBM Granite modelleri.

**Teknolojiler:**

- **Hackathon:** HTML, CSS, JavaScript ve SVG ile tarayıcıda çalışan tek dosyalık simülasyon; Python ve mapshaper ile kıyı çizgisi işleme; Web Speech API ile Türkçe sesli anlatım; GitHub Actions ve GitHub Pages ile yayın.
- **Pilot:** ESP32, iki basınç transmitteri ve 4G modem; bulut veri toplama; IBM Granite TSPulse (zaman serisi anomali tespiti) ve Granite TTM (3 günlük risk tahmini). [15]

**Veri kaynakları:**

- **Hackathon:** Natural Earth 10 m kıyı çizgisi [16]; iskele konumları ve hat bilgileri; literatürden filtre tıkanma eşikleri [7]; müsilaj derinliği ve zamanlaması için haberler ve çalışmalar [1][2][17].
- **Pilot:** Gemi ΔP ve konum ölçümleri; AIS; balıkçı bildirimleri; doğrulama için su numuneleri, Bakanlık izleme istasyonları ve Sentinel-2 uydu görüntüleri. [18]

**Minimum uygulanabilir ürün (hackathon süresinde yapılanlar):**

- Gerçekçi 10 günlük Marmara simülasyonu: 7 hat, 17 gemi, 6 balıkçı teknesi, 21 balıkçı bildirimi.
- Yapay zekâ katmanı: gemi başına anomali, kümeleme, poşet ayıklama, balıkçı doğrulaması.
- Üç harita görünümü: gemilerin gördüğü, uydunun gördüğü, gerçek durum.
- Anlatımlı oynatma ve Türkçe sesli anlatım; önemli anlarda durur ve açıklar.
- "Neden?" açıklama ekranı; rol bazlı öneriler (belediye, kaptan, balıkçı); gemi detay kartı.
- 10 günün özeti; etki paneli; gerçek parça fiyatlarıyla maliyet hesaplayıcı; iş modeli sekmesi.

**Maliyet (gemi başına, Kasım 2026, KDV dahil):**

| Kalem | Fiyat |
|---|---|
| 2 × basınç transmitteri, 0–4 bar, 4–20 mA (Atek BCT22-P, filtre girişi ve çıkışı) [19] | 6.669 TL |
| Endüstriyel 4G modem (SIM7600G-H DTU) [20] | 7.155 TL |
| ESP32 mikrodenetleyici [21] | 460 TL |
| Su geçirmez kutu, güç, kablo, montaj (varsayım) | ~3.200 TL |
| **Kurulum toplamı** | **≈17.500 TL** |
| Yıllık veri hattı (Turkcell M2M-IOT 1 GB, taahhütsüz 219 TL/ay) [22] | 2.628 TL |
| Yıllık kalibrasyon ve bakım payı (varsayım) | ~470 TL |
| **Yıllık işletme** | **≈3.100 TL** |

İDO, Şehir Hatları ve BUDO'nun 83 gemisinin tamamına kurulum ≈1,45 milyon TL. Bu, 2021'de balıkçılara ödenen tek seferlik 8,2 milyon TL desteğin yaklaşık %18'i. Daha hassas tek parça sıvı fark basınç sensörü (ör. Belimo 22WDP, ≈14.068 TL) [23] seçilirse kurulum gemi başına ≈25.000 TL'ye çıkar.

**İş modeli (özet, fiyatlar hipotez):** Feribot işletmesine "Filtre Bekçisi" aboneliği (kurulum 25.000 TL/gemi + 1.500 TL/gemi/ay), belediyelere müsilaj haritası ve uyarı servisi (25.000 TL/ay), balıkçıya ücretsiz uygulama. 83 gemi ve 3 belediyeyle ≈2,39 milyon TL/yıl tekrar eden gelir; gemi başına brüt kâr ≈%83. Ayrıntı: [is-modeli.md](is-modeli.md).

**Uygulanabilirlik:** Gemi, enerji ve rota zaten var; gemiye yalnız küçük bir sensör kutusu eklenir, soğutma devresine müdahale edilmez. Pilot teklifi: 3 ay, 5 gemi, kurulum bizden; Mudanya hattı (BUDO) veya Eskihisar–Topçular (İDO). Tek bir planlanmamış duruş ya da sefer iptali önlenirse işletme aboneliğe geçer.

## Özgünlük ve Yenilikçilik

| Bugünkü yöntem | Sınırı | Vapurgöz |
|---|---|---|
| Uydu | Yalnız yüzey; bulutlu günde kör | Su altını, her havada ölçer |
| İHA ve tekne taraması | Pahalı, kısa süreli, ekip ister | Zaten yapılan seferde, ek sefer yok |
| Sabit izleme istasyonu (150) | Sabit nokta, seyrek numune | Hareketli, 10 dakikada bir ölçüm |
| Dalgıç ve balıkçı gözlemi | Tesadüfi, kayda geçmiyor | Konumlu, kayıtlı, haritaya bağlı |

- **Mevcut altyapıyı sensöre çevirmek:** Gemilerin zaten yaşadığı bir sorunu, filtre tıkanmasını, ölçüme dönüştürüyoruz. Yeni şamandıra ya da araştırma gemisi gerekmiyor.
- **Kalabalık doğrulaması:** Tek sensöre güvenmek yerine birden çok geminin birlikte tepki vermesi aranıyor; çöp ve poşet kaynaklı yanlış alarmlar ayıklanıyor.
- **Balıkçıyı ortak yapmak:** Ağın indiği derinlik müsilajın yoğun olduğu katman; balıkçının bildirimi hem uyarıyı doğruluyor hem de modele etiket oluyor.
- **Açıklanabilir uyarı:** Her kararın gerekçesi kullanıcıya gösteriliyor.

Uyduyla rakip değiliz, onu tamamlıyoruz. Yaklaşımın mevcut çalışmalardan ne ölçüde ayrıştığını pilotta İTÜ'nün gemi makine sistemleri projesi ve uydu tabanlı tespit çalışmalarıyla karşılaştırarak değerlendireceğiz.

## Sürdürülebilirlik Etkisi

- **Çevresel:** Müsilaj yayılmadan erken müdahale. Uzun vadede müsilajın tekrar başladığı noktaların haritası, azot-fosfor kaynaklarının (atıksu deşarjı, nehir ağzı) bulunmasına ve azaltılmasına veri sağlar. Katkı verdiği hedef: SKA 14 (Sudaki Yaşam).
- **Sosyal:** Küçük balıkçının ağ ve mazot kaybının azalması; uygulama balıkçıya ücretsiz. SKA 8 (İnsana Yakışır İş ve Ekonomik Büyüme).
- **Ekonomik:** Vapurlarda motor yavaşlaması, arıza ve sefer iptalinin önlenmesi; belediyenin ekibini doğru yere göndermesi. SKA 11 (Sürdürülebilir Şehirler).

**Simülasyon sonuçları (gerçek ölçüm değildir):**

| Gösterge | Sonuç |
|---|---|
| Uydudan önce uyarı | Adalar açığı 4 gün, Mudanya–Gemlik 2,9 gün (yüzeye çıkma gecikmesi ve bulut senaryo varsayımı) |
| Model güveni | %85 (her iki bölge, 2'şer vapur + balıkçı bildirimi; bildirim olmadan %69) |
| Balıkçı bildirimi | Adalar'da ilk bildirim vapur uyarısından ~1 gün, Mudanya'da ~1,3 gün önce geldi |
| Yanlış alarm | Poşet kaynaklı tek gemi sıçraması ayıklandı; başka yanlış uyarı yok |
| Önlenen motor yavaşlaması | 91 saat (sensörsüz, her gece temizliğe göre; 17 gemi, 10 gün) |

**Pilotta izlenecek ölçülebilir göstergeler:**

| Gösterge | Nasıl izlenecek |
|---|---|
| Erken uyarı süresi (gün) | Vapurgöz uyarısının tarihi ile uydu (Sentinel-2) ya da Bakanlık gözleminin tarihi arasındaki fark |
| Doğrulama oranı ve yanlış alarm oranı | Her uyarı bölgesinden su numunesi; balıkçı bildirimleriyle örtüşme |
| Önlenen motor yavaşlaması ve sefer iptali | Filtre %60 doluluğa ulaşmadan temizlenen olay sayısı; işletmenin bakım ve sefer kayıtlarıyla pilot öncesi ve sonrası karşılaştırma |
| Balıkçı katılımı | Aktif tekne sayısı, haftalık bildirim sayısı, uyarı sonrası boşa ağ atma beyanı (kısa anket) |
| Kapsama | Günlük ölçüm yapılan deniz alanı (km²) ve rota uzunluğu |
| Kaynak eşleştirme (uzun vade) | Tekrar eden müsilaj noktalarından atıksu deşarj noktalarıyla eşleşenlerin sayısı |

Müsilaj miktarında ya da kirlilik yükünde azalma gibi sonuçlar uygulama verisinden tek başına çıkarılmayacak; Bakanlık ve üniversite ölçümleriyle ayrıca doğrulanacak.

## Riskler ve Önlemler

| Risk | Tür | Önlem |
|---|---|---|
| Müsilajı yosun, çöp, denizanasından ayıramamak | Teknik | Gemiler arası kümeleme; ani sıçrama filtresi; pilotta su numunesiyle etiketlenmiş veriyle modeli eğitmek |
| Derinlik sınırı: gemiler suyu birkaç metreden alır, müsilaj 20–30 m'de yoğunlaşabilir | Teknik | Derin katmanı balıkçı bildirimleriyle tamamlamak; uyarı süresi iddiasını pilotla ölçmeden kesin sunmamak |
| Sensör kayması veya arızası | Teknik | Her geminin kendi normaline göre çalışan model; yıllık kalibrasyon payı; arızalı sensörü otomatik işaretlemek |
| Veri iletiminin kopması | Veri | Kutu veriyi saklar, bağlantı gelince gönderir |
| Pilotta gerçek müsilaj olayı yaşanmaması | Veri | Filtre bakımı her yıl gerekli olduğundan Filtre Bekçisi değeri müsilajsız yılda da sürer; geçmiş bakım kayıtlarıyla geriye dönük test |
| Balıkçıların bildirim yapmaması | Kullanıcı | Tek tuşlu, ücretsiz uygulama; karşılığında günlük "ağ atma" uyarısı; kooperatif üzerinden tanıtım |
| Balıkçı konum verisinin gizliliği | Kullanıcı | Konumlar 10 km hücre düzeyinde paylaşılır, kişisel av noktaları gösterilmez |
| Yanlış alarmla güven kaybı | Kullanıcı | Her uyarıda güven skoru ve "Neden?" gerekçesi; düşük güvende yalnız "izleniyor" uyarısı |
| Armatör ve klas onayı | Operasyonel | Soğutma devresine müdahale etmeyen dış bağlantı; pilota belediye iştiraki işletmeyle başlamak |
| Maliyet belirsizliği | Operasyonel | Parça fiyatları perakende, montaj varsayım; pilot öncesi toplu alım teklifi |

## Kaynaklar

**Araçlar ve modeller**

- Tarayıcı simülasyonu: HTML, CSS, JavaScript, SVG; Web Speech API (Türkçe ses)
- Kıyı çizgisi işleme: Python ve mapshaper: https://mapshaper.org
- Yayın: GitHub Actions ve GitHub Pages: https://sayko89.github.io/kodluyoruz/
- Pilot için modeller: IBM Granite Time Series (TSPulse, TTM) [15]

**Veri setleri**

- Natural Earth 10 m kıyı çizgisi [16]
- Pilot: gemi ölçümleri, AIS, balıkçı bildirimleri, Sentinel-2 [18], Bakanlık izleme istasyonları [10]

**Donanım (gemi başına)**

- 2 × basınç transmitteri [19], 4G modem [20], ESP32 [21], su geçirmez kutu, M2M veri hattı [22]

**İnsan kaynağı**

- Hackathon: 3 kişilik Periapsis takımı (simülasyon, yapay zekâ katmanı, arayüz, iş modeli ve araştırma)
- Pilot: gemi makine danışmanı, işletmenin teknik ekibi, balıkçı kooperatifi temsilcisi, numune analizi için üniversite laboratuvarı

**Dış kaynaklar ve bağlantılar**

1. NTV, 17 Kasım 2026, müsilaj Marmara'ya geri döndü: https://www.ntv.com.tr/turkiye/denizin-altinda-sessiz-tehlike-musilaj-marmaraya-geri-dondu-1751235
2. NTV, 18 Kasım 2026, balıkçılar balık yerine müsilaj çekiyor: https://www.ntv.com.tr/gundem/denizdeki-tehlike-buyuyor-balikcilar-balik-yerine-musilaj-cekiyor-1751414 · Politikam, 16 Kasım 2026: https://www.politikam.com/gemlik-korfezinde-musilaj-30-metre-derinlige-ulasti-narli-ve-kapakli-arasinda-dalgiclar-yogun-tabakayi-goruntuledi
3. Sözcü, 3.447 balıkçı ve 8,2 milyon TL destek: https://www.sozcu.com.tr/bakan-pakdemirli-denizi-midyeler-temizleyecek-wp6747029
4. Forbes Türkiye, gelir kaybı %55, gider artışı %276, 500 milyon TL: https://www.forbes.com.tr/surdurulebilirlik/marmara-yi-musilaj-yeniden-sardi-balikcilar-sezon-sonu-500-milyon-lira-kayip-bekliyor
5. Bianet / The Atlantic, balık satışı %70 düştü: https://bianet.org/haber/iklim-degisikligi-mide-bulandirici-olacak-256162
6. Cumhuriyet, tür çeşitliliği %25 azaldı: https://www.cumhuriyet.com.tr/ekonomi/hamsi-istavrit-kolyoz-musilaj-sonrasi-balik-cesitliligi-yuzde-25-2214871
7. Usluer vd., müsilajın gemi soğutma sistemine etkisi: https://dergipark.org.tr/en/download/article-file/2389795
8. İTÜ, TÜBİTAK 1001 "Müsilajın Gemi Makine Sistemleri Üzerindeki Etkileri ve Risk Analizi": https://ituboa.itu.edu.tr/proje-yayin/i-t%C3%BC-ica-i-%C5%9Fbirli%C4%9Fi/tubitak-1001
9. Haber Denizde, müsilaj gemilere zarar veriyor: https://www.haberdenizde.com/denizde-gundem/marmarada-musilaj-gemilere-zarar-veriyor/
10. Aksiyon ve 7deniz, ileri arıtma ve izleme istasyonları: https://www.aksiyon.com.tr/marmara-denizi-nde-musilajla-mucadelede-ileri-biyolojik-aritma-tesisi-suresi-sona-erdi-156455 · https://www.7deniz.net/marmarada-musilaja-karsi-siki-takip-55-tesis-kapatildi
11. AA, Prof. Dr. Mustafa Sarı, müsilaj erken uyarı sistemi: https://www.aa.com.tr/tr/turkiye/prof-dr-sari-marmara-denizi-icin-musilaj-erken-uyari-sistemi-kurmamiz-lazim/2263882
12. Bianet, müsilajın üç tetikleyicisi: https://bianet.org/haber/musilaj-ile-mucadele-icin-organik-atiklar-kompost-edilmeli-305214
13. Filo bilgileri: Dünya (İDO) https://www.dunya.com/sirketler/tam-yol-ileri-diyen-idoda-filo-buyuyor-haberi-773269 · Şehir Hatları https://www.feribotseferleri.com.tr/sirketler/sehir-hatlari · BUDO https://www.feribotseferleri.com.tr/sirketler/budo
14. Aquatic Research, İstanbul su ürünleri kooperatifleri: https://dergipark.org.tr/en/pub/aquatres/issue/36543/413754
15. IBM Granite Time Series (TSPulse, TTM): https://www.ibm.com/granite/docs/models/time-series
16. Natural Earth: https://www.naturalearthdata.com/
17. NTV, müsilaj 20–30 m'de yoğunlaşıyor: https://www.ntv.com.tr/turkiye/galeri-marmarada-endiselendiren-goruntu-2021-yilina-benzer-bir-kriz-yasanabilir,bjhPOQo_HUGmmQTUQFdr3Q
18. Sentinel-2 ile müsilaj tespiti: https://dx.doi.org/10.30897/ijegeo.957284
19. Atek BCT22-P basınç transmitteri (EMOS): https://www.emosmarketing.com/kategori/basinc-transmitterleri
20. SIM7600G-H 4G DTU (SAMM Market): https://market.samm.com/en/sim7600g-h-4g-dtu-en
21. ESP32 WROOM 32D (Robotistan): https://www.robotistan.com/esp32-wroom-32d-gelistirme-karti
22. Turkcell M2M paketleri: https://www.turkcell.com.tr/kurumsal/paket-ve-tarifeler/m2m-paketleri
23. Belimo 22WDP sıvı fark basınç sensörü (Kontrolyum): https://www.kontrolyum.com/liquid-for-analog-output-signal-differential-pressure-sensors-transmitters?pg=1

## Görsel / Prototip / Demo

**Canlı demo:** https://sayko89.github.io/kodluyoruz/ · **Sunum:** https://sayko89.github.io/kodluyoruz/sunum/ · **Kod:** https://github.com/sayko89/kodluyoruz

![Vapurgöz demosu: Gün 3'te Adalar açığında müsilaj uyarısı](demo.png)

**Temel kullanıcı akışı:** "10 günü izle" → Vapurlar ölçer → Su altında müsilaj başlar (uydu göremez) → Balıkçı "ağıma müsilaj geldi" der → Yapay zekâ uyarı verir → "Neden?" ile gerekçe → Rol seç (belediye / kaptan / balıkçı) ve tek düğmeli öneri → Uydu günler sonra görür → 10 günün özeti → Etki ve maliyet.

**Çalışan özellikler:** Anlatımlı ve sesli 10 günlük simülasyon; üç harita görünümü (gemiler / uydu / gerçek durum); yapay zekâ ile müsilaj uyarısı ve poşet ayıklama; balıkçı bildirimleri ve güven artışı; "Neden?" ekranı; rol bazlı öneriler; gemi detay kartı (basınç farkı, doluluk, 24 saatlik grafik); zaman çizelgesinde tıklanabilir olaylar; 10 günün özeti; etki paneli; maliyet hesaplayıcı; iş modeli sekmesi.

**Henüz yalnız simülasyonda olanlar (tamamlanmamış):** Gerçek gemi ölçümü ve sensör donanımı, gerçek balıkçı uygulaması, AIS entegrasyonu, IBM Granite TSPulse/TTM entegrasyonu ve risk tahmini. Demodaki bütün gemi, müsilaj ve bildirim verileri senaryo verisidir ve ekranda "Senaryo simülasyonu" olarak etiketlidir.
