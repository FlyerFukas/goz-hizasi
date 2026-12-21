# Göz Hizası

<p align="center">
  <img src=".github/kapak.gif" alt="Redoxon aramasında 72 ürün çıkıyor, c vitamini aramasının 66 sonucunda hiç Redoxon yok" width="100%">
</p>

[English](README.md)

**Bayer Consumer Health Türkiye için dijital raf denetim aracı.**

Fiziksel rafta göz hizası neyse, dijital rafta ilk 20 sonuç odur. Bu araç,
Perfect Store metodolojisini online arama sonuçlarına uygular: Bayer markaları
Trendyol ve N11'in kategori aramalarında görünüyor mu, kaçıncı sırada, hangi
fiyatla, rafı kim almış?

---

## Ne ölçüyor

Perfect Store'un dört metriği, dijital karşılıklarıyla:

| Metrik | Dijital karşılığı |
|---|---|
| **Bulunurluk** (availability) | Kategori aramasında Bayer ürünü çıkıyor mu? |
| **Görünürlük** (visibility) | İlk 10 organik sonuçta mı? (*dijital göz hizası*) |
| **Raf payı** (share of shelf) | Bayer ürün sayısı / organik sonuç sayısı |
| **Fiyat uyumu** (price compliance) | Bayer medyan fiyatı / kategori medyan fiyatı |

Ek olarak **reklam baskısı**: arama sayfasındaki vitrin yerleşimlerini kim almış.

---

## Kurulum

```bash
git clone https://github.com/FlyerFukas/goz-hizasi.git
cd goz-hizasi
pip install requests beautifulsoup4
```

Trendyol kanalı için [Firecrawl CLI](https://firecrawl.dev) gerekir ve giriş
yapılmış olmalı (`firecrawl --status` ile kontrol edin). N11 kanalı ek bir şey
istemez.

## Çalıştırma

### Kontrol paneli (önerilen)

```bash
py src/panel.py
```

Tarayıcıda `http://localhost:8000` açılır. Adımları tek tek veya tüm akışı tek
tuşla çalıştırabilir, çıktıyı canlı izleyebilir, üretilen panoyu ve PDF'i
doğrudan açabilirsiniz. Ek kütüphane gerekmez; yalnızca Python standart
kütüphanesi kullanılır ve sunucu sadece bu bilgisayardan erişilebilir.

### Komut satırı

```bash
py src/topla.py               # tarama: iki kanal, 42 arama (~7 dk)
py src/analiz.py              # skor kartını hesapla ve yazdır
py src/marka_vs_kategori.py   # marka araması vs kategori araması testi
py src/pano.py                # HTML panoyu üret -> cikti/pano.html
```

Kategori ve arama kelimelerini değiştirmek için `src/markalar.py` içindeki
`KATEGORILER` sözlüğünü düzenlemeniz yeterli.

---

## Mimari

```
src/
  markalar.py            Kategori tanımları, Bayer portföyü, mevzuat katmanı
  kanal_n11.py           N11 adaptörü, JSON-LD ItemList
  kanal_trendyol.py      Trendyol adaptörü, Firecrawl + element bazlı ayrıştırma
  topla.py               Çok kanallı tarama orkestrasyonu
  analiz.py              Skor kartı motoru (organik/sponsorlu ayrımlı)
  marka_vs_kategori.py   Başlık bulgu testi
  pano.py + sablon.html  HTML pano üreteci
  kesif/                 Başlangıçtaki veri kaynağı fizibilite testleri
veri/                         Ham tarama çıktıları (JSON)
cikti/                        Hesaplanmış skorlar + pano
```

Yeni bir kanal eklemek için `ara(kelime)` fonksiyonu olan ve `{kanal, arama,
urunler[]}` döndüren bir modül yazıp `topla.py`'ye tanıtmak yeterli.

### Hibrit tasarım kararı

Sayısal metriklerin tamamı saf Python ile hesaplanır; dil modeli kullanılmaz.
Bir trade marketing kararına girecek sayının halüsinasyon riski olmamalıdır.
Dil modeli yalnızca serbest metin katmanında (yorum analizi, bülten yazımı)
ve opsiyonel olarak devreye girer; API anahtarı yoksa sistem çalışmaya devam eder.

---

## Veri kalitesi kararları

Bu bölüm, sayıların neden güvenilir olduğunu açıklar. Her biri ölçüm sırasında
fark edilip düzeltilmiş gerçek bir hatadır.

**1. Mevzuat ayrımı.** Türkiye'de ruhsatlı beşeri tıbbi ürünün internetten satışı
yasaktır. Aspirin, Canesten, Rennie, Iberogast ve Elevit Pronatal bu kapsamdadır;
online rafta görünmemeleri beklenen durumdur, eksiklik değildir. Bu markalar
`ONLINE_SATILAMAZ` listesiyle analiz dışında tutulur. Elevit başlangıçta takviye
sanılıp analize dahil edilmişti; İlaç Rehberi, Vademecum ve İlaçabak kayıtlarından
"film kaplı tablet" olduğu doğrulanınca çıkarıldı.

**2. Sponsorlu/organik ayrımı.** Trendyol arama sayfalarındaki `css-slider`
bloklarındaki kartlar marka vitrinidir, organik sonuç değildir. Ayrıştırılmadan
ölçüldüğünde raf payı %13 çıkıyordu; ayrıştırıldıktan sonra %8,2. Aradaki fark
satın alınmış alandır ve ayrı metrik olarak raporlanır.

**3. Fiyat okuma.** Ürün kartı metninde satış fiyatı, üstü çizili liste fiyatı ve
birim fiyat (TL/kg) birlikte geçer; örneğin `649,90 TL ( 5.415,83 TL/kg ) 617,40 TL`.
Metin üzerinden düzenli ifadeyle okumak yanlış değer üretiyordu (Redoxon Kids
5,83 TL görünüyordu). Fiyatlar artık `div.price-section` elementinden okunur,
`span.unit-price` bilinçli olarak elenir.

**4. Kişisel veri toplanmaz.** Yalnızca ürün adı, marka, fiyat ve sıra bilgisi
işlenir. Yorum yazarları, kullanıcı profilleri veya satıcı kişisel bilgileri
kaydedilmez.

---

## Bilinen sınırlar

- **Tek zaman noktası.** Şu an bir fotoğraf; asıl değer haftalık zaman serisinde
  ortaya çıkar. Tarama çıktıları tarih damgalı kaydedilir, altyapı hazır.
- **Arama sonuçları kişiselleştirilebilir.** Konum ve geçmişe göre değişebilir;
  taramalar Türkiye geo-hedeflemesiyle ve oturumsuz yapılır, ama birebir aynı
  sonuç garanti edilemez.
- **İlk sayfa ile sınırlı.** Bu bilinçlidir: shopper'ın gördüğü raf ilk sayfadır.
- **İki kanal.** Hepsiburada ve Watsons bot korumalı; eklenebilir ama ek maliyet
  gerektirir.
- **Sell-out verisi yok.** Raf payı ile gerçek satış arasındaki ilişki
  kurulamıyor, bunun için kurumsal veri gerekir.

---

## Bağımsızlık notu

Bu çalışma, Bayer Türkiye "Long Term Intern, Trade Marketing" pozisyonu için
hazırlanmış bağımsız bir projedir. Bayer AG veya Bayer Türk Kimya San. Ltd. Şti.
ile ilişkili değildir, hiçbir kurumsal veri içermez. Tüm bulgular halka açık
e-ticaret verisinden üretilmiştir ve tarama anındaki durumu yansıtır.

Hazırlayan: Furkan Akduman · Eylül 2026
