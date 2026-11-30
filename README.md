# 📊 Kripto & Borsa İstanbul Teknik Analiz Telegram Botu

Telegram üzerinden **herhangi bir kripto parayı** ve **Borsa İstanbul hissesini** canlı verilerle analiz eden,
**1 hafta / 1 ay tahmini** veren, piyasayı 7/24 izleyip **alarm** gönderen, **portföy** ve **tahmin karnesi** tutan kişisel asistan.

Tamamen ücretsiz servislerle çalışır: Render (sunucu), Supabase (veritabanı), Binance/Bybit/Yahoo/CoinGecko (veri).

> ⚠️ **Yatırım tavsiyesi değildir.** Teknik göstergeler geçmiş fiyata dayanır; haber ve makro gelişmeler sonucu tamamen değiştirebilir.

---

## ✨ Özellikler

| | Özellik | Açıklama |
|---|---|---|
| 📈 | **Teknik analiz** | 6 gösterge (Bollinger Bands, Parabolic SAR, RSI, Stochastic RSI, MACD, ADX), günlük + haftalık grafik, Türkçe yorum |
| 🤖 | **Yapay zekâ yorumu** | Gemini (ücretsiz katman) göstergeleri, seviyeleri ve son haberleri okuyup akıcı Türkçe yorum yazar; anahtar yoksa kural tabanlı yorum. Alarmlara da birkaç saniye sonra "olası neden" eklenir |
| 🔮 | **Tahmin** | 1 hafta ve 1 ay için yön, hedef fiyat, ~%68 olasılıklı fiyat aralığı ve güven derecesi |
| 🖼 | **Grafik görseli** | Mumlar, Bollinger bantları, SAR noktaları, destek/direnç çizgileri, RSI ve MACD panelleri |
| ℹ️ | **Coin bilgi kartı** | Nedir / neden oluşturuldu (Türkçe çeviri), piyasa değeri, hacim, arz, zirve/dip, sıralama |
| 🏢 | **Şirket bilgi kartı** | Sektör, çalışan sayısı, piyasa değeri, hacim, 52 hafta zirve/dip, temettü, ne iş yaptığı |
| 📰 | **Haberler** | Her analizin altında o varlıkla ilgili son 3 Türkçe haber |
| 🌡 | **Piyasa havası** | Kripto Korku/Açgözlülük endeksi, BTC dominansı, BIST 100 günlük değişim, USD/TRY |
| ⚖️ | **Karşılaştırma** | Birden fazla varlığı tek tabloda: günlük/haftalık değişim, RSI, 1H/1A yönü |
| 🚨 | **Alarmlar** | Ani düşüş/yükseliş, trend başlangıcı, dip/tepe dönüşü, hacim patlaması, SAR trend dönüşü, RSI aşırı alım/satım; eşikler her varlığın kendi oynaklığına göre |
| 🎯 | **Fiyat hedefi** | Belirlediğin seviye yukarı/aşağı kırılınca haber |
| ☀️ | **Sabah özeti** | Her gün 09:00'da piyasa havası + takip listesinin durumu |
| 💼 | **Portföy** | Kâr/zarar takibi; kripto ($) + BIST (₺) ve TL cinsinden genel toplam |
| 📒 | **Tahmin karnesi** | Bot her tahminini kaydeder, süresi dolunca doğruluğunu ölçer |
| 🔮 | **Kâhin — tahmin ligi** | Her gün sonucu gerçeğin belirlediği sorular; arkadaşlarla olasılık tahmini, otomatik sonuç, Brier puanı, sıralama, kalibrasyon karnesi; analiz botu da oyuncu |
| 🧠 | **Kendini ayarlayan alarmlar** | Her alarm ve eşiğe yaklaşan olay kaydedilir, sonucu ölçülür, alarmlara 👍/👎 verilir, 👎'de sebep seçilir (geç kaldı / ters gitti / küçük kaldı / ilgilendirmiyor); her sabah alarm karnesi, her pazartesi eşikler otomatik ayarlanır |
| 🧪 | **Geriye dönük test** | Puanlama sistemi geçmiş 2-5 yılda ne kadar isabetliydi; strateji vs al-ve-tut |
| 🔎 | **Günün fırsatları** | Her sabah 09:05'te ilk 100 coin + BIST 100 taranır, öne çıkan sinyaller listelenir |
| ↔️ | **Uyumsuzluk (divergence)** | Fiyat ile RSI/MACD arasındaki pozitif/negatif uyumsuzluklar |
| 📢 | **KAP / şirket haberleri** | Takipteki hisseler için KAP bildirimi haberleri (hafta içi 08-20, 20 dk'da bir kontrol) |
| 📅 | **Ekonomik takvim** | Fed, ABD enflasyon/istihdam, ECB, Çin; olaydan 30 dk önce hatırlatma |
| 💸 | **Vadeli işlem verileri** | Fonlama oranı, açık pozisyon, long/short oranı; aşırı fonlama alarmı |
| ⏱ | **Kısa vade modu** | 1 saatlik + 4 saatlik grafik, 24 saat / 3 gün tahmini |
| 🔘 | **Butonlar ve menü** | Analiz altında Yenile / Kısa vade / Takibe ekle / Geçmiş testi / Hedef butonları |
| 🤖 | **Sanal portföy** | Bot her sabah 09:15'te kendi sinyalleriyle sanal parayla işlem yapar, al-ve-tut ile kıyaslanır |

---

## 💬 Komutlar

### Analiz
| Komut | Ne yapar |
|---|---|
| `/analiz` | Bitcoin + Solana analizi |
| `/analiz eth` · `/analiz pepe doge` | Herhangi bir coin (en fazla 3): bilgi kartı + grafik + analiz + haberler |
| `/bilgi avax` | Sadece coin bilgi kartı |
| `/hisse thyao` · `/hisse asels sasa` | BIST hissesi: şirket kartı + grafik + analiz + haberler |
| `/hisse` | BIST 100 endeksi analizi (`bist30` de yazılabilir) |
| `/karsilastir btc eth sol` | Yan yana tablo (hisseler için: `/karsilastir thyao asels hisse`) |
| `/piyasa` | Genel piyasa havası |
| `/kisa btc` · `/kisa thyao hisse` | Kısa vade analizi (ya da düz mesaj: `btc kısa`) |
| `/firsat` · `/firsat kripto` · `/firsat bist` | Günün fırsatları taraması |
| `/takvim` | Önümüzdeki önemli ekonomik olaylar |
| `/backtest btc` · `/backtest thyao hisse` | Botun o varlıktaki geçmiş isabeti |

### Takip, alarm ve hedefler
| Komut | Ne yapar |
|---|---|
| `/takip` | Takip listesini gösterir (varsayılan: BTC, SOL) |
| `/takip ekle eth` · `/takip ekle thyao hisse` · `/takip sil sol` | Listeyi düzenler; alarm ve sabah özeti bu listeyi kullanır |
| `/alarm` · `/alarm ac` · `/alarm kapat` | Alarm durumu, açma/kapama |
| `/alarm durum` | İzlenen varlıkların anlık ölçümleri (15 dk / 1 saat / 2 saat / gün değişimi, normalin kaç katı, hacim katı) |
| `/alarm sessiz` · `/alarm sessiz temizle` | 👎 → "İlgilendirmiyor" ile sessize alınan alarmlar · hepsini geri aç |
| `/alarm tur` · `/alarm tur hacim ac` · `/alarm tur trend kapat` | Alarm türlerini gör / elle aç-kapa (ani, hacim, trend, donus). Pazartesi ayarı performansa göre yeniden açıp kapatabilir |
| `/hedef btc 60000` · `/hedef thyao hisse 350` | Fiyat hedefi kurar (yön otomatik belirlenir) |
| `/hedef` · `/hedef sil 3` | Hedefleri listeler / siler |

### Portföy ve raporlar
| Komut | Ne yapar |
|---|---|
| `/portfoy` | Güncel kâr/zarar |
| `/portfoy ekle btc 0.05 62000` | Pozisyon ekler (miktar, alış fiyatı) |
| `/portfoy ekle thyao hisse 100 300,50` | BIST pozisyonu (Türkçe ondalık virgül de olur) |
| `/portfoy sil 2` | Pozisyon siler |
| `/ozet` · `/ozet ac` · `/ozet kapat` | Sabah özetini şimdi al / her gün 09:00'da aç-kapat |
| `/karne` | Geçmiş tahminlerin yön doğruluğu ve aralık isabeti |
| `/alarmkarne` | Alarm öğrenme durumu: güncel eşikler, son 7 günün isabeti, oy sayısı |
| `/alarmkarne dun` · `/alarmkarne ayarla` | Dünün alarm karnesi · eşik ayar turunu hemen çalıştır |
| `/alarmkarne gecmis` | Takip edilen varlıkların son 14 gününü yeniden oynatır ve hemen ayar turu yapar (bir hafta beklemeden) |
| `/sanal` | Botun sanal portföyü (kripto $10k, BIST ₺100k ile başladı) |
| `/yz` | Yapay zekâ (Gemini) bağlantı testi: anahtar var mı, hangi model çalışıyor, son hata |
| `/start` | Tüm komutlar + chat ID |

### Komutsuz kullanım
Düz mesaj da yeterli: `eth` · `pepe analiz` · `analiz et avax` · `thyao hisse` · `aselsan hisse` · `bist`

Coinler kısa ya da uzun adla bulunur (`eth` = `ethereum`); aynı kısaltmada piyasa değeri en yüksek olan seçilir.
Hisseler kodla ya da şirket adıyla bulunur (`aselsan` → `ASELS`).

---

## ⚙️ Nasıl çalışır?

### Puanlama ve tahmin
- Her gösterge **-1 (düşüş) ile +1 (yükseliş)** arasında puanlanır ve ağırlıklı ortalama alınır:
  MACD 1.5 · Parabolic SAR 1.0 · ADX 1.0 · RSI 1.0 · StochRSI 0.75 · Bollinger 0.75.
  ADX < 20 (zayıf trend) ise skor %25 sönümlenir.
- **1 hafta** tahmini günlük grafik skorundan, **1 ay** tahmini %60 haftalık + %40 günlük skordan hesaplanır.
- **Fiyat aralığı:** son 60 günün volatilitesi × √gün, skor yönünde kaydırılmış ~%68 olasılık bandı.
  Borsa İstanbul için işlem günü kullanılır (1 hafta = 5, 1 ay = 21 gün).
- **Güven:** 6 göstergeden kaçının aynı yönü gösterdiği (5+ Yüksek, 4 Orta, altı Düşük).
- Skor etiketleri: ≥0.5 Güçlü Yükseliş · ≥0.2 Yükseliş · ±0.2 Nötr · ≤-0.2 Düşüş · ≤-0.5 Güçlü Düşüş.

### Alarmlar (her 5 dakikada bir)
| Alarm | Başlangıçta | Koşul | Tekrar |
|---|---|---|---|
| 🚨 Ani düşüş / 🚀 ani yükseliş | **açık** | 15 dk'da varlığın normal 15 dk hareketinin **10 katı** veya 1 saatte normalin **10 katı** (en az ±%0.8 / ±%1.2). BIST'te ayrıca gün içi ±%4 (günde bir). Mesajda son ölçümden "geri döndü / devam etti" oranı yazar | 2 saatte bir |
| 🔄 Dip / tepe dönüşü | **açık** | **Son 4 saatte ani hareket olduysa** (aşağıdaki test) ve: son 4 saatin zirvesinden düşüş (dibinden yükseliş) normalin **4 katı**, 15 dk RSI ≤ 25 (≥ 75), son 1 saatte hacim normalin ≥ 3 katına çıkıp zirvesinin %60'ının altına sönmüş, fiyat son 1 saatin dibinden (tepesinden) ≥ 1 tipik 15 dk hareket kadar dönmüş. Mesajda **geçersizlik seviyesi** (o dip/tepe) ve geçmiş test sonucu yazar | 4 saatte bir |
| 📈 Trend başlangıcı | kapalı (gölgede ölçülür) | 2 saatte normalin **4 katı**, son 1 saatte de aynı yönde sürüyor, son 2 saatin hacmi normalin 1.3 katı, 15 dk ADX ≥ 20 ve yükseliyor | 4 saatte bir |
| 📊 Yüksek hacim | kapalı (gölgede ölçülür) | Son 15 dk hacmi **o saatin normalinin** 4 katı **ve** fiyat 15 dk'da normalin en az 4 katı oynamış (aynı anda ani hareket alarmı varsa ayrıca gönderilmez) | 2 saatte bir |
| 🔔 Teknik sinyal | Günlük SAR trend dönüşü, RSI 30'un altına / 70'in üstüne geçiş | Günde bir |
| 🎯 Fiyat hedefi | `/hedef` ile kurulan seviye kırıldığında | Bir kez |

İzlenen varlıklar: takip listesi + portföydekiler. BIST hisseleri yalnızca seans saatlerinde (hafta içi 10:00–18:10) kontrol edilir.

**🤖 Olası neden (Gemini).** Ani hareket, dönüş, BIST gün içi, hacim ve trend alarmları (toplu mesajlar dahil) **önce
hemen gönderilir**, ardından Gemini'nin kısa açıklaması birkaç saniye içinde aynı mesajın altına eklenir (alarm beklemez).
Gemini'ye alarm metni (hareket, BTC satırı, seviyeler) ve **son 12 saatin haber başlıkları** verilir (coin: "<ad> kripto";
piyasa geneli/BTC: ayrıca "kripto piyasası"; BIST: "<KOD> hisse"). Yalnız bu başlıklara dayanması, açıklayan bir haber
yoksa "belirgin bir haber yok" deyip BTC bağlamına göre piyasa geneli / coine özgü yorumu yapması, neden uydurmaması
istenir. Aynı alarm birden çok sohbete gidiyorsa tek çağrı yapılır (30 dk önbellek). Teknik sinyal ve vadeli işlem
alarmlarına eklenmez. `GEMINI_API_KEY` yoksa ya da Gemini cevap vermezse alarm açıklamasız kalır.
Not: açıklama eklenirken mesaj yeniden yazıldığı için, o birkaç saniyede verilen 👍/👎'nin işareti butonda görünmeyebilir
(oy yine kaydedilmiştir).

**BTC bağlamı ve toplu mesaj (altcoinler).** Altcoin alarmlarına aynı ölçekte BTC'nin ne yaptığı eklenir:
"₿ BTC aynı 1 saat: -1.10% (normalin 3.5 katı) · piyasa geneli hareket" — BTC normalinin ≥3 katı aynı yönde ise
*piyasa geneli*, 1.5 katından azsa *coine özgü*, arada ise "BTC aynı yönde ama daha zayıf". Aynı kontrolde **3 ya da daha
fazla coin aynı yönde ani hareket** alarmı verirse bunlar tek bir "🌊 PİYASA GENELİ ANİ DÜŞÜŞ/YÜKSELİŞ — N coin birlikte"
mesajında toplanır (BTC satırı + her coin için tek satır; öğrenme için her coin yine ayrı kaydedilir, 👍/👎 ilk kayda — varsa
BTC'ninkine — bağlanır). Neden: 12 altcoinin 14 günlük verisinde ani hareket alarmlarının **63/67'si piyasa geneliydi** ve
67 alarm yalnız **15 ayrı anda** geldi (%87'si 3+ coinle aynı anda, bir seferde 12 coin) — yani tek olay için 10+ mesaj.
Coine özgü hareketlerin farklı davranıp davranmadığı için örnek yetersiz (3 alarm); BTC satırı şimdilik bilgi amaçlıdır.
Başlangıç eşikleri `alerts.py` dosyasının başındadır; açık türlerin eşikleri her pazartesi otomatik ayarlanır, türler
rastgeleye göre performanslarına göre otomatik açılıp kapanır (güncel durum: `/alarm`, `/alarm tur`, `/alarmkarne`).
Tablodaki sayılar başlangıç değerleridir. Kapalı bir tür gönderilmez ama eşiğe yaklaştığı anlar kaydedilip ölçülmeye
devam eder ("gölge"); rastgeleden 1.5 kat iyi çıkarsa pazartesi kendiliğinden açılır.

**Denetim (30.11.2026, 13 coin × 14 gün, her tür kendi amacıyla ve rastgele anlarla kıyaslandı):**

| Tür | Ölçüt | Sonuç | Rastgele | Kat | Karar |
|---|---|---|---|---|---|
| 🚨 Ani hareket | 4 saatte sert hareket | %53–68 | %21–29 | **~2.4x** | açık — ama fiyat çoğunlukla **geri döndü** (%45–57 ters, %29–32 devam); mesaj bunu söyler |
| 🔄 Dip/tepe dönüşü | 4 saatte doğru yön | %33–41 | %24–28 | ~1.3–1.5x | açık — en düşük ters gitme oranı (%13–18) |
| 📊 Yüksek hacim | 4 saatte sert hareket | %25–42 | %21–29 | ~1.2–1.4x | kapalı (gölgede) |
| 📈 Trend başlangıcı | 4 saatte doğru yön | %28–32 | %24–28 | ~1.0–1.1x | kapalı (gölgede) — geç çalıyor, ardından çoğunlukla geri çekilme |

Denetim öncesinde günde ~31 alarm geliyordu (13 coin); %64'ü son iki türdendi. Şimdi hedef coin başına günde en fazla 1.
Ayrıca eski haftalık rapor tüm türleri tek ölçütle ("sert hareket") puanlıyordu — dönüş alarmı yanlışlıkla başarısız
görünüyordu — ve "yakalama" oranını tekrar eden olaylar üzerinden sayıyordu (yapay olarak ~%8); ikisi de düzeltildi.
Aralıklar, aynı dönemin iki farklı ölçümünden (sabit tipik hareket / yuvarlanan tipik hareket) gelir. 14 gün ve düşen
piyasa (-%6.7): küçük örneklem.

**Neden "normalin katı"?** Sabit yüzde her coinde farklı anlama geliyordu: 30 günlük veride (Kasım 2026) "15 dk'da %2.5 /
1 saatte %4" kuralı BTC'de günde 0.25, SOL'de 0.35, DOGE'de 0.45, PEPE'de 0.9 alarm üretiyordu (BTC için %2.5 normalin 16
katı, PEPE için 9 katı). "Normal hareket" = o varlığın son ~10 gündeki 15 dk / 1 saat / 2 saatlik mutlak hareketlerinin
medyanı (saatlik yenilenir). Taban yüzdeler, çok sakin varlıklarda anlamsız küçük hareketlerin alarm olmasını engeller.

**Dip/tepe dönüşü — geçmiş test (BTC/ETH/SOL/DOGE/PEPE, 30 gün, 26.10–25.11.2026).** "Belirgin" = 4 saatte beklenen
yönde en az tipik 4 saatlik hareket kadar. Ezber kontrolü için dönem ikiye bölündü:

| Kural | Alarm | Belirgin dönüş | Ters gitti | Ort. hareket (tipik 4s'in katı) |
|---|---|---|---|---|
| Rastgele an (yukarı / aşağı beklentisi) | 896 | %23 / %29 | %29 / %23 | -0.33 / +0.33 |
| Basit: sert hareket + RSI ≤25 | 122 | %43 (1. yarı %53, 2. yarı %36) | %22 | +0.32 |
| **Tam kural** (+ hacim zirvesi sönmüş + dönüş başlamış) | 90 | **%51** (1. yarı %64, 2. yarı %43) | %24 | **+0.90** |
| ↳ yalnız dip alarmları | 63 | %43 (rastgele %23) | %35 | +0.38 |
| ↳ yalnız tepe alarmları | 27 | %70 (rastgele %29) | %0 | +2.11 |

Hacim ve dönüş filtreleri basit "aşırı satım" kuralına göre belirgin fark yarattı. Dip alarmı düşen piyasada bile rastgelenin
~2 katı tuttu ama üçte birinde düşüş sürdü (SOL'de hiç tutmadı) — bu yüzden mesaj geçersizlik seviyesini verir. Tepe
alarmının sonucu düşen piyasada ölçüldüğü için iyimser olabilir. Eşik (REV_K) öğrenme döngüsünde haftalık ayarlanır;
dönüş alarmlarında başarı "devam" tanımıyla ölçülür (alarmın beklediği yöne gitti mi).

**Ani hareket → dönüş (01.12.2026, 16 coin, 13'ü 14 gün + 3'ü 30 gün).** Ani hareketlerin çoğu geri döndüğü için ani
hareketi dönüşe bağlayan varyantlar denendi ("önce ters" = dönüşten önce fiyatın en fazla ne kadar ters gittiği):

| Kural | Alarm | Doğru yön | Ters | Ort. | Önce ters (medyan) |
|---|---|---|---|---|---|
| Rastgele | 3440 | %24 | %24 | -0.01x | -1.02x |
| Ani hareketin kendisini dönüş saymak | 151 | %42 | %36 | +0.01x | -2.41x |
| Ani hareket + dipten sekme + hacim sönmüş | 151 | %36 | %32 | +0.13x | -1.79x |
| … + RSI ≤ 30 | 98 | %51 | %26 | +0.86x | -1.88x |
| Mevcut dönüş kuralı (tümü) | 144 | %42 | %17 | +0.70x | -1.36x |
| ↳ **son 4 saatte ani hareket VAR** | 62 | **%58** | %21 | **+1.33x** | -1.98x |
| ↳ son 4 saatte ani hareket YOK | 82 | %30 | %13 | +0.22x | -0.98x |

Yeni bir alarm gerekmedi: "+ RSI ≤ 30" sinyallerinin %66'sı zaten mevcut dönüş alarmıyla çakışıyordu, kalan yeni
sinyaller rastgele düzeyindeydi (%39 / %39). Asıl bulgu, dönüş alarmının **önünde ani hareket varken** çok daha güvenilir
olması (iki yarıda %62 ve %57). Bu yüzden dönüş alarmı artık yalnız son 4 saatte ani hareket olduysa gönderilir
(`REV_AFTER_FAST`); diğerleri gölgede ölçülür. Bedeli: dönüşten önce fiyat daha fazla ters gidebiliyor (medyan ~2x tipik
4 saatlik hareket) — mesaj geçersizlik seviyesini bu yüzden verir.

**Trend başlangıcı neden kapalı?** Kaçırılan büyük hareketler 2-4 saate yayıldığı için eklendi, ama denetimde rastgele
düzeyinde çıktı (geç çalışıyor). Yeniden tasarım denendi (01.12.2026), hiçbiri işe yaramadı:

| Kural | Ölçek | Doğru yön | Ters | Ort. |
|---|---|---|---|---|
| Rastgele | 4 saat | %24 | %23 | +0.03x |
| Mevcut kural | 4 saat | %24 | %45 | -0.51x |
| 12 saatlik kırılım + hacim (± ADX yükseliyor) | 4 saat | %17–19 | %41–43 | -0.7x |
| Sıkışma (dar Bollinger) sonrası 4 saatlik kırılım | 4 saat | %16 | %30 | -0.29x |
| Erken ivme (1 saatte 3x, mumlar aynı yönde, hareket yeni) | 4 saat | %19 | %34 | -0.38x |
| Rastgele | 7 gün | %25 | %24 | +0.01x |
| 20 / 55 günlük kırılım + hacim (15 coin, 2.5 yıl) | 7 gün | %30–32 | %26–28 | +0.2x (bir yarıda ~0, diğerinde +0.4–0.7) |

Gün içi ölçekte hareketler bu coinlerde devam etmek yerine **geri dönüyor** (ani hareket ve dönüş alarmlarının işe
yaramasının nedeni de bu). Günlük kırılımların küçük bir kenarı var ama dönemden döneme değişiyor. Bu yüzden trend
alarmı kapalı ve gölgede kalır; piyasa trendli bir döneme girip rastgeleden 1.5 kat iyi çıkarsa kendiliğinden açılır.

**Hacim alarmının mantığı:** "Normal" hacim, o 15 dakikalık saat diliminin son ~10 gündeki medyanı ile son 24 saatin
medyanından büyüğüdür. Böylece ABD borsasının açılışı (16:30) veya BIST açılış/kapanış seansı gibi her gün tekrarlanan
hacim artışları alarm sayılmaz. BTC/ETH/SOL'un 28 günlük verisinde (Kasım 2026) eski kurala göre alarm sayısı yarıya indi
(coin başına günde ~2.5 → ~1.2). Alarmdan sonraki 1 saatteki fiyat hareketi normalin 1.3–1.8 katından **~2.7 katına** çıktı.
Hacim **yönü tahmin etmiyor** (yön isabeti ~%50, Binance alış/satış oranıyla da), bu yüzden mesaj "sert hareket gelebilir,
yön belirsiz" der ve en yakın destek/direnci gösterir.

### Kendini ayarlayan alarmlar (`learn.py`)
Adım adım doğruya yaklaşma döngüsü: **kaydet → sonucu ölç → puanla → eşikleri ayarla → tekrar ölç.**

1. **Kayıt:** Gönderilen her alarm ve eşiğin yarısına yaklaşan her "aday" olay (aynı varlık için 15 dk'da en fazla bir) `alert_events` tablosuna yazılır.
   Adaylar sayesinde kaçırılan hareketler ve eşiği değiştirmenin etkisi de ölçülebilir.
2. **Ölçüm (saatlik):** Olaydan 1, 4 ve 24 saat sonra fiyat ve 4/24 saat içindeki en yüksek/en düşük seviye.
   Hareketler varlığın *tipik* hareketine göre değerlendirilir (BTC ile PEPE kıyaslanabilsin).
3. **"İşe yaradı" tanımları:**
   *sert* (4 saatte tipik hareketin 3 katı uç, yön fark etmez) · *devam* (4 saatte alarmın beklediği yönde) ·
   *trend* (24 saatte aynı yönde güçlü) · *dönüş* (4 saatte ters yöne).
   **Her tür kendi amacıyla puanlanır:** ani hareket ve hacim → *sert* ("sert hareket gelecek" der), trend ve dip/tepe
   dönüşü → *devam* ("şu yöne gidecek" der). Bir türde **8 oy** birikince o türün tanımı oylarınla en çok örtüşen
   tanıma geçer. Her sonuç **rastgele anlarla** kıyaslanır: geçmiş yeniden oynatılırken 2 saatte bir seçilen anlarda
   aynı tanımların ne sıklıkla gerçekleştiği ölçülür (`alert_config` → `baseline`); raporlar "rastgeleye göre kaç kat"
   gösterir (1.0x = işe yaramıyor).
   **👎'den sonra sebep sorulur** ve her sebep doğrudan bir eylemdir (son 14 günde aynı alarm türü için en az 3 kez):

   | Sebep | Ne olur |
   |---|---|
   | ⏰ Geç kaldı | O alarm türünün eşikleri pazartesi ayarında **yalnız düşebilir** (daha erken uyarı); skor kazancı küçük olsa da uygulanır |
   | 🤏 Hareket küçük kaldı | Eşikler **yalnız yükselebilir** (daha büyük hareketlerde uyarı) |
   | ↩️ Ters yöne gitti | En sık sebep buysa ve ölçümde de o tür alarmların çoğu 4 saatte ters döndüyse, alarm mesajına "fiyat çoğunlukla ters döndü, dip/tepe olarak da düşün" notu eklenir |
   | 🙅 İlgilendirmiyor | O varlığın o tür alarmları (ani hareket / trend / hacim / teknik / vadeli) sana **30 gün gelmez** — hemen. `/alarm sessiz` liste, `/alarm sessiz temizle` geri açar |

   Sebepler ek bir tablo gerektirmez: oy değerinde saklanır (1 👍, -1 👎, -2 geç kaldı, -3 ters gitti, -4 küçük kaldı,
   -5 ilgilendirmiyor); sessize almalar `notified` tablosunda `mute:` anahtarıyla tutulur. Sebepler Gemini'nin haftalık
   yorumuna da verilir.
4. **Günlük karne (09:10):** Dünün alarmları, her türün kendi ölçütüyle isabeti (rastgele oranla birlikte), oylar ve
   dünün büyük hareketlerinden hangilerinde zamanında alarm olduğu.
5. **Geçmişi yeniden oynatma:** Bir hafta veri beklemek yerine, takip edilen varlıkların son 14 günü 5 dakikalık
   mumlarla **canlı kontrolle aynı kodla** (`alerts.metrics_frame` + `alerts.classify`) yeniden oynatılır; eşiğe
   yaklaşan anlar sonuçlarıyla birlikte `source='backfill'` olarak kaydedilir. `/alarmkarne gecmis` ile hemen,
   ayrıca her pazartesi ayar turundan önce otomatik çalışır (yeni eklenen varlıklar da dahil olsun). Canlı kayıtların
   başladığı andan sonrası oynatılmaz (çift sayılmasın); karne ve durum raporları yalnız canlı kayıtları sayar.
6. **Haftalık ayar (pazartesi 09:20, otomatik uygulanır):**
   - **Tür aç/kapa:** Her tür (kapalılar gölgeden) kendi ölçütünde rastgeleye göre **≥1.5x** ise açılır, açıkken
     **<1.15x**'e düşerse kapanır (en az 20 simüle alarm; en az bir tür açık kalır). Elle: `/alarm tur hacim ac`.
   - **Eşikler:** Yalnız açık türlerin eşikleri, son 14 günün olayları üzerinde (en fazla 6 eşik × 5 adım) simüle
     edilir; F0.5 skoru (isabet, yakalamadan 2 kat önemli) en iyi olan seçilir. *Yakalama* = son 14 gündeki **ayrı**
     büyük hareketlerin (aynı coinde 4 saatten yakın sert olaylar tek hareket sayılır) kaçında 1 saat önce ya da hareket
     sırasında alarm vardı.
   - **Korumalar:** her eşik turda en fazla %25 değişir (kötü çıkan değişiklik sonraki hafta geri alınabilir), en az 7
     günlük veri ve 12 simüle alarm gerekir, açık türler toplamda **coin başına günde 1'den fazla** alarm üretemez (mevcut
     ayar bunu aşıyorsa en az alarm üreten seçilir), kazanç anlamlı değilse değişiklik yapılmaz.
   - Gemini, türlerin rastgeleye göre katlarını, varlık/saat kırılımını ve 👎 sebeplerini görür; alarm sayısını artırmayı
     önermemesi istenir. Tür istatistikleri (`alert_config` → `stats`) ani hareket mesajındaki geri dönüş notunda kullanılır.

Veri boyutu: günde birkaç yüz satır + yeniden oynatma (~1000 satır/hafta; ~2-3 MB/ay); 90 günden eski kayıtlar silinir.
İlk denemeler (Kasım 2026, küçük örneklem): eski sabit eşikli ani hareket alarmlarından sonra fiyat 4 saatte daha sık
**ters döndü** (%56, BTC+SOL 13 gün). Oynaklığa göre eşikle (BTC+SOL+THYAO 14 gün) ani hareket alarmlarından sonra
4 saatte sert hareket %83 (sıradan anlarda %46), aynı yönde devam %44 (sıradan anlarda %29). Öğrenme döngüsü bunları
her hafta yeniden ölçer.

### Geriye dönük test bulguları (Kasım 2026)
`python backtest.py` ile 10 coin ve 11 BIST varlığında (2-5 yıl) ölçüldü:
- **1 haftalık yön isabeti ~%50** — göstergelerin gelecekteki getiriyle ilişkisi çok zayıf (Spearman ≈ 0.01-0.04).
- **Kripto:** sinyallerle al-sat, al-ve-tut'a göre kayıpları azalttı (ort. -20% vs -35%) ve en büyük düşüşü küçülttü
  (düşüş trendlerinde piyasa dışında kalarak). Yani değeri tahminden çok **risk yönetiminde**.
- **BIST:** TL bazında enflasyonla neredeyse sürekli yükselen piyasada strateji al-ve-tut'un çok gerisinde kaldı.
- Ağırlık optimizasyonu test döneminde anlamlı iyileşme sağlamadı (gürültü düzeyi), varsayılan ağırlıklar korundu.
  `python backtest.py --save` iyileşme olursa `weights.json` yazar; bot otomatik kullanır.
- Uyumsuzluk sinyalleri de kriptoda kenar göstermedi, BIST'te zayıf bir kenar var; skora katılmaz, bilgi olarak gösterilir.

### Tahmin karnesi
Her `/analiz`, `/hisse`, `/karsilastir` ve sabah özeti, tahminleri kaydeder (varlık + ufuk başına günde bir).
Süresi dolan tahmin saatlik olarak gerçek fiyatla karşılaştırılır:
- **Yön doğruluğu:** yükseliş/düşüş beklentisi tuttu mu (nötr tahminde fiyat aralıkta kaldı mı)
- **Aralık isabeti:** gerçekleşen fiyat tahmin edilen aralığın içinde mi

### 🔮 Kâhin — tahmin ligi (`kahin.py`, prototip)
Sosbos'un "itibar satın alınmaz, hak edilir" fikriyle bu botun "gerçeklikle ölç" motorunun birleşimi: **itibarın tek
kaynağı gerçek sonuç** olan bir tahmin ligi. Amaç: arkadaş grubuyla 4 hafta oynayıp insanların her gün geri gelip
gelmediğini (haftalık geri dönüş, kişi başı tahmin, kendiliğinden davet) ölçmek; tutarsa Sosbos bu çekirdekle kurulur.

- **Sorular (her gün 09:30):** iki kripto sorusu (BTC + gün gün dönen bir altcoin: "<kapanış anı> ile 24 saat sonrası
  arasında yükselecek mi?") ve hafta içi BIST 100 ("bugünkü kapanış bir öncekinin üstünde mi?"). Yönetici elle soru
  açabilir (ör. "Kasım aylık enflasyonu %2'yi aşar mı?") ve sonucunu girer.
- **Adillik:** kripto sorularında tahminler 12:00'de kapanır ve **kıyas fiyatı o anda** (1 dk mumun açılışı) alınır;
  BIST sorusu seans açılışında (10:00) kapanır. Kimse sonucu görerek tahmin yapamaz. Geç açılan günlerde (sunucu
  uyandı / elle) kripto penceresi en az ~2 saat olur, BIST sorusu o gün açılmaz.
- **Tahmin:** butonlarla EVET olasılığı %10 / %30 / %50 / %70 / %90; kapanana kadar değiştirilebilir.
- **Puan (Brier):** `100 × (0.25 − (olasılık − sonuç)²) / 0.25` → %50 = 0 (yazı-tura), %90 + doğru = +96,
  %90 + yanlış = −224, %70 + doğru = +64. Dürüst bir puanlama: en yüksek beklenen puan gerçekten inanılan olasılığı
  söyleyerek alınır, körlemesine %90 basmak cezalandırılır.
- **🤖 Analiz Botu da oyuncu:** olasılığı kısa vade analiz skorundan (−1…+1 → %15…%85). "Botu yenebilir misin?"
- **Sonuç:** otomatik (5 dakikada bir kontrol; kripto 1 dk mumdan, BIST günlük kapanıştan); veri 6 saat gelmezse
  soru iptal (puansız). Her sohbete tek sonuç mesajı: oyuncuların puanı, bot, topluluk ortalaması.
- **Sıralama ve karne:** haftalık / tüm zamanlar (toplam, tahmin sayısı, tahmin başı ortalama), kişisel karne
  (Brier skoru, botla kıyas, **kalibrasyon**: "%70 dediğinde gerçekte kaçı oldu"). Pazartesi 10:00 haftalık sıralama.
- **Erişim:** arkadaşlarla oynansın diye `/kahin` ve tahmin butonları `ALLOWED_CHAT_IDS` dışındakilere de açıktır;
  diğer komutlar (analiz, alarm, portföy…) kısıtlı kalır. Yönetici: `ALLOWED_CHAT_IDS` içindeki kullanıcı ya da
  `KAHIN_ADMIN_IDS` ortam değişkeni.
- **Hukuki çizgi:** gerçek para / kripto / ödül yok (bahis sayılmaz), sinyal satılmaz; oyun ve yatırım tavsiyesi değildir.

| Komut | Ne yapar |
|---|---|
| `/kahin` | Açık sorular (butonlarla tahmin) |
| `/kahin tablo` · `/kahin tablo tum` | Haftalık / tüm zamanlar sıralaması |
| `/kahin karne` · `/kahin yardim` | Kişisel karne · kurallar ve puanlama |
| `/kahin ad Takma Ad` · `/kahin bildirim kapat\|ac` | Görünen ad · günlük soruları alma/al |
| `/kahin soru 03.12.2026 10:00 \| Soru?` | (yönetici) Elle soru; tarih = tahminlerin kapanışı |
| `/kahin sonuc 12 evet\|hayir\|iptal` · `/kahin olustur` | (yönetici) Elle sonuç · günün sorularını hemen aç |

---

## 🔌 Veri kaynakları (hepsi ücretsiz, API anahtarı gerektirmez)

| Veri | Kaynak |
|---|---|
| Kripto fiyat/mum | Binance (yedek: Bybit) |
| Coin bilgisi, BTC dominansı | CoinGecko |
| BIST fiyat/mum, şirket bilgisi, USD/TRY | Yahoo Finance (`yfinance`, ~15 dk gecikmeli) |
| Korku/Açgözlülük endeksi | alternative.me |
| Haberler, KAP bildirim haberleri | Google Haberler RSS (Türkçe) |
| Ekonomik takvim | ForexFactory haftalık akışı |
| Vadeli işlem verileri | Binance Futures (fonlama, açık pozisyon, long/short) |
| Çeviri | Google Translate ücretsiz uç noktası (yedek: MyMemory) |

---

## 🗂 Proje yapısı

| Dosya | Görevi |
|---|---|
| `bot.py` | Telegram komutları, butonlar, zamanlanmış işler (alarm, özet, karne, tarama, sanal portföy, takvim, KAP), webhook sunucusu |
| `analysis.py` | Gösterge puanlama, tahmin, rapor metni (`python analysis.py eth` ile terminalden test) |
| `indicators.py` | Gösterge formülleri (harici TA kütüphanesi yok) |
| `charts.py` | Grafik görseli (matplotlib) |
| `alerts.py` | Alarm kontrolleri ve eşikler |
| `backtest.py` | Geriye dönük test ve ağırlık optimizasyonu (`python backtest.py`) |
| `scanner.py` | Günün fırsatları taraması (BIST 100 listesi burada) |
| `events.py` | Ekonomik takvim ve KAP/şirket haberi alarmları (TCMB tarihleri `TR_EVENTS`) |
| `futures.py` | Binance vadeli işlem verileri |
| `paper.py` | Sanal portföy |
| `learn.py` | Alarm öğrenme döngüsü: kayıt, sonuç ölçümü, karne, haftalık eşik ayarı |
| `features.py` | Takip listesi, hedef, portföy, karne, karşılaştırma, sabah özeti |
| `data.py` | Kripto (Binance/Bybit) ve BIST (Yahoo) mum verisi, SSL ayarları |
| `coininfo.py` · `stockinfo.py` | Coin ve şirket bilgi kartları |
| `market.py` | Piyasa havası, haberler, anlık fiyat |
| `ai.py` | Gemini: analiz yorumu (`python ai.py eth` ile terminalden test; 30 dk önbellek), alarm "olası neden" açıklaması, haftalık alarm değerlendirmesi |
| `translate.py` | Ücretsiz İngilizce → Türkçe çeviri |
| `store.py` | Veri katmanı: Supabase REST (yoksa yerel `store.json`) |
| `supabase_schema.sql` | Veritabanı tabloları (temel) |
| `supabase_migration_2.sql` · `_3` · `_4` · `_5` | KAP/takvim/sanal portföy · alarm öğrenme tabloları · dönüş alarmı sütunları · Kâhin tabloları (sırayla çalıştırılır, tekrar çalıştırılabilir) |
| `kahin.py` | Kâhin tahmin ligi: günlük sorular, tahmin, otomatik sonuç, Brier puanı, sıralama, karne |
| `render.yaml` | Render kurulum tanımı (ücretsiz plan, Frankfurt) |

---

## 🚀 Kurulum

### 1. Telegram botu
Telegram'da **@BotFather** → `/newbot` → bot adı ve kullanıcı adı → **token**'ı alın.

### 2. Supabase (veritabanı)
1. **SQL Editor**'e sırayla `supabase_schema.sql`, `supabase_migration_2.sql`, `supabase_migration_3.sql`,
   `supabase_migration_4.sql` ve `supabase_migration_5.sql` içeriğini yapıştırıp **Run** deyin. (Hepsi tekrar
   çalıştırılabilir. 4. dosya çalıştırılmasa da bot çalışır; yalnız dönüş alarmının ölçümleri kaydedilmez. 5. dosya
   Kâhin için gereklidir.)
2. **Project Settings → API** sayfasından *Project URL* ve **service_role** anahtarını alın.

### 3. Render (sunucu)
1. GitHub ile giriş → **New + → Blueprint** → bu repo. `render.yaml` ayarları otomatik okur.
2. **Environment** bölümüne ekleyin:

| Değişken | Değer |
|---|---|
| `TELEGRAM_BOT_TOKEN` | BotFather token'ı |
| `SUPABASE_URL` | Supabase Project URL |
| `SUPABASE_KEY` | Supabase **service_role** anahtarı (gizli tutun) |
| `ALLOWED_CHAT_IDS` | *(önerilir)* Sadece sizin chat ID'niz; boşsa bot herkese açık |
| `GEMINI_API_KEY` | *(isteğe bağlı)* aistudio.google.com → **Get API key** (ücretsiz, faturalandırmayı açmayın). Varsa analizlerde yapay zekâ yorumu çıkar |
| `KAHIN_ADMIN_IDS` | *(isteğe bağlı)* Kâhin'de elle soru açıp sonuç girebilecek Telegram kullanıcı no'ları (virgülle). `ALLOWED_CHAT_IDS` içindekiler zaten yöneticidir |
| `GEMINI_MODEL` | *(isteğe bağlı)* Varsayılan sıra: `gemini-flash-latest` → `gemini-3.8-flash` → `gemini-flash-lite-latest` (biri yoğun/kapalıysa sıradaki denenir) |
| `ALERT_CHAT_IDS` | *(eski ayar)* Varsa ilk açılışta veritabanına taşınır |

GitHub'a her gönderimde Render botu otomatik günceller (Auto-Deploy).

**Render ücretsiz plan notu:** 15 dakika istek gelmeyen servis uyur. Bot alarmları kaçırmamak için kendi `/health`
adresini 10 dakikada bir yoklayarak uyanık kalır; ayda 750 saatlik ücretsiz kullanım tek servis için yeterlidir.

### Yerelde çalıştırma
```bash
pip install -r requirements.txt
cp .env.example .env      # token'ı (ve isterseniz Supabase bilgilerini) yazın
python bot.py             # webhook adresi yoksa polling modunda çalışır
python analysis.py eth    # Telegram olmadan terminalde rapor
python analysis.py bist thyao
```
Supabase tanımlı değilse veriler yerel `store.json`'a yazılır (git'e gönderilmez).
Kurumsal ağlarda SSL denetimi için Windows sertifika deposu otomatik kullanılır (`truststore`).

---

## ⚠️ Sınırlar
- BIST verisi ~15 dakika gecikmelidir (anlık veri ücretli).
- Yapay zekâ yorumu yalnızca botun hesapladığı sayıları yorumlar, isabeti artırmaz ve hata içerebilir. Gemini ücretsiz katmanında gönderilen veriler (göstergeler ve haber başlıkları; portföy gönderilmez) Google tarafından modelleri geliştirmek için kullanılabilir. Kota dolarsa ya da servise ulaşılamazsa kural tabanlı yorum gelir.
- Yahoo'nun BIST için F/K ve PD/DD oranları güvenilir olmadığından gösterilmez.
- Binance/Bybit'te USDT paritesi olmayan coinlerde yalnızca bilgi kartı gelir; 60 günden kısa geçmişi olanlarda teknik analiz yapılamaz.
- Çeviri ve haberler resmi olmayan ücretsiz uç noktalara dayanır; erişilemezse açıklama İngilizce gelir veya haber bölümü atlanır.
- Alarmlar en fazla 5 dakika gecikmeyle gelir.
- KAP alarmları resmi KAP akışı değildir (KAP'ın açık API'si yok); KAP bildirimlerini aktaran haberleri yakalar, birkaç dakika gecikebilir.
- TCMB faiz kararı tarihleri ücretsiz takvimde yok; `events.py` içindeki `TR_EVENTS` listesine elle eklenir.
- BIST 100 listesi `scanner.py` içinde sabittir; endeks bileşimi değişince güncellenmelidir.
