# Filtre Haritası

**Her vapur bir müsilaj sensörü.** Vapurların motor soğutma suyu filtresine takılan bir basınç farkı sensörü, Marmara'da dolaşan her gemiyi bir ölçüm noktasına çeviriyor. Yapay zekâ her geminin kendi normalini öğreniyor. Aynı bölgede birden çok gemi birlikte saparsa müsilaj uyarısı veriyor, tek gemi saparsa bunu çöp sayıp alarm vermiyor.

**Canlı demo:** https://sayko89.github.io/kodluyoruz/  
**Etkinlik:** IBM x Kodluyoruz Sürdürülebilirlik Hackathonu · Konu 8: Deniz ve Okyanusların Korunması, Deniz Kirliliğiyle Mücadele

> Bu repo bir **proje fikri ve tarayıcı simülasyonudur**. Harita temsilidir. Gemi ölçümleri ve müsilaj bölgeleri senaryodan gelir, gerçek ölçüm değildir.

<p align="center"><img src="docs/demo.png" alt="Demo: gemilerin ölçtüğü müsilaj haritası ve uyarı" width="95%"></p>

> **Neden şimdi?** 16–18 Kasım 2026'da Gemlik Körfezi'nde müsilaj 5–30 metrede görüntülendi; uydu değil dalgıçlar buldu, balıkçılar "ağ atamıyoruz" diyor. İş modeli ve müşteriler: [docs/is-modeli.md](docs/is-modeli.md)

## Demoda neler var?

1. **Giriş ekranı:** Üç adımda fikir: müsilaj filtreyi tıkar → sensör basıncı ölçer → yapay zekâ haritaya işler.
2. **Anlatımlı 10 gün:** Simülasyon önemli anlarda durur ve ne olduğunu anlatır: su altında müsilajın başlaması, poşet kaynaklı yanlış alarmın ayıklanması, müsilaj uyarısı, uydunun bulut yüzünden görememesi ve müsilajı ancak günler sonra görmesi.
3. **Üç harita görünümü:** *Gemilerin gördüğü* (son 24 saatte vapurların ölçtüğü), *Uydunun gördüğü* (son uydu görüntüsü, bulut dahil), *Gerçek durum* (senaryodaki su altı müsilaj).
4. **Gemiye dokun:** Filtre basınç farkı (mbar), doluluk göstergesi (%45 temizle, %60 motor yavaşlar) ve son 24 saatin grafiği.
5. **"Neden?":** Her uyarıda model güveni ve hangi geminin normalinden ne kadar saptığı.
6. **Rol seç:** Belediye, kaptan, balıkçı için tek öneri, tek buton.
7. **Sesli anlatım:** Tarayıcının Türkçe sesiyle her an anlatılır; anlatım bitince simülasyon kendiliğinden devam eder (eller serbest sunum). Uyarı, uydu ve bulut için kısa ses efektleri ve hafif deniz sesi var. "Ses" düğmesiyle kapatılır; boşluk tuşu oynat/devam.
8. **Balıkçı tekneleri:** Sabah çıkıp ağı 10–20 m'ye indirirler; ağa müsilaj gelince tek tuşla bildirirler. Bildirimler haritada iğne olarak görünür ve yapay zekânın uyarısını doğrular.
9. **İş modeli sekmesi:** Müşteri segmentleri, "tam buna ihtiyacım var" cümleleri, fiyat hipotezi, pilot teklifi, maliyet hesaplayıcı.
10. **Gerçekçi gemiler:** Gemi tipine göre silüet (hızlı feribot, Şehir Hatları vapuru, araba vapuru, konteyner gemisi), arkasında dümen suyu izi. Gemi kenarının rengi filtre durumunu gösterir: yeşil normal, mor normalinden hızlı tıkanıyor (atan halka), turuncu temizlik zamanı. Gece harita kararır, iskele ışıkları yanar; uyarı varken harita çerçevesi turuncuya döner.
11. **Özet, etki ve maliyet:** 10 günün sonunda özet; sürdürülebilirlik zinciri ve gerçek parça fiyatlarıyla maliyet hesaplayıcı.

### Simülasyon ne kadar gerçekçi?

- **Kıyı şeridi:** Natural Earth 10m verisi (kamu malı).
- **Hatlar:** Gerçek iskele konumlarına yakın 7 hat: Yenikapı–Yalova, Yenikapı–Bandırma, Kadıköy–Adalar, Eskihisar–Topçular, Mudanya–Yenikapı, Tekirdağ–Marmara Adası ve Çanakkale–İstanbul transit hattı. Hat uzunlukları 6–214 km.
- **Seferler:** Vapurlar 07:00–22:00 arası, gemi tipine göre 18–50 km/sa hızla sefer yapar; iskelede 20 dakika bekler, gece limandadır. Ölçüm yalnız seferdeyken alınır (motor çalışmıyorsa soğutma suyu akmaz).
- **Sensör:** Filtre basınç farkı 10 dakikada bir, gürültülü (±2,5 mbar) ölçülür. Temiz filtre ≈ 40 mbar.
- **Bakım:** Doluluk %45'e gelince kaptana hatırlatma gider, gemi bir sonraki iskelede temizler. Karşılaştırma: sensörsüz, her gece temizlik.
- **Müsilaj:** İki olay su altında başlar, günde ~2 km sürüklenir ve yaklaşık 3 gün sonra yüzeyde görünür hale gelir (senaryo varsayımı). Uydu iki günde bir 11:00'de geçer; bazı geçişler bulutludur.

## Yapay zekâ nasıl çalışıyor?

| Adım | Demoda | Pilotta |
|---|---|---|
| 1. Gemi başına anomali | Tıkanma hızı = son 9 seyir ölçümünde basınç farkının eğimi (en küçük kareler). Geminin son 5 günlük normaline göre z-skoru (medyan / MAD). z > 3 anormal. | IBM Granite TSPulse (zaman serisi anomali tespiti) |
| 2. Gemiler arası kümeleme | Son 12 saatteki anormal ölçümler 10 km'lik hücrelerde kümelenir. Kümede 2+ farklı gemi ve 8+ ölçüm → müsilaj. | Aynı yaklaşım + AIS konumu |
| 3. Tek gemi sıçraması | Tek gemi, tek saat, komşular normal → çöp/poşet, alarm yok | Aynı |
| 4. Risk tahmini | Yok (yol haritası) | Deniz sıcaklığı + rüzgâr + geçmiş ölçüm, IBM Granite TTM |

## Senaryo sonuçları (simülasyon)

| | Sonuç |
|---|---|
| Adalar açığı | Gün 3 10:30'da uyarı, 2 vapur + balıkçı bildirimleri, model güveni %85. Uydu ilk kez Gün 7'de gördü: **4 gün önce** |
| Mudanya–Gemlik açıkları | Gün 6 14:30'da uyarı, 2 vapur + balıkçı bildirimleri, model güveni %85. Uydu ilk kez Gün 9'da gördü: **2,9 gün önce** |
| Yanlış alarm | Vapur 3'e takılan poşet (tek gemi, ani sıçrama) ayıklandı, alarm verilmedi. Başka yanlış uyarı yok. |
| Motor yavaşlaması | Sensörsüz her gece temizliğe göre 91 saat önlendi (17 gemi, 10 gün) |

Filtre %60 tıkandığında ana makine yavaşlama moduna geçiyor ([Usluer vd.](https://dergipark.org.tr/en/download/article-file/2389795)). Uyarı süreleri, müsilajın yüzeye çıkma gecikmesi ve bulut varsayımına bağlıdır; gerçek fark pilotla ölçülmelidir.

## Ne kadar gerçekçi?

| Parça | Durum |
|---|---|
| Müsilaj filtreyi tıkıyor, basınç farkı artıyor | ✅ Belgelenmiş (vaka çalışması, gemi mühendisleri) |
| Gemiye sensör + veri gönderici | ✅ Teknik olarak basit; asıl iş armatör ve klas onayı |
| Müsilajı yosun, çöp ve denizanasından ayırmak | ⚠️ Açık soru, pilotla doğrulanacak |
| 20–30 m'deki yoğun katmanı görmek | ⚠️ Sınırlı; gemiler suyu birkaç metre derinlikten alır |
| Uydudan önce uyarı süresi | ⚠️ Senaryo varsayımı, pilotla ölçülecek |

## Proje yapısı

```
site/index.html                 Tek dosyalık demo (HTML/CSS/JS), tools/build.py ile üretilir
tools/template.html             Demo kaynağı (simülasyon, yapay zekâ, arayüz)
tools/build_coast.py            Natural Earth verisinden Marmara kıyı yolunu üretir
tools/coast.txt                 Üretilmiş kıyı yolu
docs/proje-sablonu.md           IBM x Kodluyoruz proje şablonu, doldurulmuş
docs/is-modeli.md               İş modeli, müşteriler, fiyat hipotezi, görüşme soruları, SWOT
docs/*.png                      Ekran görüntüleri
.github/workflows/pages.yml     site/ klasörünü GitHub Pages'e yayınlar
```

## Katkı

Fikir ve ilk demo: [ugurfurkanyesil-rgb/filtre-haritasi](https://github.com/ugurfurkanyesil-rgb/filtre-haritasi). Bu repo hackathon için geliştirilmiş sürümüdür: gerçek kıyı şeridi ve hatlarla yeniden yazılmış simülasyon, anlatımlı mod, üç harita görünümü, yapay zekâ katmanı, rol bazlı arayüz, "Neden?" açıklaması, maliyet hesaplayıcı ve sürdürülebilirlik paneli eklendi.


Kıyı şeridi: [Natural Earth](https://www.naturalearthdata.com/) (kamu malı).
