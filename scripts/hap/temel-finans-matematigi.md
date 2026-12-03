---
ders: Temel Finans Matematiği ve Değerleme Yöntemleri
lisans: SPF Düzey 3 ve Türev Araçlar
---
## Bu ders nasıl sorulur

Soruların çoğu **hesap sorusudur**: bileşik faiz ve anüite, efektif faiz, ortalama getiriler, portföy riski, FVFM ile gerekli getiri, Gordon modeli, tahvil fiyatı ve süre, Sharpe ve Treynor. Teknik analiz ve Porter gibi bölümlerden ise kısa kavram soruları gelir. Bu notta formüller kutularda; her birinin yanında kitap tipi bir örnek var. Sınavda hesap makinesiyle hızlı çözmek için **dönem sayısını ve dönemsel oranı doğru kurmak** en kritik adımdır.

::: ezber Derse girmeden önce kafada olması gerekenler
- Aylık ödemeli kredide **yıllık oran / 12**, dönem sayısı **ay**; dönem başı ödemede sonucu **(1 + r)** ile çarp
- Aritmetik ortalama ≥ geometrik ortalama; gerçekleşen birikimi **geometrik** verir
- **E(r) = rf + β × (E(rm) − rf)**; β pazarda 1, risksiz varlıkta 0
- **Gordon: P0 = D1 / (r − g)**, şart r > g, payda **gelecek yılın** temettüsü
- Faiz düşüşünün fiyatı artırması, aynı artışın düşürmesinden büyüktür (konveksite)
:::

## 1. Paranın zaman değeri

| Faiz | Formül | Örnek (100 TL, %10, 5 yıl) |
|---|---|---|
| Basit | GD = BD × (1 + r × t) | 150 TL |
| Bileşik | GD = BD × (1 + r)^t | 161,05 TL |
| Sürekli bileşik | GD = BD × e^(r × t) | 164,87 TL |

::: formul Efektif ve sürekli faiz
- **EYO = (1 + r/m)^m − 1**. %20 yarıyıllık bileşik → (1,10)² − 1 = **%21**; %8 çeyreklik → **%8,24**
- Sürekli bileşikte **EYO = e^r − 1**: %10 → **%10,517**. Ters yön: r = ln(1 + EYO); %21 EYO → **%19,06**
- m arttıkça EYO artar; en büyük değer sürekli bileşikte
:::

::: formul Bugünkü değer, anüite, perpetüite
- BD = NA / (1 + r)^t
- **Anüitenin GD'si** (dönem sonu) = A × [(1 + r)^n − 1] / r
- **Anüitenin BD'si** (dönem sonu) = A × [1 − 1/(1 + r)^n] / r; **dönem başı** ödemede × (1 + r)
- **Düz perpetüite** BD = A / r. Yıllık kira 80.000 TL, getiri %40 → **200.000 TL**
- **Büyüyen perpetüite** BD = A1 / (r − g). Gelecek yıl kira 200.000, büyüme %8, iskonto %18 → **2.000.000 TL**
:::

**Kredi hesabı:** 5.000.000 TL, 60 ay, yıllık %30 (aylık %2,5), ay sonu taksit → taksit **161.767 TL**. İlk taksitin **faiz payı = kalan anapara × dönemsel faiz** = 125.000 TL; anapara payı = taksit − faiz = 36.767 TL. Kalan borç = kalan taksitlerin bugünkü değeri.

### Kitap tipi çözümler

- **Birikim hedefi:** 35.000 TL yıllık %20 bileşikle 10 yılda 35.000 × 1,2^10 = **216.711 TL** olur.
- **Bugünkü değer:** 4 ay sonra 1.500 TL lazım, aylık %4 → 1.500 / 1,04^4 = **1.282,2 TL**.
- **Düzenli birikim:** her ay sonu 600 TL, 3 ay, aylık %4 → 600 × 3,1216 = **1.872,96 TL**. Yıllık 10.000 TL, 5 yıl, %10 → **61.051 TL** (ilk ödeme 4 yıl faiz kazanır, sonuncu hiç kazanmaz).
- **Dönem başı ödemeli kredi:** 1.000.000 TL, 12 ay, aylık %2 → taksit **92.705 TL**; toplam faiz 112.466 TL.
- **Uzun vadede bileşik etki:** 1.000 TL, %10, 50 yıl → **117.391 TL**; bunun yalnızca 5.000 TL'si basit faizdir, gerisi faizin faizidir.

::: tuzak
Gordon ve büyüyen perpetüitede paydaya **bir sonraki dönemin** nakit akışı yazılır. Soru "geçen yıl ödenen temettü 5 TL" diyorsa önce D1 = 5 × (1 + g) bulunur. XYZ örneği: D0 = 5, g = %9, r = %18 → D1 = 5,45; P0 = 5,45 / 0,09 = **60,56 TL**.
:::

## 2. Getiri ve risk

::: formul Getiri ölçüleri
- **Elde tutma getirisi** = (P1 − P0 + D) / P0. 100 TL'lik hisse 110 TL oldu, 4 TL temettü → **%14**
- **Çok dönem:** (1 + R1)(1 + R2)…(1 + Rn) − 1. %11, %8, −%2 → **%17,48**
- **Geometrik ortalama** = [(1 + R1)…(1 + RT)]^(1/T) − 1. −%45, %32, %28 → aritmetik **%5**, geometrik **−%2,4**
- **Yıllıklandırma:** (1 + r dönem)^c − 1; aylık c = 12, haftalık 52, günlük 365 (soru 360 derse 360). Aylık %1,2 → **%15,39**
- **Reel getiri:** (1 + nominal) / (1 + enflasyon) − 1
- **Vergi sonrası:** r × (1 − t)
- **Kaldıraçlı getiri:** r + (B/Ö) × (r − r borç). %15 getiri, özkaynağın %50'si kadar %10 faizli borç → **%17,5**
:::

| Getiri yöntemi | Ne zaman kullanılır |
|---|---|
| Aritmetik ortalama | Gelecek tek dönem için beklenen getiri tahmini |
| Geometrik ortalama | Geçmiş çok dönemli performans, gerçekleşen birikim |
| Para ağırlıklı (İVO) | Yatırımcının kendi deneyimi; nakit giriş-çıkışlarından etkilenir |
| Zaman ağırlıklı | Yönetici performansı; nakit akışlarından etkilenmez |

- **Para ağırlıklı getiri** = iç verim oranı; yatırımcının giriş-çıkış zamanlamasını yansıtır. **Zaman ağırlıklı getiri** alt dönem getirilerinin bileşiğidir; nakit akışlarından etkilenmez, **fon yöneticisi performansını** ölçmek için kullanılır (GIPS standardı).
- Örneklem varyansında payda **T − 1**, anakütlede T.
- **Semivaryans** yalnızca hedefin altındaki getirileri hesaba katar; aşağı yönlü riski ölçer.

::: formul Portföy riski
- Kovaryans → **korelasyon ρ = Cov / (σ1 × σ2)**, −1 ile +1 arası
- **İki varlıklı portföy varyansı: σp² = w1²σ1² + w2²σ2² + 2w1w2ρσ1σ2**
- ρ = +1 ise risk ağırlıklı ortalamadır (çeşitlendirme yok); ρ = −1 ise uygun ağırlıkla risk **sıfırlanabilir**
- Risksiz varlıkla birleşim: **σp = w × σ riskli**
:::

**Örnek (beklenen getiri ve risk):** %60 olasılıkla %10, %40 olasılıkla %5 getiri → E(r) = 0,6 × 10 + 0,4 × 5 = **%8**; σ = √[0,6 × (10 − 8)² + 0,4 × (5 − 8)²] = √6 = **%2,45**.

**Örnek (korelasyonun etkisi):** C %12 getiri ve %18 risk, S %8 ve %10, eşit ağırlık → getiri her durumda %10; risk ρ = 0,5'te **%12,3**, ρ = 0'da **%10,3**, ρ = −0,5'te **%7,8**. Getiri değişmez, korelasyon düştükçe risk düşer.

**Risk primi basamakları:** devlet tahvili = nominal rf + vade primi; kurumsal tahvil = + kredi primi + likidite primi; hisse = + ilave risk primi. En yüksek prim hisse senedinde.

## 3. Portföy teorisi

- **Fayda fonksiyonu: U = E(r) − ½ × A × σ².** A > 0 riskten kaçınan, A = 0 riske kayıtsız, A < 0 riskten hoşlanan. Riskten kaçınanın kayıtsızlık eğrisi **pozitif eğimli**, kaçınma arttıkça daha dik.
- Örnek (A = 5): hisse fonu %25 getiri, %40 risk → U = 0,25 − 2,5 × 0,16 = −0,15; para piyasası fonu %15 ve %10 → U = 0,125 → **para piyasası fonu seçilir**.
- **Markowitz (1952):** ortalama-varyans modeli. **Etkin sınır:** her risk düzeyinde en yüksek getiriyi veren portföyler; en sol noktası **minimum varyans portföyü**.
- Çeşitlendirme **sistematik olmayan** riski yok eder; varlık sayısı arttıkça portföy varyansı **ortalama kovaryansa** yaklaşır. Sistematik risk çeşitlendirmeyle yok edilemez.
- **Tobin (1958) ayrım teoremi:** risksiz varlık eklenince tüm yatırımcılar **aynı riskli portföyü** (teğet portföy) tutar; risk tercihi yalnızca riskli ile risksiz arasındaki dağılımı belirler. Teğet noktanın solu **ödünç veren**, sağı **ödünç alan** portföylerdir.

## 4. FVFM ve arbitraj fiyatlama

**Sharpe, Lintner, Mossin** (1960'lar) Markowitz'in üzerine FVFM'yi kurdu.

::: formul FVFM
- **Sermaye Pazarı Doğrusu (SPD):** E(rp) = rf + σp × [(E(rm) − rf) / σm]. Risk ölçüsü **toplam risk (σ)**; yalnızca etkin portföyler üzerindedir
- **Beta: β = Cov(i, m) / σm² = ρ × σi / σm**
- **Menkul Kıymet Pazarı Doğrusu (MKPD):** E(ri) = rf + β × [E(rm) − rf]. Risk ölçüsü **beta**; tüm varlıklar dengede üzerindedir
- **Alfa** = beklenen getiri − FVFM getirisi. E(rm) %16, β 1,25, rf %8 → gerekli %18; beklenen %20 → **α = +%2 (ucuz)**
- Portföy betası = ağırlıklı ortalama betalar
:::

- β > 1 **agresif** (banka, otomotiv), 0–1 arası **defansif** (gıda, kamu hizmeti), β < 0 piyasayla ters yönlü.
- MKPD'nin **üstündeki** varlık ucuzdur (pozitif alfa), **altındaki** pahalıdır.
- Beta, **karakteristik doğrunun** (hisse getirisinin piyasa getirisine regresyonu) eğimidir. **R²** sistematik riskin toplam riskteki payıdır.

::: tuzak
SPD'de yatay eksen **standart sapma**, MKPD'de **beta**dır. "Çeşitlendirilebilir risk için prim ödenir mi?" sorusunun cevabı **hayır**; yalnızca sistematik risk fiyatlanır.
:::

**Arbitraj Fiyatlama Teorisi (Ross, 1976):** getiriler birden çok makro faktörle açıklanır; arbitraj olanağı olmadığında E(r) = rf + β1 × RP1 + β2 × RP2 + … Örnek: rf %6; primler %4, %2, −%6; betalar 1,2; 0,8; −0,5 → **%15,4**. AFT pazar portföyüne ihtiyaç duymaz, faktörleri söylemez.

**İyi çeşitlendirilmiş portföylerde arbitraj:** betası aynı (1,2) iki portföyden biri %12, diğeri %10 getiriyorsa düşük getirili **satılır**, yüksek getirili **alınır**; her 1 TL için 2 kuruş risksiz kazanç doğar. Bu işlem fiyatları dengeye getirene kadar sürer. Betası farklı portföylerde ise risk primleri **betalarla orantılı** olmalıdır.

**Fama-French üç faktör:** piyasa + **SMB** (küçük eksi büyük) + **HML** (yüksek eksi düşük PD/DD). **Carhart (1997)** dördüncü faktör olarak **momentum (WML)** ekledi.

## 5. Temel analiz ve değerleme

### Ekonomi ve sektör

- Analiz akışı **yukarıdan aşağıya:** ekonomi → sektör → şirket.
- **Öncü göstergeler** GSYH'den önce değişir (haftalık çalışma saati, işsizlik başvuruları, borsa endeksi, yeni siparişler); **eş anlı** göstergeler birlikte; **izleyen** göstergeler sonra (işsizlik süresi, birim işgücü maliyeti, ticari kredi stoku).
- **Ekonomik döngü:** genişleme → tepe → daralma (resesyon) → dip. Genişleme dönemleri daralmalardan **uzun** sürer; döngü asimetriktir. Döngüsel sektörler (otomotiv, dayanıklı tüketim, inşaat) daralmada en çok etkilenir; savunmacı sektörler (gıda, ilaç, kamu hizmetleri) daha az.
- **Sektörün yaşam evresi:** başlangıç (hızlı büyüme, düşük kâr), büyüme, olgunluk (yavaş büyüme, yüksek nakit), gerileme.
- **Porter'ın beş gücü:** yeni giriş tehdidi, tedarikçilerin pazarlık gücü, alıcıların pazarlık gücü, ikame ürünler, mevcut rakipler arasındaki rekabet. Devlet beşinci güç değildir.
- Tedarikçiler güçlüdür: sayıları azsa, ürünleri farklılaştırılmışsa, alıcının tedarikçi değiştirme maliyeti yüksekse. Alıcılar güçlüdür: az sayıda büyük alıcı varsa, ürün standartsa, geçiş maliyeti düşükse.
- **Giriş engelleri:** ölçek ekonomileri, ağ etkisi, sermaye ihtiyacı, marka sadakati, dağıtım kanallarına erişim, devlet düzenlemeleri.

### Değerleme yaklaşımları

| Yaklaşım | Yöntemler |
|---|---|
| Maliyet (varlık) | Defter değeri, **tasfiye değeri**, net aktif değer |
| Gelir | Temettü iskonto modeli, **FSNA ve ÖSNA** ile indirgenmiş nakit akımı |
| Piyasa | F/K, PD/DD, FD/FAVÖK, FD/Satış, PEG |

::: formul Gelir yaklaşımı
- **Gordon:** P0 = D1/(r − g). D0 = 4 TL, rf %10, risk primi %6, β 1,5, g %8 → r = %19, D1 = 4,32, **P0 = 39,27 TL**
- **Sürdürülebilir büyüme: g = ÖSK × b** (b = kâr tutma oranı)
- **BFBD (PVGO):** P0 = HBK1/k + BFBD. P0 > HBK1/k ise piyasa kârlı büyüme bekliyor
- **FSNA** = FVÖK × (1 − vergi) + amortisman − yatırım harcaması − ΔNİS → **AOSM** ile iskonto
- **ÖSNA** = FSNA − faiz × (1 − vergi) + net borçlanma → **özsermaye maliyeti** ile iskonto
- **AOSM** = ÖS/(ÖS + B) × kÖS + B/(ÖS + B) × kB × (1 − vergi)
- **Uç değer** = FSNA(n+1) / (AOSM − g)
- Özsermaye değeri = firma değeri − net borç
:::

**Çarpanlar:** F/K = fiyat / HBK; PD/DD 1'in altındaysa piyasa şirketi defter değerinin altında fiyatlıyor; **PEG = (F/K) / beklenen büyüme (%)**, 1'in altı büyümeye göre ucuz. **FD/FAVÖK** borç yapısından etkilenmez, borçlu şirketleri karşılaştırmakta F/K'dan iyidir.

**Değer tuzağı:** düşük PD/DD + düşük özsermaye kârlılığı + düşük büyüme. Ucuz görünen şirket ucuz kalmaya devam edebilir. Tersine yüksek F/K'ya rağmen PEG'i 1'in altında olan büyüme şirketi pahalı olmayabilir.

**Tasfiye değeri** faaliyet durursa varlıklar satılıp borçlar ödendikten sonra kalan tutardır; şirket değerinin tabanı sayılır. **Defter değeri** tarihi maliyete dayanır, enflasyonda gerçeği yansıtmaz.

## 6. Teknik analiz

- **Elliot dalgaları:** ana trend **5 dalga** (1, 3, 5 ana yön; 2, 4 düzeltme), düzeltme **3 dalga (A-B-C)**. Kurallar: 2. dalga 1. dalganın tamamını geri almaz; **3. dalga en kısa dalga olamaz**; 4. dalga 1. dalganın bölgesine girmez.
- Düzeltme formasyonları: **zigzag 5-3-5**, **yassı 3-3-5**, **üçgen 3-3-3-3-3**.
- **MACD** = 12 günlük EMA − 26 günlük EMA; **sinyal hattı** MACD'nin 9 günlük EMA'sı. MACD sinyali yukarı keserse al.
- **Hareketli ortalamalar:** basit, ağırlıklı ve üssel. Fiyat ortalamanın üstüne çıkarsa alım, altına inerse satım sinyali. Kısa vadeli ortalamanın uzun vadeliyi yukarı kesmesi yükseliş (altın kesişim) işaretidir. Düşüşte yönünü en önce çeviren **ağırlıklı** ortalamadır.
- **Destek ve direnç:** destek düşüşün durduğu, direnç yükselişin durduğu seviyedir. Kırılan direnç desteğe, kırılan destek dirence dönüşür.
- **Trend:** yükselen trend dipler birleştirilerek, alçalan trend tepeler birleştirilerek çizilir. En az iki nokta gerekir, üç nokta trendi teyit eder.
- **RSI** = 100 − 100/(1 + U/D), genellikle **14 gün**; **70 üstü aşırı alım (tepe)**, **30 altı aşırı satım (dip)**.
- Formasyonlar: **omuz-baş-omuz** (dönüş, boyun çizgisi kırılınca), ikili tepe/dip, üçgen, bayrak ve flama (devam).
- Boşluklar: **ortak**, **kopuş** (yeni trend başlangıcı), **kaçış/ölçüm** (trend ortası), **tükeniş** (trend sonu).

## 7. Tahvil ve bono değerlemesi

::: formul Tahvil
- **Fiyat** = Σ kupon/(1 + i)^t + nominal/(1 + i)^n
- **Cari verim** = yıllık kupon / fiyat
- Piyasa faizi **kupondan yüksekse** tahvil **iskontolu** (nominalin altında), düşükse **primli** satılır
- **Macaulay süresi** = nakit akışı zamanlarının bugünkü değer ağırlıklı ortalaması; kuponsuz tahvilde **vadeye eşit**; sonsuz tahvilde (1 + r)/r
- **Düzeltilmiş süre** = Macaulay / (1 + r); **ΔP/P ≈ −Dmod × Δi**
- **DV01 (BPV)** = Dmod × P × 0,0001
- Konveksite düzeltmesi: + ½ × konveksite × (Δi)²
:::

| Özellik | Süre (faiz riski) |
|---|---|
| Vade uzadıkça | Artar |
| Kupon arttıkça | **Azalır** |
| Piyasa faizi arttıkça | Azalır |
| Kuponsuz tahvil | En yüksek (vadeye eşit) |

- **Spot faiz** kuponsuz tahvillerden türetilir; **vadeli faiz:** (1 + zB)^B / (1 + zA)^A = (1 + F)^(B−A). Spot faiz vadeli faizlerin geometrik ortalamasıdır.
- **Bootstrapping:** kuponlu tahvil fiyatlarından sırayla spot faiz çıkarma.
- **Kirli fiyat = temiz fiyat + birikmiş faiz.** Tahviller temiz fiyatla kote edilir. Gün sayımı: devlet tahvili **Gerçek/Gerçek**, kurumsal tahvil **30/360**, hazine bonosu **Gerçek/360**.
- **Değişken faizli tahvil:** kupon = referans faiz + kotasyon marjı; faiz riski düşüktür. **TÜFE'ye endeksli tahvil** reel getiri sağlar.
- **Getiri eğrisi:** normalde **pozitif eğimli** (uzun vade daha yüksek faiz); durgunluk beklentisinde **ters (negatif)** eğim. **Getiri makası** iki tahvilin verim farkıdır; belirsizlikte genişler, risk iştahı artınca daralır.
- **Sonsuz tahvilin süresi** (1 + r)/r: %10'da **11 yıl**.
- **Süre açığı** (aktif-pasif yönetimi): varlık süresi yükümlülükten uzunsa faiz artışı zarar yazdırır.

::: formul Örnek: tahvil fiyatı
Nominal 1.000 TL, yıllık %11 kupon, 7 yıl, piyasa faizi %10 → fiyat ≈ **1.048,68 TL** (primli, çünkü kupon piyasa faizinden yüksek). Cari verim = 110 / 1.048,68 = **%10,49**.
:::

- **Bono:** vadesi bir yıldan kısa, kupon ödemez, iskontolu satılır: P = nominal / (1 + r × n/365).

::: tuzak
Kuponlu tahvilde süre her zaman vadeden **kısadır**. Yüksek kuponlu tahvil faiz değişimine **daha az** duyarlıdır. Konveksite pozitif olduğu için süreyle tahmin edilen fiyat, gerçek fiyatın **altında** kalır.
:::

## 8. Portföy performans ölçümü

| Ölçüt | Formül | Risk ölçüsü / not |
|---|---|---|
| **Sharpe** | (rp − rf) / σp | Toplam risk; tek fonlu yatırımcı için |
| **Treynor** | (rp − rf) / βp | Sistematik risk; iyi çeşitlendirilmiş portföy |
| **Jensen alfası** | rp − [rf + βp(rm − rf)] | Seçim yeteneği |
| **M²** | Sharpe × σm + rf | Sonuç yüzde getiri; piyasa riskine normalize |
| **Sortino** | (rp − hedef) / aşağı yönlü sapma | Yalnız aşağı yönlü risk |
| **Bilgi oranı** | Aktif getiri / izleme hatası | Benchmarka göre performans |
| **Değerlendirme oranı (Treynor-Black)** | α / σ(ε) | Birim spesifik risk başına alfa |

::: formul Örnek: Sharpe mi Treynor mi
Fon A: getiri %18, σ %20, β 1,2. Fon B: getiri %15, σ %12, β 0,8. rf %6.
Sharpe A = 12/20 = **0,60**, B = 9/12 = **0,75** → toplam riske göre B iyi.
Treynor A = 12/1,2 = **10**, B = 9/0,8 = **11,25** → sistematik riske göre de B iyi.
Jensen (rm %14): A = 18 − (6 + 1,2 × 8) = **+%2,4**; B = 15 − (6 + 0,8 × 8) = **+%2,6**.
:::

- **Brinson (BHB) analizi** aktif getiriyi **varlık dağılımı**, **menkul kıymet seçimi** ve etkileşim etkisine ayırır.
- Endeksi geçmek tek başına başarı değildir; betası 1'den büyük fon yükselen piyasada zaten endeksi geçer. Doğru ölçü alfadır.

## 9. Sık çıkan kısa hesaplar

Aşağıdaki kalıplar sınavda farklı rakamlarla tekrar tekrar gelir. Çözüm yolunu bir kez kurmak yeterlidir.

1. **Basit mi bileşik mi:** 10.000 TL, %8, 2 yıl → basit **11.600 TL**, bileşik **11.664 TL**. Fark faizin faizidir (64 TL).
2. **Efektif faiz karşılaştırması:** yıllık %24 aylık bileşik → (1,02)^12 − 1 = **%26,82**; aynı oran üç aylık bileşikte (1,06)^4 − 1 = **%26,25**. Bileşik sıklığı arttıkça efektif faiz artar.
3. **Sürekli bileşikle gelecek değer:** 10.000 TL, %15, 3 yıl → 10.000 × e^0,45 = **15.683 TL**.
4. **Reel getiri:** nominal %30, enflasyon %20 → 1,30/1,20 − 1 = **%8,33** (yaklaşık çıkarma %10 verir, sınavda kesin formül istenir).
5. **Yıllıklandırma:** 90 günlük bono %3,25 (360 gün) → (1,0325)^4 − 1 = **%13,65**. 18 aylık %21 → (1,21)^(12/18) − 1 = **%13,55**.
6. **Portföy getirisi:** %60 A (%10), %40 B (%15) → **%12**. Portföy betası aynı mantıkla: 0,6 × 0,8 + 0,4 × 1,3 = **1,0**.
7. **Gerekli getiri ve karar:** rf %10, piyasa primi %6, β 1,5 → **%19**. Hissenin beklenen getirisi (P1 + D1 − P0)/P0 bundan yüksekse hisse ucuzdur.
8. **Senaryolardan beta:** piyasa %5'ten %15'e çıkınca hisse %2'den %20'ye çıkıyorsa β = 18/10 = **1,8**.
9. **Süre ile fiyat değişimi:** düzeltilmiş süre 6, faiz 50 baz puan artarsa fiyat ≈ −6 × 0,005 = **−%3**.
10. **Sürdürülebilir büyüme:** ÖSK %25, dağıtım oranı %60 → g = 0,25 × 0,40 = **%10**.
11. **Kaldıraçlı portföy riski:** σ %20 olan portföye özkaynağın %30'u kadar borçla girilirse risk 1,3 × 20 = **%26** olur.
12. **Fayda ile seçim:** A = 4 iken getiri/risk çiftleri %16/%30 ve %21/%35 → U = 0,16 − 2 × 0,09 = −0,02 ve 0,21 − 2 × 0,1225 = −0,035 → **birincisi** seçilir.

## 10. Son gün tablosu

| Konu | Formül veya kural |
|---|---|
| EYO | (1 + r/m)^m − 1; sürekli: e^r − 1 |
| Anüite BD | A × [1 − (1 + r)^−n]/r; dönem başı × (1 + r) |
| Perpetüite | A/r; büyüyen A1/(r − g) |
| Geometrik ortalama | [(1 + R1)…(1 + Rn)]^(1/n) − 1 |
| Reel getiri | (1 + nominal)/(1 + enflasyon) − 1 |
| Fayda | U = E(r) − ½Aσ² |
| İki varlık varyansı | w1²σ1² + w2²σ2² + 2w1w2ρσ1σ2 |
| Beta | Cov/σm² |
| FVFM | rf + β(rm − rf) |
| Gordon | D1/(r − g), r > g |
| Sürdürülebilir büyüme | ÖSK × tutma oranı |
| AOSM | Ağırlıklı kÖS + kB(1 − t) |
| Düzeltilmiş süre | Macaulay/(1 + r); ΔP/P ≈ −Dmod × Δi |
| Sharpe / Treynor | ÷ σ / ÷ β |
| RSI | 14 gün; 70 tepe, 30 dip |
| MACD | EMA12 − EMA26; sinyal EMA9 |
| Elliot | 5 itki + 3 düzeltme; 3. dalga en kısa olamaz |
