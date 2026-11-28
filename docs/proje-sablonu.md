# IBM x Kodluyoruz: Sürdürülebilirlik Hackathonu Proje Şablonu

**Tema:** Sürdürülebilir Bir Gelecek İçin Teknoloji Tabanlı Yenilikçi Çözümler

## Takım Üyeleri

[İsim Soyisim (Takım Lideri)], [İsim Soyisim], [İsim Soyisim], [İsim Soyisim], [İsim Soyisim]

## Konu ve Proje Adı

**Konu:** 8 — Deniz ve Okyanusların Korunması, Deniz Kirliliğiyle Mücadele

**Proje Adı:** Filtre Haritası — Vapurlardan Yapay Zekâ Destekli Müsilaj Erken Uyarı Ağı

## Problem / Fırsat

**Bugün:** 16–18 Kasım 2026'da Gemlik Körfezi'nde müsilaj 5–30 metre derinlikte görüntülendi. Onu uydu değil dalgıçlar buldu; Gemlik'teki balıkçılar "ağ atamıyoruz" diyor. Müsilaj sonbaharda derinde başlıyor, kış boyunca orada kalıyor ve ancak ilkbahar-yazda yüzeye çıkabiliyor. Yani en tehlikeli dönemde görünmüyor.


2021'de Marmara'yı kaplayan müsilaj, denizi, balıkçıyı ve gemiyi birlikte vurdu:

- **Ekosistem:** 2021 sonrasında Marmara'da balık türü çeşitliliği yaklaşık %25 azaldı; midyelerin yaklaşık %30'u zarar gördü.
- **Balıkçılar:** 2021'de 3.447 balıkçı destek için başvurdu ve yaklaşık 8,2 milyon TL ödendi. Müsilaj dönemlerinde balıkçının gelir kaybı %55, gider artışı %276. 2025 sezonunda balıkçılar 500 milyon TL kayıp beklediğini söyledi.
- **Gemiler:** Müsilaj soğutma suyu filtrelerini tıkıyor. Bir vaka çalışmasına göre filtre %60 tıkandığında ana makine yavaşlama moduna geçiyor.

**Ölçüm boşluğu:** Uydular yalnız yüzeyi görüyor ve bulutta kör. Müsilaj ise yüzeye çıkmadan önce su içinde yoğunlaşıyor. Marmara'yı sürekli izlemek pahalı; oysa her gün aynı rotalardan geçen onlarca vapur var ve bu vapurların filtreleri müsilaja zaten tepki veriyor.

**Neden önemli:** Müsilajın üç tetikleyicisi var: yüksek deniz sıcaklığı, durgun deniz ve azot-fosfor kirlilik yükü. Bunlardan kontrol edilebilen tek tetikleyici kirlilik yükü. Kirlilik yükünü azaltmak için de müsilajın nerede ve ne zaman başladığını bilmek gerekiyor.

**Hedef müşteriler:** Feribot ve vapur işletmeleri (İDO ~50 gemi, Şehir Hatları 28, BUDO 5), belediyeler ve Bakanlık, balıkçı kooperatifleri (yalnız İstanbul'da 48 kooperatif, 2.698 tekne), araştırma kurumları. Ayrıntı: [is-modeli.md](is-modeli.md).

## Proje Özeti

Filtre Haritası, vapurların motor soğutma suyu filtresine takılan ucuz bir basınç farkı sensörüyle Marmara'daki her vapuru bir müsilaj ölçüm noktasına çevirir. Yapay zekâ her geminin kendi normal tıkanma davranışını öğrenir. Aynı bölgede birden çok gemi birlikte normalinden saparsa müsilaj uyarısı verir, tek gemideki ani sıçramayı çöp sayıp alarm vermez. Sonuçlar saat saat güncellenen bir haritada ve her kullanıcıya tek bir öneri olarak sunulur.

**Hedef kitle ve ihtiyaçları:**

- **Belediyeler ve çevre kurumları:** Toplama ekiplerini müsilaj yayılmadan doğru bölgeye göndermek; müsilajın başladığı yeri kara kaynaklarıyla (atıksu deşarjı, nehir ağzı) eşleştirmek.
- **Vapur ve feribot işletmeleri, kaptanlar:** Filtreyi motor yavaşlamadan önce temizlemek; arıza ve sefer iptalini azaltmak.
- **Balıkçılar:** Ağ atmadan önce hangi bölgenin riskli olduğunu bilmek.
- **Üniversiteler:** Sürekli, ucuz deniz verisi.

## Çözüm Önerisi

1. **Ölç:** Filtrenin giriş ve çıkışı arasındaki basınç farkı sürekli ölçülür. Konum, gemilerin zaten yayınladığı AIS verisinden gelir.
2. **Gemi başına anomali (yapay zekâ):** Her geminin tıkanma hızı, kendi son 48 saatlik normaline göre değerlendirilir. Sabit eşik kullanılmaz, çünkü her geminin filtresi, rotası ve bakımı farklıdır.
3. **Gemiler arası kümeleme (yapay zekâ):** 12 saat içinde, birbirine yakın en az iki gemi birlikte ve birkaç saat boyunca saparsa müsilaj uyarısı verilir. Tek gemi, tek saatlik sıçrama çöp/poşet sayılır.
4. **Açıkla:** Her uyarıda model güveni, hangi gemilerin ne kadar saptığı ve kararın gerekçesi gösterilir.
5. **Bildir:** Belediyeye "ekibi gönder", kaptana "filtreyi temizle", balıkçıya "bu bölgede ağ atma" önerisi; araştırmacılara harita.

## Geliştirme Yöntemleri ve Uygulanabilirlik

**Balıkçı bildirimi:** Vapurlar suyu birkaç metreden alır; müsilaj sonbaharda 8–18 m'de yoğunlaşır. Balıkçının ağı tam bu katmana iner. Balıkçılar tek tuşla "ağıma müsilaj geldi" der; bu konumlu bildirimler hem derin katmanı gösterir hem de yapay zekâ için doğrulanmış etiket olur. Karşılığında balıkçı "bugün nerede ağ atma" bilgisini alır.

**İş modeli (özet):** Feribot işletmesine "Filtre Bekçisi" aboneliği (kurulum 25.000 TL/gemi + 1.500 TL/gemi/ay, hipotez), belediyelere müsilaj haritası + uyarı aboneliği (25.000 TL/ay, hipotez), balıkçıya ücretsiz uygulama. 83 gemi + 3 belediyeyle ≈2,4 milyon TL/yıl tekrar eden gelir; gemi başına brüt kâr ≈%83. Pilot: 3 ay, 5 gemi, kurulum bizden; tek bir plansız duruş önlenirse aboneliğe geçiş. Ayrıntı, müşteri görüşmesi soruları, kullanım senaryoları ve SWOT: [is-modeli.md](is-modeli.md).

**Teknolojiler:** Tarayıcıda çalışan simülasyon ve arayüz (HTML, CSS, JavaScript, SVG), GitHub Pages. Pilotta: ESP32 + fark basınç sensörü + GSM/LoRa, AIS verisi, IBM Granite TSPulse (anomali tespiti) ve Granite TTM (risk tahmini).

**Hackathon süresinde yapılanlar (MVP):**

- Gerçekçi senaryo simülasyonu: gerçek Marmara kıyı şeridi, gerçek iskelelere yakın 7 hat, 17 gemi, sefer saatleri ve hızları, 10 dakikada bir gürültülü basınç farkı ölçümü, 10 gün.
- Yapay zekâ katmanı: her gemi için tıkanma hızı (eğim) ve geminin kendi normaline göre anomali tespiti; gemiler arası mekânsal kümeleme; poşet gibi tekil sıçramaları ayıklama.
- Anlatımlı oynatma: simülasyon önemli anlarda durur ve ne olduğunu açıklar.
- Üç harita görünümü: gemilerin gördüğü, uydunun gördüğü, gerçek durum.
- "Neden?" açıklama ekranı, rol bazlı öneriler (belediye, kaptan, balıkçı), gemi detay kartı.
- Balıkçı tekneleri ve "ağıma müsilaj geldi" bildirimleri; yapay zekâ uyarısını doğruluyor (model güveni %69 → %85).
- Sesli anlatım, gemi silüetleri, gece-gündüz; iş modeli sekmesi (müşteriler, fiyat hipotezi, pilot teklifi).
- Sürdürülebilirlik paneli ve gerçek parça fiyatlarıyla maliyet hesaplayıcı.

**Maliyet (gemi başına, Kasım 2026, KDV dahil):**

| Kalem | Fiyat |
|---|---|
| 2 × basınç transmitteri, 0–4 bar, 4–20 mA (Atek BCT22-P, filtre girişi ve çıkışı) | 6.669 TL |
| Endüstriyel 4G modem (SIM7600G-H DTU) | 7.155 TL |
| ESP32 mikrodenetleyici | 460 TL |
| Su geçirmez kutu, güç, kablo, montaj (varsayım) | ~3.200 TL |
| **Kurulum toplamı** | **≈17.500 TL** |
| Yıllık veri hattı (Turkcell M2M-IOT 1 GB, taahhütsüz 219 TL/ay) | 2.628 TL |
| Yıllık kalibrasyon ve bakım payı (varsayım) | ~470 TL |
| **Yıllık işletme** | **≈3.100 TL** |

17 gemilik bir filo için kurulum ≈297.500 TL, yıllık işletme ≈52.700 TL. Kurulum, 2021'de balıkçılara ödenen tek seferlik 8,2 milyon TL desteğin yaklaşık %3,6'sı. Daha hassas tek parça sıvı fark basınç sensörü (ör. Belimo 22WDP, ≈14.068 TL) seçilirse kurulum gemi başına ≈25.000 TL'ye çıkar. Filo için havuz M2M tarifesi veri maliyetini düşürür.

**Uygulanabilirlik:** Gemi, enerji ve rota zaten var; gemiye yalnız küçük bir sensör kutusu eklenir. Şehir Hatları gibi belediye iştiraki işletmelerle pilot kurmak kurumsal olarak kolaydır. İlk adım 3–5 vapurla pilot.

## Özgünlük ve Yenilikçilik

- **Mevcut altyapıyı sensöre çevirmek:** Yeni şamandıra ya da araştırma gemisi yerine, her gün zaten seyreden vapurların filtreleri ölçüm aracı olur.
- **Yüzeyin altına ve bulutlu havaya bakmak:** Uydu yalnız açık havada yüzeyi görür; gemi her gün, her havada ölçer.
- **Kalabalık doğrulaması:** Tek bir sensöre güvenmek yerine birden çok geminin birlikte tepki vermesi aranır. Bu, çöp ve poşet kaynaklı yanlış alarmları ayıklar.
- **Açıklanabilir uyarı:** Her uyarının gerekçesi kullanıcıya gösterilir.

## Sürdürülebilirlik Etkisi

**Çevresel:** Müsilaj yayılmadan erken müdahale; uzun vadede müsilajın başladığı yerlerin haritası, azot-fosfor kaynaklarının (atıksu, nehir ağzı) bulunmasına ve azaltılmasına veri sağlar.
**Sosyal:** Balıkçıların geçim kaybının ve kıyı turizmine etkinin azalması.
**Ekonomik:** Vapurlarda motor yavaşlaması ve arızanın önlenmesi; planlı bakım.

**Simülasyon göstergeleri (gerçek ölçüm değildir):**

| Gösterge | Sonuç |
|---|---|
| Uydudan önce uyarı | Adalar açığı 4 gün, Mudanya–Gemlik 2,9 gün (yüzeye çıkma gecikmesi ve bulut senaryo varsayımı) |
| Model güveni | %85 (her iki bölge, 2'şer vapur + balıkçı bildirimi; bildirim olmadan %69) |
| Balıkçı bildirimi | Adalar'da ilk bildirim vapur uyarısından ~1 gün, Mudanya'da ~1,3 gün önce geldi |
| Yanlış alarm | Poşet kaynaklı tek gemi sıçraması ayıklandı; başka yanlış uyarı yok |
| Önlenen motor yavaşlaması | 91 saat (sensörsüz, her gece temizliğe göre; 17 gemi, 10 gün) |

**Pilotta izlenecek göstergeler:**

- **Erken uyarı süresi (gün):** Gemi uyarısı ile uydu ya da resmî gözlem arasındaki fark.
- **Doğruluk:** Uyarıların su numunesiyle doğrulanma oranı; yanlış alarm oranı.
- **Önlenen motor yavaşlaması:** Filtre %60 doluluğa ulaşmadan temizlenen olay sayısı, işletmenin bakım kayıtlarıyla karşılaştırmalı.
- **Kapsama:** Günlük ölçüm yapılan deniz alanı (km²).

## Riskler ve Önlemler

- **Müsilajı yosun, çöp, denizanasından ayıramamak:** Gemiler arası kümeleme ve pilotta su numunesiyle etiketlenmiş veriyle sınıflandırıcı eğitimi.
- **Derinlik sınırı:** Gemiler suyu birkaç metre derinlikten alır; müsilaj 20–30 m'de yoğunlaşabilir. Uyarı süresi iddiası pilotla ölçülmeden kesin sunulmaz.
- **Armatör ve klas onayı:** Sensör, soğutma devresine müdahale etmeyen dış bağlantıyla takılır; pilot belediye iştiraki işletmeyle başlar.
- **Veri iletimi kopması:** Sensör kutusu veriyi saklar, bağlantı gelince gönderir.
- **Maliyet belirsizliği:** Parça fiyatları perakende; montaj ve bakım payı varsayım. Pilot öncesi toplu alım teklifi alınacak.

## Kaynaklar

- Usluer vd., müsilajın gemi soğutma sistemine etkisi: https://dergipark.org.tr/en/download/article-file/2389795
- NTV, müsilaj 20–30 m'de yoğunlaşıyor: https://www.ntv.com.tr/turkiye/galeri-marmarada-endiselendiren-goruntu-2021-yilina-benzer-bir-kriz-yasanabilir,bjhPOQo_HUGmmQTUQFdr3Q
- Bianet, müsilajın üç tetikleyicisi: https://bianet.org/haber/musilaj-ile-mucadele-icin-organik-atiklar-kompost-edilmeli-305214
- Sözcü, 3.447 balıkçı ve 8,2 milyon TL destek: https://www.sozcu.com.tr/bakan-pakdemirli-denizi-midyeler-temizleyecek-wp6747029
- Forbes Türkiye, gelir kaybı %55, gider artışı %276, 500 milyon TL: https://www.forbes.com.tr/surdurulebilirlik/marmara-yi-musilaj-yeniden-sardi-balikcilar-sezon-sonu-500-milyon-lira-kayip-bekliyor
- Cumhuriyet, tür çeşitliliği %25 azaldı: https://www.cumhuriyet.com.tr/ekonomi/hamsi-istavrit-kolyoz-musilaj-sonrasi-balik-cesitliligi-yuzde-25-2214871
- Bianet / The Atlantic, balık satışı %70 düştü: https://bianet.org/haber/iklim-degisikligi-mide-bulandirici-olacak-256162
- Sentinel-2 ile müsilaj tespiti: https://dx.doi.org/10.30897/ijegeo.957284
- IBM Granite Time Series (TSPulse, TTM): https://www.ibm.com/granite/docs/models/time-series
- Atek BCT22-P basınç transmitteri (EMOS): https://www.emosmarketing.com/kategori/basinc-transmitterleri
- SIM7600G-H 4G DTU (SAMM Market): https://market.samm.com/en/sim7600g-h-4g-dtu-en
- ESP32 WROOM 32D (Robotistan): https://www.robotistan.com/esp32-wroom-32d-gelistirme-karti
- Turkcell M2M paketleri: https://www.turkcell.com.tr/kurumsal/paket-ve-tarifeler/m2m-paketleri
- Belimo 22WDP sıvı fark basınç sensörü (Kontrolyum): https://www.kontrolyum.com/liquid-for-analog-output-signal-differential-pressure-sensors-transmitters?pg=1
- İlk demo: https://github.com/ugurfurkanyesil-rgb/filtre-haritasi

## Görsel / Prototip / Demo

**Canlı demo:** https://sayko89.github.io/kodluyoruz/

**Kullanıcı akışı:** "10 günü izle" → Vapurlar ölçer → Su altında müsilaj başlar (uydu göremez) → Yapay zekâ uyarı verir → "Neden?" ile gerekçe → Uydu bulut yüzünden göremez, günler sonra görür → Rol seç (belediye / kaptan / balıkçı) → 10 günün özeti → Etki ve maliyet.

**Çalışan özellikler:** Anlatımlı 10 günlük simülasyon, üç harita görünümü (gemiler / uydu / gerçek durum), yapay zekâ ile müsilaj uyarısı ve yanlış alarm ayıklama, "Neden?" ekranı, rol bazlı öneriler, gemi detay kartı (basınç farkı, doluluk, 24 saatlik grafik), 10 günün özeti, sürdürülebilirlik paneli, maliyet hesaplayıcı.
**Henüz yalnız simülasyonda olanlar:** Gerçek gemi ölçümü, IBM Granite TSPulse/TTM entegrasyonu, risk tahmini.
