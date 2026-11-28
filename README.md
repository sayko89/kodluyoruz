# Filtre Haritası

**Her vapur bir müsilaj sensörü.** Vapurların motor soğutma suyu filtresine takılan bir basınç farkı sensörü, Marmara'da dolaşan her gemiyi bir ölçüm noktasına çeviriyor. Yapay zekâ her geminin kendi normalini öğreniyor. Aynı bölgede birden çok gemi birlikte saparsa müsilaj uyarısı veriyor, tek gemi saparsa bunu çöp sayıp alarm vermiyor.

**Canlı demo:** https://sayko89.github.io/kodluyoruz/  
**Etkinlik:** IBM x Kodluyoruz Sürdürülebilirlik Hackathonu · Konu 8: Deniz ve Okyanusların Korunması, Deniz Kirliliğiyle Mücadele

> Bu repo bir **proje fikri ve tarayıcı simülasyonudur**. Harita temsilidir. Gemi ölçümleri ve müsilaj bölgeleri senaryodan gelir, gerçek ölçüm değildir.

<p align="center"><img src="docs/neden-uyari.png" alt="Demo: müsilaj uyarısı ve yapay zekânın gerekçesi" width="90%"></p>

## Demoda neler var?

1. **Oynat:** 10 gün 20 saniyede geçer. Gemiler hareket eder, harita renklenir.
2. **Uyarıya dokun → "Neden?":** Modelin güveni, hangi gemilerin normalinden ne kadar saptığı, neden çöp değil de müsilaj dediği.
3. **Rolünü seç:** Belediye, kaptan ya da balıkçı. Her rol tek bir öneri ve tek bir buton görür.
4. **Yapay zekâ sekmesi:** Ölçüm → gemi başına anomali → gemiler arası kümeleme → uyarı. Sayılar canlı.
5. **Etki sekmesi:** Sürdürülebilirlik zinciri, kaynaklı toplumsal ve ekonomik rakamlar, maliyet hesaplayıcı.

Kurulum gerekmez: `site/index.html` herhangi bir tarayıcıda açılır.

## Yapay zekâ nasıl çalışıyor?

| Adım | Demoda | Pilotta |
|---|---|---|
| 1. Gemi başına anomali | Tıkanma hızı, geminin son 48 saatlik normaline göre z-skoru (medyan / MAD). z > 3 anormal. | IBM Granite TSPulse (zaman serisi anomali tespiti) |
| 2. Gemiler arası kümeleme | 12 saat içinde, birbirine yakın, en az 2 saat sapan gemiler gruplanır. 2+ gemi → müsilaj. | Aynı yaklaşım + AIS konumu |
| 3. Tek gemi sıçraması | Tek gemi, tek saat, komşular normal → çöp/poşet, alarm yok | Aynı |
| 4. Risk tahmini | Yok (yol haritası) | Deniz sıcaklığı + rüzgâr + geçmiş ölçüm, IBM Granite TTM |

## Senaryo sonuçları (simülasyon)

| | Sonuç |
|---|---|
| Adalar | Gün 3'te uyarı, 2 gemi, model güveni %74 |
| Mudanya–Gemlik açıkları | Gün 7'de uyarı, 2 gemi, model güveni %79 |
| Uydudan önce uyarı | 3–5,1 gün (uydunun müsilajı ne zaman göreceği senaryo varsayımı) |
| Tek gemide ani sıçrama | Çöp olarak ayrıldı, alarm verilmedi |
| Motor yavaşlaması | Günde bir temizliğe göre 624 gemi·saat yavaşlama önlendi (17 gemi, 10 gün) |

Filtre %60 tıkandığında ana makine yavaşlama moduna geçiyor ([Usluer vd.](https://dergipark.org.tr/en/download/article-file/2389795)). Demoda kaptana %45'te temizlik hatırlatması gidiyor.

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
site/index.html                 Tek dosyalık demo (HTML/CSS/JS)
docs/proje-sablonu.md           IBM x Kodluyoruz proje şablonu, doldurulmuş
docs/*.png                      Ekran görüntüleri
.github/workflows/pages.yml     site/ klasörünü GitHub Pages'e yayınlar
```

## Katkı

Fikir ve ilk demo: [ugurfurkanyesil-rgb/filtre-haritasi](https://github.com/ugurfurkanyesil-rgb/filtre-haritasi). Bu repo hackathon için geliştirilmiş sürümüdür: yapay zekâ katmanı, rol bazlı arayüz, "Neden uyarı?" açıklaması, maliyet hesaplayıcı ve sürdürülebilirlik paneli eklendi.
