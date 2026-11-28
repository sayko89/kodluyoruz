# Filtre Haritası · İş Modeli ve Müşteriler

> Bu belgedeki müşteri cümleleri ve fiyatlar **hipotezdir**; müşteri görüşmeleriyle doğrulanacaktır. Kaynaklı rakamlar en altta listelenmiştir.

## 1. Acı nokta: haberler ne söylüyor?

- **Müsilaj şu an denizde, ama görünmüyor.** 16–18 Kasım 2026'da Gemlik Körfezi'nde müsilaj 5 metreden başlayıp 30 metreye kadar iniyor, 10 metreden sonra yoğunlaşıyor. Bunu uydu değil, dalış merkezi dalgıçları buldu. Müsilaj genellikle sonbaharda başlıyor, kış boyunca derinde kalıyor, bazen ilkbahar ve yazda yüzeye çıkıyor. [1][2]
- **En çok küçük balıkçı zarar görüyor.** Küçük balıkçılar 2020–2021 av sezonunda gelirlerinin yaklaşık %90'ını kaybetti. Gemlik'te kooperatif başkanı "Ağ atamıyoruz, balık vurmuyor" diyor; müsilaj tekne motorlarının soğutma sistemlerini ve ağ makaralarını da etkiliyor. [1][2]
- **Gemiler için güvenlik riski.** Müsilaj soğutma filtrelerini tıkayınca makine durabiliyor; uzmanlara göre bu, liman sahalarında ya da boğaz geçişlerinde kazalara yol açabiliyor, bakım ve sigorta maliyetlerini artırıyor. İTÜ'nün TÜBİTAK 1001 projesi, ticaret gemileri ve hizmet teknelerinin filtrelerini kısa sürede tıkadığını doğruladı. [3][4]
- **Veri yok, suçlama var.** İleri biyolojik arıtma süresi Haziran 2025'te doldu; 169 iş planından yalnız 42'si tamamlandı, oran %51'den %51,7'ye çıktı. Uzmanlar tarafların birbirini suçladığını söylüyor. [5][2]
- **Uzmanlar erken uyarı istiyor.** Prof. Dr. Mustafa Sarı: "Mutlaka Marmara Denizi için müsilaj erken uyarı sistemi kurmamız lazım." [6]

**Odak cümlemiz:** *Müsilaj su altında, görünmeden büyüyor. Bugün onu dalgıçlar ve ağı dolan balıkçılar tesadüfen buluyor. Biz her gün denize çıkan tekneleri sensöre çeviriyoruz.*

## 2. Müşteri segmentleri: "Tam buna ihtiyacım var" diyenler

| Segment | Örnek kurumlar | Müşterinin cümlesi (hipotez) | Ne alır | Kim öder |
|---|---|---|---|---|
| **Feribot ve vapur işletmeleri** | İDO (~50 gemi) [7], Şehir Hatları A.Ş. (28 gemi) [8], BUDO (5 gemi) [9], Kocaeli BB İzmit Körfezi vapurları | "Seferi müsilaj yüzünden iptal etmek ya da makineyi denizin ortasında durdurmak istemiyorum." | **Filtre Bekçisi:** gemi başına tıkanma uyarısı, temizlik zamanı, bakım raporu | İşletme (abonelik) |
| **Belediyeler ve kamu** | Marmara Belediyeler Birliği, İBB, Bursa BB, Kocaeli BB, ÇŞİDB (Marmara Denizi Koruma Eylem Planı, 150 izleme istasyonu) [5] | "Müsilajı basından duymadan önce bilmek, toplama ekibini doğru yere göndermek istiyorum." | **Müsilaj haritası + uyarı API:** bölge bazlı uyarı, haftalık rapor, kaynağa iz sürme | Belediye / kurum (abonelik) |
| **Balıkçı kooperatifleri** | İstanbul'da 48 kooperatif, 3.716 balıkçı, 2.698 tekne [10]; Gemlik Su Ürünleri Kooperatifi | "Ağımı müsilajlı yere atıp mazotu boşa yakmayayım." | **Balıkçı uygulaması:** "bugün nerede ağ atma" + tek tuşla "ağıma müsilaj geldi" bildirimi | Ücretsiz; karşılığında konumlu bildirim (etiketli veri) |
| **Araştırma** | ODTÜ Deniz Bilimleri Enstitüsü (MARMOD), İTÜ Denizcilik, Bandırma Onyedi Eylül Üni. Denizcilik Fak. | "Sürekli, su altı veriye ihtiyacım var." | Ham veri erişimi, ortak proje | Veri lisansı / TÜBİTAK proje ortaklığı |
| **Denizcilik sigortası** | P&I kulüpleri, tekne sigortacıları | "Hangi gemi riskli bölgede, bakımı zamanında mı yapılıyor?" | Filo risk raporu | Veri ortaklığı (sonraki aşama) |

**Neden önce feribot işletmeleri?** Acıyı doğrudan kendi bütçelerinde hissediyorlar (arıza, iptal, bakım). Filo sayısı belli, karar verici az, çoğu belediye iştiraki. Ayrıca kamu tarafına giden harita, bu gemilerin verisinden doğuyor: **bir müşterinin ödediği ürün, ikinci müşterinin verisini üretiyor.**

## 3. Değer önerisi

- **Feribot işletmesi için:** "Filtre tıkanmadan önce haber veririz. Sefer iptali ve motor yavaşlaması yerine planlı temizlik."
- **Belediye için:** "Müsilajı yüzeye çıkmadan, günler önce haritada görürsünüz; ekibi doğru yere gönderirsiniz. Haftalık rapor, kaynağa iz sürme."
- **Balıkçı için:** "Ağ atmadan önce müsilajlı bölgeleri bilirsin. Bildirimin bütün Marmara'yı korur."

## 4. Fiyat hipotezi ve gelir senaryosu

| Ürün | Fiyat (hipotez) | Maliyet |
|---|---|---|
| Filtre Bekçisi · kurulum | 25.000 TL / gemi | ≈17.500 TL donanım + montaj |
| Filtre Bekçisi · abonelik | 1.500 TL / gemi / ay | ≈3.100 TL / gemi / yıl veri + bakım |
| Müsilaj haritası + uyarı API | 25.000 TL / belediye / ay | bulut + destek |
| Balıkçı uygulaması | Ücretsiz | — |

**Senaryo (İDO + Şehir Hatları + BUDO ≈ 83 gemi, 3 belediye):**

- Kurulum geliri: 83 × 25.000 = **2.075.000 TL** (tek sefer)
- Tekrar eden gelir: 83 × 1.500 × 12 + 3 × 25.000 × 12 = 1.494.000 + 900.000 = **≈2,39 milyon TL / yıl**
- Gemi başına brüt kâr: (18.000 − 3.100) / 18.000 ≈ **%83**
- Karşılaştırma: tüm filonun kurulum maliyeti (83 × 17.500 ≈ 1,45 milyon TL), 2021'de balıkçılara ödenen 8,2 milyon TL'lik tek seferlik desteğin yaklaşık **%18**'i. [11]

## 5. Pilot teklifi

- **3 ay, 5 gemi, kurulum bizden.** Tercihen Eskihisar–Topçular (İDO, 14 gemiyle 7/24 sefer [7]) veya Mudanya hattı (BUDO): ikisi de müsilajın sık görüldüğü İzmit ve Gemlik körfezlerinde.
- **Başarı ölçütü:** Tek bir planlanmamış duruş ya da sefer iptali önlenirse işletme aboneliğe geçer.
- **Aynı dönemde:** Gemlik veya Mudanya'dan bir kooperatifle balıkçı bildirimi pilotu (10 tekne).
- **Ölçülecekler:** uyarı ile resmî gözlem / uydu arasındaki gün farkı, balıkçı bildirimleriyle doğrulanma oranı, yanlış alarm oranı, önlenen yavaşlama/duruş.

## 6. Müşteri görüşmesi soruları

Her görüşme 20 dakika; sonunda mentörümüzün önerdiği soruyla kapanır.

**Feribot işletmesi (teknik müdür / baş mühendis):**
1. Son müsilaj döneminde filtrelerle ilgili ne yaşadınız? Kaç sefer iptal ya da gecikme oldu?
2. Bugün filtre tıkanmasını nasıl fark ediyorsunuz? Makine dairesinde hangi ölçümler var?
3. Plansız bir duruş size ne kadara mal oluyor (tamir, sefer iptali, itibar)?
4. Gemilerinize sensör takmanın önünde ne engel olur (klas onayı, teknik ekip, bütçe)?
5. Bu bilgiye ayda ne öderdiniz? Bütçe hangi kalemden çıkar?
6. **Bize nasıl katkı sağlayabilirsiniz?** (pilot gemi, bakım kayıtları, teknik ekip görüşmesi)

**Belediye / çevre birimi:** Müsilajı bugün nereden öğreniyorsunuz? Toplama ekibini neye göre yönlendiriyorsunuz? Erken bilgi size kaç gün kazandırırdı? Hangi bütçe kaleminden alınır? **Bize nasıl katkı sağlayabilirsiniz?**

**Balıkçı / kooperatif:** Müsilajı ilk nerede, hangi derinlikte görüyorsunuz? Kaç gününüz boşa gitti? Telefonla tek tuşla bildirir misiniz, karşılığında ne istersiniz? **Bize nasıl katkı sağlayabilirsiniz?**

## 7. Kullanım senaryoları

1. **Kaptan Murat, Eskihisar–Topçular hattı.** Sabah 08:10'da telefonuna "Filtre %47 dolu, Topçular'da temizle" uyarısı gelir. İskelede 10 dakikada temizlenir; öğlen yoğunluğunda gemi yavaşlama moduna girmez.
2. **İBB çevre birimi.** Pazartesi raporunda "Adalar açığı: 2 vapur + 3 balıkçı bildirimi, güven %85" yazar. Uydu hâlâ temiz gösterirken toplama teknesi bölgeye gönderilir, kıyıdaki atıksu çıkışlarından numune alınır.
3. **Gemlik'ten Ahmet Reis.** Ağı müsilajla dolunca tek tuşa basar. Ertesi sabah uygulama ona "Gemlik açığı riskli, Bozburun tarafı temiz" der; mazot boşa gitmez.

## 8. Alternatifler ve farkımız

| Bugünkü yöntem | Sınırı | Filtre Haritası |
|---|---|---|
| Uydu görüntüsü (Sentinel/Landsat, Google Earth Engine kodu) | Yalnız yüzey; bulutta kör | Su altı ve her hava |
| İHA ile kıyı ölçümü | Kıyıyla sınırlı, periyodik | Açık deniz, her gün |
| Sabit izleme istasyonları (150 nokta) | Seyrek numune, pahalı | Hareketli, sürekli, ucuz |
| Dalgıç ve balıkçı gözlemi | Tesadüfi, kayda geçmiyor | Sisteme bağlı, konumlu, etiketli |

**Farkımız beş cümlede:**
1. Su altını görüyoruz.
2. Yeni altyapı kurmuyoruz; gemiler zaten seyrediyor.
3. Ödeyen bir müşterimiz var (gemi işletmesi); kamu verisi bunun yan ürünü.
4. Her uyarının bir alıcısı ve bir eylemi var (belediye, kaptan, balıkçı).
5. Yapay zekâ kararını açıklıyor ve balıkçı bildirimleriyle sürekli doğrulanıyor.

## 9. SWOT (sürüm 1 · 29 Kasım 2026)

| Güçlü yanlar (bizim elimizde) | Zayıf yanlar (bizim elimizde) |
|---|---|
| Ucuz donanım, mevcut gemiler | Henüz gerçek gemi verisi yok |
| Açıklanabilir yapay zekâ + balıkçı etiketi | Vapurlar suyu sığdan alıyor (derin katman için balıkçı gerekli) |
| Hem kamu hem özel müşteri | Ekibin denizcilik sektöründe bağlantısı az |

| Fırsatlar (dış) | Tehditler (dış) |
|---|---|
| Müsilaj Kasım 2026'da yeniden gündemde | Klas / armatör onay süreçleri uzun olabilir |
| Eylem planının yenilenmesi çağrısı, AB fonları | Belediye bütçe ve ihale süreçleri yavaş |
| İTÜ ve ODTÜ'de ilgili projeler (ortaklık) | Müsilajın olmadığı yıllarda ilgi düşebilir → çözüm: filtre bakımı her yıl gerekli |

## 10. Yol haritası

1. **Şimdi (hackathon):** Simülasyon, yapay zekâ katmanı, balıkçı bildirimi, iş modeli.
2. **0–3 ay:** 5 müşteri görüşmesi (2 feribot işletmesi, 2 belediye, 1 kooperatif); 12 V test düzeneğinde sensör doğrulaması.
3. **3–6 ay:** 5 gemi + 10 balıkçı teknesi pilotu; IBM Granite TSPulse ile anomali modeli.
4. **6–12 ay:** Kaynağa iz sürme (akıntı modeli + atıksu deşarj noktaları) ve "Marmara Karnesi"; mevsimsel risk tahmini (IBM Granite TTM).

## Kaynaklar

1. NTV, 17 Kasım 2026, "Denizin altında sessiz tehlike: Müsilaj Marmara'ya geri döndü": https://www.ntv.com.tr/turkiye/denizin-altinda-sessiz-tehlike-musilaj-marmaraya-geri-dondu-1751235
2. NTV, 18 Kasım 2026, "Balıkçılar balık yerine müsilaj çekiyor": https://www.ntv.com.tr/gundem/denizdeki-tehlike-buyuyor-balikcilar-balik-yerine-musilaj-cekiyor-1751414 · Politikam, 16 Kasım 2026: https://www.politikam.com/gemlik-korfezinde-musilaj-30-metre-derinlige-ulasti-narli-ve-kapakli-arasinda-dalgiclar-yogun-tabakayi-goruntuledi
3. Haber Denizde, "Marmara'da müsilaj gemilere zarar veriyor": https://www.haberdenizde.com/denizde-gundem/marmarada-musilaj-gemilere-zarar-veriyor/
4. İTÜ, TÜBİTAK 1001 "Müsilajın Gemi Makine Sistemleri Üzerindeki Etkileri ve Risk Analizi": https://ituboa.itu.edu.tr/proje-yayin/i-t%C3%BC-ica-i-%C5%9Fbirli%C4%9Fi/tubitak-1001
5. Aksiyon / 7deniz, ileri arıtma süresi ve izleme istasyonları: https://www.aksiyon.com.tr/marmara-denizi-nde-musilajla-mucadelede-ileri-biyolojik-aritma-tesisi-suresi-sona-erdi-156455 · https://www.7deniz.net/marmarada-musilaja-karsi-siki-takip-55-tesis-kapatildi
6. AA, "Prof. Dr. Sarı: Marmara Denizi için müsilaj erken uyarı sistemi kurmamız lazım": https://www.aa.com.tr/tr/turkiye/prof-dr-sari-marmara-denizi-icin-musilaj-erken-uyari-sistemi-kurmamiz-lazim/2263882
7. Dünya, "Tam yol ileri diyen İDO'da filo büyüyor": https://www.dunya.com/sirketler/tam-yol-ileri-diyen-idoda-filo-buyuyor-haberi-773269
8. Şehir Hatları filo bilgisi: https://www.feribotseferleri.com.tr/sirketler/sehir-hatlari
9. BUDO filo bilgisi: https://www.feribotseferleri.com.tr/sirketler/budo
10. Aquatic Research, İstanbul su ürünleri kooperatifleri: https://dergipark.org.tr/en/pub/aquatres/issue/36543/413754
11. Sözcü, balıkçılara 8,2 milyon TL destek: https://www.sozcu.com.tr/bakan-pakdemirli-denizi-midyeler-temizleyecek-wp6747029
