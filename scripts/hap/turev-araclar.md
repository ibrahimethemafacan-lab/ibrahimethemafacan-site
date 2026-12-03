---
ders: Türev Araçlar, Piyasalar ve Risk Yönetimi
lisans: SPF Türev Araçlar
---
## Bu ders nasıl sorulur

Türev Araçlar sınavı dokuz başlıktan soru getirir: **temel kavramlar**, **piyasalar**, **vadeli işlemler** (teminat hesabı), **opsiyonlar** (kâr-zarar, primi etkileyen faktörler), **swaplar** (değerleme), **egzotik opsiyonlar ve CDS**, **risk yönetimi** (hedge yönü), **fiyatlama** (taşıma maliyeti, Black-Scholes, put-call paritesi, Greek'ler) ve **opsiyon stratejileri**. Soruların yarısına yakını kısa hesaptır; kalan kısım "hangi pozisyon" ve "ne olur" sorularıdır.

::: ezber Sınavın çekirdeği
- Türev, değeri bir **dayanak varlığa** bağlı sözleşmedir; spotta teslim hemen, türevde ileri tarihte
- Dünyada türevlerin çoğu **tezgâhüstünde**; en yaygın dayanak **faiz**, sonra döviz. Türkiye'de en yaygın **endeks vadelisi**, sonra döviz vadelisi
- **Forward:** OTC, kişiye özel, teminatsız, karşı taraf riski var. **Futures:** borsada, standart, teminatlı, günlük değerleme; çoğu (%60'tan fazlası) vadeden önce ters işlemle kapanır
- Teminat: başlangıç → sürdürme (genelde **%75**; VİOP'ta 2017'den beri **%100**) → çağrıda **başlangıç teminatına** tamamlanır
- Opsiyon **hak** verir; alıcının zararı primle, satıcının kârı primle sınırlıdır
- Volatilite ve vade artarsa call ve put **artar**; faiz artarsa call artar, put azalır; temettü artarsa call azalır, put artar
- Put-call paritesi yalnız **Avrupa tipi**: c + K·e^(−rT) = p + S
:::

## 1. Temel kavramlar

- **Türev:** spot piyasa ürünü baz alınarak üretilen, performansı dayanak varlığın sözleşme süresince aldığı değere bağlı finansal ürün.
- **Organize piyasa:** kuralları belli, ürünleri standart (CBOT, CME, VİOP). **Tezgâhüstü (OTC):** bunun dışındaki her şey.
- **Tarihçe:** Milet'te Thales'in zeytin vadelisi, Japonya'da Dojima pirinç vadelileri.
- **Büyüklük (BIS, Aralık 2018):** OTC yaklaşık **544 trilyon $** (faiz %80, döviz %17, CDS ~8 trilyon $); organize ~95 trilyon $. En yoğun bölge **Kuzey Amerika**, sonra Avrupa.
- **Türkiye:** en çok hisse endeks vadelisi, sonra döviz vadelisi; opsiyonda endeks opsiyonu.

| İşlev | Açıklama |
|---|---|
| **Fiyat keşfi** | Gelecek beklentisi ve volatilite sürekli fiyatlanır |
| **Risk yönetimi (hedging)** | Kur, emtia ve faiz riskleri sigortalanır; **en önemli fayda** |
| **Spekülasyon** | Kaldıraç: küçük teminatla büyük pozisyon |
| **Arbitraj** | Risksiz eş zamanlı al-sat; **fiyatlamanın temeli** |

- **Arbitraj örneği:** hisse İstanbul'da 95 $, New York'ta 100 $ → İstanbul'dan al, New York'ta sat, **5 $** risksiz kâr. Arbitraj fırsatlarının olmaması türev fiyatlamanın temelidir.
- **Eleştiriler:** 2007–2008 krizinde yüksek kaldıraçlı karmaşık ürünlerin yanlış fiyatlanması, yetersiz teminat, yatırımcının ürünü tanımaması.

::: tuzak
"Nakit gereksinimi" türev kullanma nedeni değildir. Türevin en iyi tanımı "performansı dayanak varlığa bağlıdır". Türevlerin yaygınlaşmasının nedeni **düşük işlem maliyetidir**.
:::

## 2. Türev araç piyasaları

Üç ana grup: **vadeli işlemler** (forward, futures), **opsiyonlar** ve **swaplar**. Forward, futures ve swap **iki tarafı da** bağlar; opsiyon yalnız **satıcıyı** bağlar.

| Özellik | Forward | Futures | Swap | Opsiyon |
|---|---|---|---|---|
| Piyasa | OTC | Organize | Çoğunlukla OTC | İkisi de |
| Standart | Hayır | Evet | Hayır (ISDA) | Borsada evet |
| Başta ödeme | Yok | Teminat | Yok | Alıcı prim öder |
| Temerrüt riski | Var | Teminatla yok | Var | OTC'de alıcı taşır |
| Erken çıkış | Zor | Ters işlemle kolay | Devrederek | Satarak |
| Kimler | Kurumsal | Bireysel de | Kurumlar | Herkes |

- **Forward örneği:** spot USD/TL 3, 3 ay forward 3,10. Uzun taraf 1.000 $'ı 3.100 TL'ye alır. Vadede kur 3,30 olursa kâr **200 TL**; kur düşse de 3,10'dan almak zorundadır.
- **Swap:** nakit akışlarının değişimi; aynı para birimi **faiz swapı**, farklı para birimi **döviz swapı**. Swap bir dizi forward gibidir; işlem hacmi **en büyük** türevdir.
- **Opsiyon:** alma (**call**) veya satma (**put**) hakkı; bedeli **prim**. Dört taraf: call alan, call satan, put alan, put satan.
- **Nosyonel esas:** sözleşmede belirtilen dayanak varlık miktarı.
- Forward'da **günlük değerleme yoktur**, futures'tan daha az likittir. Endeks futures alanın temel riski piyasanın **düşmesidir**.

## 3. Vadeli işlem sözleşmeleri

- Forward ve futures belirli fiyat ve vadede **alma (uzun)** veya **satma (kısa)** yükümlülüğü verir; vadede bir taraf diğerinin zararını karşılar.

| Kim | Risk | Pozisyon |
|---|---|---|
| İthalatçı, döviz borçlusu | Kurun **yükselmesi** | **Uzun** (döviz al) |
| İhracatçı, döviz varlığı olan | TL'nin **değerlenmesi** | **Kısa** (döviz sat) |

- **Uzlaşı:** fiziki (varlık teslimi) veya nakdi (yalnız fark); döviz forward'larında genelde nakdi.
- **FRA (forward rate agreement):** faiz forward'ı. **Uzun FRA faiz yükselince** kazanır (%10'dan alındı, %12 oldu → %2 kâr).

### Teminat mekanizması

- **Başlangıç teminatı:** iki taraf da yatırır; kabaca günlük volatilitenin 3 katı (σ %2 → %6).
- **Sürdürme teminatı:** genelde başlangıcın **%75**'i; **VİOP'ta Mart 2017'den beri %100**.
- **Teminat tamamlama çağrısı:** bakiye sürdürme seviyesinin **altına inerse** hesap **başlangıç teminatına** tamamlanır. Tam eşitse çağrı yok.
- **Uzlaşma fiyatı:** VİOP'ta seansın **son 10 dakikasının** miktar ağırlıklı ortalaması.

| Gün | Vadeli kur | Günlük K/Z | Bakiye | Durum |
|---|---|---|---|---|
| 0 | 3,20 | — | 32.000 | Başlangıç (100.000 $, %10) |
| 1 | 3,25 | +5.000 | 37.000 | |
| 2 | 3,23 | −2.000 | 35.000 | |
| 3 | 3,15 | −8.000 | 27.000 | |
| 4 | 3,12 | −3.000 | 24.000 | Sürdürmeye **eşit**, çağrı yok |
| 5 | 3,11 | −1.000 | 23.000 | Çağrı: **9.000 TL** yatır |

::: formul Teminat ve kaldıraç kısayolları
- **Çağrı fiyatı:** fark = (Başlangıç − Sürdürme) / birim. Uzun pozisyonda çağrı **giriş − fark** altında; kısada **giriş + fark** üstünde
- Altın, 100 ons, teminat 3.000 / 2.500 TL → fark 5 TL; 500'den uzun → **495** altı; 505'ten kısa → **510** üstü
- **Kaldıraç** = Pozisyon değeri / Başlangıç teminatı: 2.220 TL kontrat, 115 TL teminat → **19,3**
- Uzun futures'ta kayıp sınırlı (fiyat sıfıra iner), kısa futures'ta teorik olarak **sınırsız**
:::

- **VİOP:** VOB **4 Şubat 2005**'te İzmir'de başladı; VİOP **21 Aralık 2012**; birleşme 2013.
- **Kriz sonrası:** G20 (2009) standart OTC türevlerin borsaya ve merkezi karşı tarafa taşınmasını kararlaştırdı; **Dodd-Frank (2010)** swapları CFTC denetimine aldı; swaplardan da teminat istenmeye başlandı; **DTCC (2011)** raporlama zorunluluğu.

## 4. Opsiyonlar

- **Avrupa tipi** yalnız vadede, **Amerikan tipi** vadeye kadar her an kullanılır. Alıcı **prim öder**, teminat **satıcıdan** istenir.
- **Opsiyon fiyatı = içsel değer + zaman değeri.** Yatırımcı türleri: hedger, spekülatör, arbitrajör.

| Durum | Call | Put |
|---|---|---|
| **Primde (ITM)** | S > X | S < X |
| **Başabaş (ATM)** | S = X | S = X |
| **Primden uzak (OTM)** | S < X | S > X |

### Primi etkileyen 6 faktör

| Faktör artarsa | Call | Put | Neden |
|---|---|---|---|
| Dayanak fiyatı | ↑ | ↓ | Call'un içsel değeri artar |
| Kullanım fiyatı | ↓ | ↑ | Pahalıya alma hakkı daha az değerli |
| Vade | ↑ | ↑ | Daha çok belirsizlik |
| **Volatilite** | ↑ | ↑ | Kullanılma olasılığı artar |
| Risksiz faiz | ↑ | ↓ | X'in bugünkü değeri düşer |
| Temettü | ↓ | ↑ | Temettü hisse fiyatını düşürür |

### Vadede kâr-zarar (X = 40, call primi 4, put primi 3)

| Pozisyon | Formül | En çok kâr | En çok zarar | Başa baş |
|---|---|---|---|---|
| **Uzun call** | max(S−X, 0) − c | Sınırsız | 4 | **44** |
| Kısa call | c − max(S−X, 0) | 4 | **Sınırsız** | 44 |
| **Uzun put** | max(X−S, 0) − p | 37 | 3 | **37** |
| Kısa put | p − max(X−S, 0) | 3 | 37 | 37 |

- Opsiyon grafiği **kullanım fiyatında kırılır**; forward ve futures'ta kırılma yoktur. **Çıplak call satmak** en riskli pozisyondur.
- **Döviz opsiyonu başa başı:** X 3,6432 + dolar başına prim 0,036 ≈ **3,680**.
- Opsiyon fiyatı dayanak varlığın fiyatından **daha oynaktır**.

## 5. Swaplar

| Özellik | Faiz swapı | Döviz swapı |
|---|---|---|
| Para birimi | Tek | İki |
| Anapara değişimi | **Yok** | **Başta ve vadede**, aynı kurdan |
| Netleşme | Var | Yok |
| Gerekçe | Faiz riskini yönetmek | **Göreli maliyet avantajı** |

- **Örnek:** 100 milyon nominal, A %10 sabit öder, LIBOR alır; LIBOR %8 → A net **2 milyon** öder. **Sabit ödeyen** faiz artışı bekler.
- **Kullanım:** LIBOR+%2 ile borçlanan şirket, **sabit öde / değişken al** swapıyla borcunu sabite çevirir.
- **Döviz swapı:** 25 milyon € ↔ 31,25 milyon $; her taraf aldığı döviz üzerinden faiz öder (3.125.000 $ ve 2.000.000 €); vadede anaparalar iade edilir.

::: formul Swap değerleme
- **Sabit ödeyen:** V = B(değişken) − B(sabit); **sabit alan:** V = B(sabit) − B(değişken). Başlangıçta değer ≈ **0**
- Değişken bacak ödemeden hemen sonra nominale eşittir; tek nakit akışı olarak (L + k)·e^(−rt) indirgenir
- Örnek: B(sabit) ≈ 1.031.838, B(değişken) ≈ 1.028.952 → sabit alan için **+2.886 TL**
- **Döviz swapı** (TL alıp € ödeyen): V = B(TL) − S × B(€)
:::

## 6. Egzotik opsiyonlar ve CDS

| Tür | Nasıl çalışır | Maliyet |
|---|---|---|
| **Dijital** | Eşik aşılırsa sabit tutar, yoksa 0 (ödeme 100.000, prim 20.000 → kâr 80.000) | — |
| **Bariyerli** | Knock-out bariyerde **ölür**, knock-in bariyerde **doğar** | **Daha ucuz** |
| **Asya** | **Ortalama fiyata** göre ödeme (ortalama 102, X 100, 1.000 varil, prim 800 → **1.200 $**) | **Daha ucuz** |
| **Seçim (chooser)** | Call mı put mu olacağı sonradan seçilir | **Daha pahalı** |

- **Kredi temerrüt takası (CDS):** temerrüde karşı sigorta. Korumayı **alan periyodik prim** öder, korumayı **satan kredi olayında** öder. Uzlaşı fiziki veya nakdi; **tahvile sahip olmak gerekmez**.
- Prim **baz puanla** ifade edilir, **vade uzadıkça artar** (Türkiye 2017: 1 yıl 23, 5 yıl 161, 10 yıl 249 bp). Belirleyiciler: **temerrüt olasılığı** ve **tazmin oranı**.
- **Örnek:** 10 milyon, 500 bp, 5 yıl, tazmin %100: temerrüt yoksa toplam prim **2,5 milyon**; 1. yıl temerrüdünde kayıp 10 milyon yerine **500.000 TL**.

::: tuzak
"Az maliyetli olmak" bir opsiyonu egzotik yapmaz: **seçim opsiyonu egzotiktir ama pahalıdır**.
:::

## 7. Türevlerle risk yönetimi

Finansal risk bilanço uyumsuzluğundan doğar; korunmak için bilançodaki pozisyonun **tam tersi** türev pozisyonu alınır.

| Kim | Risk | Hedge |
|---|---|---|
| Döviz borçlusu, ithalatçı | Kur ↑ | USD/TL vadeli **uzun** |
| İhracatçı, döviz yatırımcısı | Kur ↓ | USD/TL vadeli **kısa** |
| Hisse fonu yöneticisi | Endeks ↓ | Endeks vadeli **kısa** veya endeks **put al** |

| Endeks vadede | Fon (100 milyon) | Futures hedge | Koruyucu put (prim 2,5 milyon) |
|---|---|---|---|
| 60.000 | −25 milyon | 0 | −2,5 milyon |
| 70.000 | −12,5 milyon | 0 | −2,5 milyon |
| 80.000 | 0 | 0 | −2,5 milyon |
| 90.000 | +12,5 milyon | 0 | **+10 milyon** |

**Futures** fiyatı iki yönde kilitler, yukarı potansiyel feda edilir. **Put** bir taban koyar ve yükselişi açık bırakır; bedeli primdir.

## 8. Fiyatlama

- **Baz = Spot − Vadeli**; vadede **0**. Baz daralırsa **kısa hedger** kazanır. **Baz riski** fiyat riskinden düşüktür.
- **Contango:** vadeli > beklenen spot (uzak vade pahalı). **Backwardation:** tersi.
- **Arbitraj:** vadeli pahalıysa vadeliyi **sat**, spotu **al** (cash and carry); ucuzsa vadeliyi al, spotu açığa sat.

| Dayanak | Teorik vadeli fiyat |
|---|---|
| **Döviz** | S·e^((rd−rf)T); basit: S(1 + rd·T) / (1 + rf·T) |
| Hisse | (S − I)·e^(rT); I = temettülerin bugünkü değeri |
| **Endeks** | S·e^((r−q)T); q = temettü verimi |
| Kıymetli maden | (S + U)·e^((r−L)T); L = kiralama getirisi |
| Tüketim malı | S·e^((r+u−y)T); y = elde tutma faydası |

- **En ucuz teslim edilecek tahvil (CTD):** tahvil fiyatı − (uzlaşma × çevrim faktörü) **en düşük** olan.

::: formul Black-Scholes ve parite
- c = S·e^(−qT)·N(d₁) − X·e^(−rT)·N(d₂); p = X·e^(−rT)·N(−d₂) − S·e^(−qT)·N(−d₁)
- d₁ = [ln(S/X) + (r − q + σ²/2)T] / σ√T; d₂ = d₁ − σ√T
- **Gözlenemeyen tek girdi volatilitedir.** S = X = 14, r %10, σ %20, 6 ay → c ≈ **1,12**, p ≈ **0,48**
- **Put-call paritesi:** S 10, K 11, p 2, r %12, 6 ay → c ≈ **1,64**; piyasada c = 2 ise arbitraj kârı **0,38 TL**
- **Sınırlar:** max(S − K·e^(−rT), 0) ≤ c ≤ S; max(K·e^(−rT) − S, 0) ≤ p ≤ K·e^(−rT)
- **Binom:** p = (e^(rΔt) − d) / (u − d); c = e^(−rΔt)[p·cu + (1−p)·cd]
:::

| Greek | Ölçtüğü | Akılda tut |
|---|---|---|
| **Delta** | Spot → prim | Call **0…1**, put **−1…0**, ATM ≈ **0,5** |
| **Gamma** | Spot → delta | Deltanın değişim hızı; ATM'de en yüksek |
| **Teta** | Zaman → prim | Vade azaldıkça prim **erir** |
| **Vega** | Volatilite → prim | Call ve put için **pozitif** |
| **Rho** | Faiz → prim | **En az etkili** |

- **Delta-nötr:** 13 hisse / 0,52 = **25 call sat**. Sürekli ayarlama **dinamik korunmadır**.
- **Temettüsüz hissede Amerikan call erken kullanılmaz** (Avrupa call'a eşittir); Amerikan put derin ITM'de erken kullanılabilir. İflas riski yüksek şirkette Amerikan put > Avrupa put.

## 9. Opsiyon stratejileri

| Strateji | Kurulum | Beklenti | En çok kâr | En çok zarar |
|---|---|---|---|---|
| **Bull call spread** | Uzun call X1 + kısa call X2 | Sınırlı yükseliş | (X2 − X1) − net prim | Net prim |
| Bull put spread | Uzun put X1 + kısa put X2 | Yükseliş | Net prim | (X2 − X1) − net prim |
| Bear call spread | Kısa call X1 + uzun call X2 | Düşüş | Net prim | (X2 − X1) − net prim |
| **Bear put spread** | Kısa put X1 + uzun put X2 | Düşüş | (X2 − X1) − net prim | Net prim |
| **Uzun pergel (straddle)** | Uzun call + put, aynı X | **Büyük hareket**, yön belirsiz | Sınırsız | Toplam prim |
| Uzun çanak (strangle) | Uzun put X1 + call X2 | Büyük hareket, daha ucuz | Sınırsız | Toplam prim |
| Kısa pergel / çanak | Kısa call + put | **Durgunluk** | Toplam prim | Sınırsız |
| **Uzun kelebek** | Uzun X1 + 2 kısa X2 + uzun X3 | X2 civarı, durgunluk | X2 − X1 − net prim | Net prim |
| Strip / strap | 1 call + 2 put / 2 call + 1 put | Hareket; düşüş / yükseliş ağırlıklı | Sınırsız | Toplam prim |
| **Koruyucu put** | Hisse + uzun put | Sigorta (sentetik uzun call) | Sınırsız | Prim |
| **Korunmalı alım (covered call)** | Hisse + kısa call | Ek getiri (sentetik kısa put) | Prim + X − S₀ | S₀ − prim |

**Örnek bull call spread:** uzun call X = 35 (prim 7) + kısa call X = 45 (prim 2) → net prim 5; en çok kâr **5**, en çok zarar **5**, başa baş **40**.

::: tuzak
Yön beklentisi → **dikey yayılma** (bull/bear spread). Büyük hareket, yön belirsiz → **uzun pergel veya çanak**. Durgunluk → **kısa pergel/çanak** veya **uzun kelebek**. Sentetik uzun hisse = uzun call + kısa put (aynı X).
:::

## 10. Son gün tablosu

| Konu | Sayı veya kural |
|---|---|
| OTC türev büyüklüğü (2018) | ~544 trilyon $; faiz %80 |
| Sürdürme teminatı | Genelde %75; VİOP %100 |
| Teminat çağrısı | Başlangıç teminatına tamamlanır |
| VİOP uzlaşma fiyatı | Son 10 dakika ağırlıklı ortalama |
| VOB / VİOP | 4 Şubat 2005 / 21 Aralık 2012 |
| Dodd-Frank / DTCC | 2010 / 2011 |
| Kaldıraç | Pozisyon / başlangıç teminatı |
| Uzun call başa baş | X + prim |
| Uzun put başa baş | X − prim |
| Faiz swapı | Anapara değişmez, netleşir |
| Döviz swapı | Anapara başta ve vadede değişir |
| Sabit ödeyenin swap değeri | B(değişken) − B(sabit) |
| Baz | Spot − vadeli; vadede 0 |
| Endeks vadeli | S·e^((r−q)T) |
| Döviz vadeli | S·e^((rd−rf)T) |
| Put-call paritesi | c + K·e^(−rT) = p + S (Avrupa) |
| Delta | Call 0…1; put −1…0; ATM 0,5 |
| Vega | Call ve put pozitif |
| En az etkili Greek | Rho |
| CDS | Prim baz puan; vade uzadıkça artar |
| Ucuz egzotikler | Bariyerli, Asya |
| Pahalı egzotik | Seçim opsiyonu |
| Durgunluk stratejisi | Kısa pergel/çanak, uzun kelebek |
