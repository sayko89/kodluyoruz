# Vapurgöz

*Her vapur, Marmara’nın gözü.*

**Vapurlar müsilajı uydudan önce görür.** Vapurların motor soğutma suyu filtresine takılan küçük bir basınç sensörü, Marmara'da her gün seyreden gemileri müsilaj ölçüm noktasına çeviriyor. Balıkçılar da ağlarına müsilaj geldiğinde tek tuşla bildiriyor. Yapay zekâ bu iki kaynağı birleştirip müsilajı daha yüzeye çıkmadan haritada gösteriyor.

**Canlı demo:** https://sayko89.github.io/kodluyoruz/

**Sunum:** https://sayko89.github.io/kodluyoruz/sunum/ (11 sayfa, animasyonlu; ok tuşlarıyla ilerler, F tam ekran, N konuşma notları)
**Etkinlik:** IBM x Kodluyoruz Sürdürülebilirlik Hackathonu · Konu 8: Deniz ve Okyanusların Korunması, Deniz Kirliliğiyle Mücadele

> Bu repo bir **proje fikri ve tarayıcı simülasyonudur**. Gemi ölçümleri, balıkçı bildirimleri ve müsilaj bölgeleri senaryodan gelir, gerçek ölçüm değildir.

<p align="center"><img src="docs/demo.png" alt="Demo: gemilerin ölçtüğü müsilaj haritası, balıkçı bildirimi ve uyarı" width="95%"></p>

## Sorun

- **Müsilaj su altında başlıyor.** 16–18 Kasım 2026'da Gemlik Körfezi'nde müsilaj 5–30 metre derinlikte görüntülendi. Onu uydu değil dalgıçlar buldu. Müsilaj sonbaharda derinde oluşuyor, kış boyunca orada kalıyor, ancak ilkbahar-yazda yüzeye çıkabiliyor.
- **Uydu yalnız yüzeyi görüyor,** bulutlu havada hiç göremiyor.
- **Zararı herkes ödüyor:** Balıkçı "ağ atamıyoruz" diyor; müsilaj gemilerin soğutma filtrelerini tıkıyor ve makineyi durdurabiliyor; kıyı turizmi etkileniyor.

Kaynaklar ve ayrıntı: [docs/is-modeli.md](docs/is-modeli.md)

## Çözüm

1. **Müsilaj filtreyi tıkar.** Vapur motorunu deniz suyuyla soğutur; su bir filtreden geçer.
2. **Sensör basıncı ölçer.** Filtre tıkandıkça giriş ve çıkış arasındaki basınç farkı artar.
3. **Balıkçı bildirir.** Ağ 10–20 metreye, yani müsilajın yoğunlaştığı katmana iner. Ağa müsilaj gelince balıkçı tek tuşa basar.
4. **Yapay zekâ haritaya işler.** Aynı bölgede birden çok gemi kendi normalinden saparsa ve balıkçı bildirimi de bunu doğrularsa müsilaj uyarısı verir. Tek gemide ani bir sıçramayı çöp sayar, alarm vermez.
5. **Uyarı doğru kişiye gider.** Belediyeye "toplama ekibini gönder", kaptana "filtreyi temizle", balıkçıya "bugün burada ağ atma".

## Demoda neler var?

- **Anlatımlı 10 gün:** "10 günü izle" ile başlar. Simülasyon önemli anlarda durur, olanı sesli anlatır ve anlatım bitince kendiliğinden devam eder. Sunumda hiçbir şeye basmadan baştan sona oynatılabilir. Boşluk tuşu oynat/devam, "Ses" düğmesi sesi kapatır.
- **Üç harita görünümü:** *Gemilerin gördüğü*, *Uydunun gördüğü* (bulut dahil) ve *Gerçek durum* (senaryodaki su altı müsilaj).
- **Gemiler ve balıkçı tekneleri:** Gemi tipine göre silüetler ve dümen suyu izi. Gemi kenarının rengi filtre durumunu gösterir: yeşil normal, mor normalinden hızlı tıkanıyor, turuncu temizlik zamanı. Balıkçı bildirimleri haritada derinliği yazan sarı iğnelerle görünür. Gece harita kararır, iskele ışıkları yanar.
- **Gemiye dokun:** Filtre basınç farkı (mbar), doluluk göstergesi ve son 24 saatin grafiği.
- **"Neden?":** Her uyarıda model güveni, hangi geminin ne kadar saptığı ve hangi balıkçı bildirimlerinin doğruladığı.
- **Rol seç:** Belediye, kaptan, balıkçı için tek öneri, tek buton.
- **Sekmeler:** Olaylar, Yapay zekâ (modelin adımları, canlı sayılar), Etki (sürdürülebilirlik zinciri, kaynaklı rakamlar), İş modeli (müşteriler, fiyat hipotezi, pilot teklifi, maliyet hesaplayıcı).
- **10 günün özeti:** Bulunan bölgeler, uydudan kaç gün önce, engellenen yanlış alarm, balıkçı doğrulamaları, önlenen motor yavaşlaması.

## Yapay zekâ nasıl çalışıyor?

| Adım | Demoda | Pilotta |
|---|---|---|
| 1. Gemi başına anomali | Tıkanma hızı = son 9 seyir ölçümünde basınç farkının eğimi. Geminin son 5 günlük normaline göre z-skoru (medyan / MAD); z > 3 anormal. | IBM Granite TSPulse (zaman serisi anomali tespiti) |
| 2. Gemiler arası kümeleme | Son 12 saatteki anormal ölçümler 10 km'lik hücrelerde kümelenir; 2+ farklı gemi ve 8+ ölçüm → müsilaj. | Aynı yaklaşım + AIS konumu |
| 3. Tek gemi sıçraması | Tek gemi, tek an, komşular normal → çöp/poşet, alarm yok. | Aynı |
| 4. Balıkçı doğrulaması | Son 3 gün, 35 km içindeki bildirimler model güvenini artırır. | Bildirimler etiketli eğitim verisi olur |
| 5. Risk tahmini | Yok (yol haritası) | Deniz sıcaklığı + rüzgâr + geçmiş ölçüm, IBM Granite TTM |

## Senaryo sonuçları

| | Sonuç |
|---|---|
| Adalar açığı | Balıkçı bildirimi Gün 2'de, vapur uyarısı Gün 3 10:30'da (güven %85). Uydu ilk kez Gün 7'de gördü: **4 gün önce** |
| Mudanya–Gemlik açıkları | Balıkçı bildirimi Gün 5'te, vapur uyarısı Gün 6 14:30'da (güven %85). Uydu ilk kez Gün 9'da gördü: **2,9 gün önce** |
| Yanlış alarm | Vapur 3'e takılan poşet ayıklandı; başka yanlış uyarı yok |
| Motor yavaşlaması | Sensörsüz, her gece temizliğe göre 91 saat önlendi (17 gemi, 10 gün) |

Filtre %60 tıkandığında ana makine yavaşlama moduna geçiyor ([Usluer vd.](https://dergipark.org.tr/en/download/article-file/2389795)). Uyarı süreleri senaryo varsayımlarına bağlıdır; gerçek fark pilotla ölçülecek.

## Simülasyonun varsayımları

- **Harita:** Natural Earth 10m kıyı şeridi; gerçek iskelelere yakın 7 hat (Yenikapı–Yalova, Yenikapı–Bandırma, Kadıköy–Adalar, Eskihisar–Topçular, Mudanya–Yenikapı, Tekirdağ–Marmara Adası, Çanakkale–İstanbul transit).
- **Seferler:** Vapurlar 07:00–22:00 arası, 18–50 km/sa hızla gider; iskelede 20 dakika bekler, gece limandadır. Ölçüm yalnız seferde alınır.
- **Sensör:** Basınç farkı 10 dakikada bir, ±2,5 mbar gürültüyle ölçülür; temiz filtre ≈ 40 mbar. Doluluk %45'e gelince kaptana hatırlatma gider.
- **Müsilaj:** İki olay su altında başlar, günde ~2 km sürüklenir, yaklaşık 3 gün sonra yüzeyde görünür. Derin katman yüzeye yakın katmandan ~1,2 gün önce oluşur.
- **Balıkçılar:** 6 tekne 05:00'te çıkar, 10:00'da döner; ağa müsilaj gelince %80 olasılıkla bildirir.
- **Uydu:** İki günde bir 11:00'de geçer; bazı geçişler bulutludur.

## Ne kadar gerçekçi?

| Parça | Durum |
|---|---|
| Müsilaj filtreyi tıkıyor, basınç farkı artıyor | ✅ Belgelenmiş (vaka çalışması, İTÜ TÜBİTAK 1001 projesi, gemi mühendisleri) |
| Gemiye sensör + veri gönderici | ✅ Teknik olarak basit; asıl iş armatör ve klas onayı |
| Derin katmanı görmek | ⚠️ Vapurlar suyu sığdan alır; derin katman için balıkçı bildirimi gerekir |
| Müsilajı yosun, çöp ve denizanasından ayırmak | ⚠️ Açık soru; balıkçı bildirimleri ve su numunesiyle doğrulanacak |
| Uydudan önce uyarı süresi | ⚠️ Senaryo varsayımı, pilotla ölçülecek |

## İş modeli

- **Kim öder?** Feribot ve vapur işletmeleri (İDO ~50 gemi, Şehir Hatları 28, BUDO 5), "Filtre Bekçisi" aboneliğiyle arıza ve sefer iptalini önlemek için. Belediyeler ve kamu, müsilaj haritası ve uyarı aboneliği için. Balıkçıya uygulama ücretsiz; karşılığında bildirim verisi gelir.
- **Fiyat hipotezi:** Gemi başına kurulum 25.000 TL + 1.500 TL/ay; belediye başına 25.000 TL/ay. 83 gemi + 3 belediyeyle ≈2,4 milyon TL/yıl tekrar eden gelir.
- **Maliyet:** Gemi başına ≈17.500 TL kurulum, ≈3.100 TL/yıl işletme (Kasım 2026 perakende fiyatları).
- **Pilot:** 3 ay, 5 gemi, kurulum bizden; tek bir plansız duruş önlenirse aboneliğe geçiş. Aynı dönemde 1 kooperatifle balıkçı bildirimi pilotu.

Müşteri segmentleri, görüşme soruları, kullanım senaryoları, SWOT ve yol haritası: [docs/is-modeli.md](docs/is-modeli.md)

## Proje yapısı

```
site/index.html                 Demo (tek dosya); tools/build.py ile üretilir, elle düzenlenmez
tools/template.html             Demo kaynağı: simülasyon, yapay zekâ, arayüz
tools/build.py                  Şablona kıyı yolunu ekleyip site/index.html'i üretir
tools/build_coast.py            Natural Earth verisinden Marmara kıyı yolunu üretir
tools/coast.txt                 Üretilmiş kıyı yolu
sunum/                          Sunum kaynağı: slaytlar, ortak stil, görseller
tools/build_sunum.py            Sunumu site/sunum/index.html olarak üretir
site/sunum/                     Yayındaki sunum (üretilir, elle düzenlenmez)
docs/proje-sablonu.md           IBM x Kodluyoruz proje şablonu, doldurulmuş
docs/is-modeli.md               İş modeli, müşteriler, görüşme soruları, SWOT
docs/demo.png                   Ekran görüntüsü
.github/workflows/pages.yml     site/ klasörünü GitHub Pages'e yayınlar
```

Demoyu değiştirmek için `tools/template.html` dosyasını düzenleyip şunu çalıştırın:

```
python tools/build.py tools/coast.txt
```

Sunumu güncellemek için `sunum/slides/` altındaki slaytları düzenleyip `python tools/build_sunum.py` çalıştırın.

Kurulum gerekmez; `site/index.html` herhangi bir tarayıcıda açılır. Sesli anlatım için Chrome, Edge ya da Safari önerilir.

Kıyı şeridi: [Natural Earth](https://www.naturalearthdata.com/) (kamu malı).
