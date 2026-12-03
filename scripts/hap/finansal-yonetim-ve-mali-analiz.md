---
ders: Finansal Yönetim ve Mali Analiz
lisans: SPF Düzey 3 ve Türev Araçlar
---
## Bu ders nasıl sorulur

Bu dersin soruları ağırlıkla **hesap** sorusudur ve neredeyse hepsi birkaç kalıptan çıkar: **başabaş ve kaldıraç dereceleri**, **AOSM**, **NBD ve İVO**, **ek finansman ihtiyacı**, **ticari kredi maliyeti**, **ekonomik sipariş miktarı** ve **oran analizi** (cari oran, devir hızları, Du Pont). Teori tarafında **Modigliani-Miller**, dengeleme ve finansman hiyerarşisi teorileri ile leasing ve faktoring ayrımları sorulur.

::: ezber Derse girmeden önce kafada olması gerekenler
- Finansal yönetimin amacı **pay sahiplerinin servetini (hisse değerini) maksimize etmek**; kâr maksimizasyonu değil
- Başabaş miktarı = **sabit gider / (fiyat − birim değişken gider)**
- **Toplam kaldıraç = faaliyet kaldıracı × finansal kaldıraç**
- AOSM'de **yalnızca borç maliyeti (1 − T)** ile çarpılır
- NBD > 0, İVO > sermaye maliyeti, kârlılık endeksi > 1 → kabul
:::

## 1. Genel esaslar

- **Üç temel karar:** yatırım (varlıkların bileşimi), finansman (kaynakların bileşimi), kâr dağıtımı. Dönen varlık kararları işletme sermayesi yönetimi, duran varlık kararları **sermaye bütçelemesidir**.
- **Amaç:** şirket değerinin, dolayısıyla pay sahiplerinin servetinin maksimizasyonu. Kâr maksimizasyonu zaman değerini, riski ve kârın kalitesini dikkate almadığı için yetersizdir.
- **Temsil (vekâlet) sorunu:** yöneticilerle pay sahipleri (ve pay sahipleriyle alacaklılar) arasındaki çıkar çatışması. Maliyetleri: izleme, bağlama (bonding) ve kalan kayıp. Çözümler: performansa dayalı ücret, pay opsiyonu, bağımsız denetim, devralınma tehdidi.
- Finansal yönetimin kapsamı: finansal analiz, finansal planlama, işletme sermayesi yönetimi, duran varlık yatırımları, finansman ve kâr dağıtımı kararları.

## 2. Finansal planlama

### Nakit bütçesi

- En fazla **1 yıllık** dönem için hazırlanır; temeli **satış tahminidir**. Nakit girişleri (peşin satış, alacak tahsilatı) ve çıkışları (cari faaliyetler, borç ödemeleri, yatırım, kâr payı) aylara dağıtılır.
- **Minimum kasa** emniyet nakdidir, genelde satışların %1'i civarı. Kasa bunun altına düşerse **kısa vadeli borçlanma** ihtiyacı doğar.
- Kredili satış örneği: satışların %10'u peşin, %60'ı bir ay sonra, %30'u iki ay sonra tahsil ediliyorsa Nisan tahsilatı = Nisan × 0,10 + Mart × 0,60 + Şubat × 0,30.

### Proforma tablolar

- **Alacaklar** = kredili satış × AOTS / 360; **stoklar** stok devir hızından; **ticari borçlar** kendiliğinden oluşan kaynaktır.
- Proforma bilançoda aktif pasiften büyük çıkarsa fark **fon ihtiyacıdır** ve kısa vadeli banka borcu olarak yazılır.

::: formul Satışların yüzdesi yöntemi ve ek finansman ihtiyacı
**EFİ = (A/S − L/S) × ΔS − yeni satış × net kâr marjı × (1 − dağıtım oranı)**
Örnek: satış 450'den 600 milyon TL'ye; aktif/satış %70,5, kendiliğinden kaynak/satış %18 → 0,525 × 150 = 78,75 milyon. Net kâr marjı %8, dağıtım oranı varsa oto-finansman 600 × 0,08 × (1 − d) düşülür.
:::

## 3. Başabaş analizi ve kaldıraçlar

::: formul Başabaş
- **Başabaş miktarı Q = TSM / (F − d)**. TSM 3.000.000, F 100, d 70 → katkı payı 30 → **100.000 birim**
- **Başabaş tutarı = TSM / (1 − d/F)**
- **Hedef kâr için miktar = (TSM + hedef kâr) / (F − d)**
- Çok ürünlü: satış paylarıyla tartılı değişken gider oranı bulunur; başabaş = TSM / (1 − tartılı oran)
:::

::: formul Kaldıraç dereceleri
- **Faaliyet kaldıracı (FKD)** = %ΔFVÖK / %ΔSatış = **Q(F − d) / [Q(F − d) − TSM]** = 1 + sabit gider/FVÖK
- **Finansal kaldıraç (FiKD)** = %ΔHBK / %ΔFVÖK = **FVÖK / (FVÖK − faiz)**
- **Toplam kaldıraç (TKD) = FKD × FiKD** = Q(F − d) / [Q(F − d) − TSM − faiz]
- Örnek: satış 14 milyon, değişken 7, sabit 3, faiz 2 → katkı 7, FVÖK 4, vergi öncesi kâr 2 → **FKD 1,75, FiKD 2, TKD 3,5**; başabaş satış 3/(1 − 0,5) = **6 milyon TL**
:::

- Sabit gider yoksa FKD = 1, borç yoksa FiKD = 1.
- Satış başabaşa yaklaştıkça FVÖK küçülür, **FKD büyür** (risk artar).
- **Kaldıraç etkisi:** ÖSK = AK + (B/Ö) × (AK − faiz). Aktif kârlılığı borç faizinden yüksekse borç ÖSK'yı **artırır** (olumlu kaldıraç), düşükse azaltır.
- **Finansal başabaş noktası:** borçlu ve borçsuz finansmanda HBK'nın eşitlendiği FVÖK düzeyi. Örnek: borçsuz 1.000 hisse, borçlu 500 hisse + 500 TL faiz → (FVÖK − 500)/500 = FVÖK/1.000 → **FVÖK = 1.000 TL**. Bu noktanın üstünde borçlanma avantajlıdır.

## 4. Sermaye maliyeti

| Kaynak | Maliyet |
|---|---|
| Banka kredisi | Faiz oranı × (1 − T) |
| Tahvil | Vadeye kadar getiri × (1 − T) |
| Özsermaye (FVFM) | **ks = Rf + β × (Rm − Rf)** |
| Özsermaye (Gordon) | **ks = D1 / P0 + g** |
| İmtiyazlı pay | **kp = Dp / Pp** (vergi düzeltmesi yok) |
| **AOSM** | **wd × kd × (1 − T) + ws × ks** |

::: formul Örnekler
- %12 kuponlu 4 yıllık tahvil 104 TL'den ihraç → kd **%10,72**; vergi %20 → **%8,58**
- β 1,5, Rf %8, piyasa risk primi %6 → ks **%17**
- D0 0,50 TL, g %2, P0 4 TL → D1 = 0,51 → ks = 0,51/4 + 0,02 = **%14,75**
- Borç %40 (vergi öncesi %12, vergi %20), özsermaye %60 (%22) → AOSM = 0,4 × 9,6 + 0,6 × 22 = **%17**
:::

::: tuzak
Sık hatalar: özsermaye veya imtiyazlı pay maliyetine (1 − T) uygulamak; FVFM'de piyasa getirisini risk primi yerine kullanmak (risk primi = Rm − Rf); Gordon'da D0'ı büyütmeden kullanmak. Ağırlıklar **piyasa değerleriyle** (veya hedef yapıyla) hesaplanır, defter değeriyle değil.
:::

## 5. Sermaye yapısı teorileri

- **Faaliyet riski** satışların ve faaliyet kârının dalgalanması; **finansal risk** borç kullanımından doğan ek risk.

| Teori | Vergi | Sonuç |
|---|---|---|
| Geleneksel görüş | — | Optimal sermaye yapısı vardır; ılımlı borç AOSM'yi düşürür |
| **MM vergisiz (1958)** | Yok | **VL = VU**; değer ve AOSM sermaye yapısından **bağımsız** |
| **MM vergili (1963)** | Var | **VL = VU + T × D**; borç arttıkça değer artar, teoride **%100 borç** |
| **Dengeleme (trade-off)** | Var | Vergi kalkanı ile **finansal sıkıntı maliyeti** dengelenir; optimal yapı vardır |
| **Finansman hiyerarşisi (pecking order)** | — | Optimal oran yok; sıra: **iç kaynak → borç → hisse** |

- MM II. önerme: **kE = k + (D/E) × (k − kD)**; ucuz borç arttıkça özsermaye maliyeti yükselir, AOSM sabit kalır (vergisizde).
- Vergi kalkanının bugünkü değeri = **T × D**. Örnek: VU 100 milyon, faiz 2,5 milyon, kD %10 → D = 25 milyon, T %20 → **VL = 105 milyon TL**.
- Uygulamada %100 borç görülmemesinin nedenleri: kişisel vergiler, **finansal sıkıntı (iflas) maliyetleri**, temsil maliyetleri.
- Pecking order **asimetrik bilgiye** dayanır: hisse ihracı piyasaya "hisse pahalı" sinyali verir; geleceği parlak şirket borçla finanse eder.

## 6. İşletme sermayesi yönetimi

- **Brüt işletme sermayesi** = dönen varlıklar; **net işletme sermayesi** = dönen varlıklar − kısa vadeli borçlar.
- Likidite ile kârlılık arasında **ters yönlü** ilişki vardır: dönen varlık payı arttıkça risk ve kârlılık azalır.
- **Nakit dönüşüm süresi** = stok süresi + alacak tahsil süresi − borç ödeme süresi.

::: formul Ticari kredi maliyeti
**Maliyet = [1 + i/(100 − i)]^(365/(net vade − iskonto süresi)) − 1**
- 1/10 net 30 → **%20,13**
- **2/10 net 30 → %44,58** (iskontoyu kaçırmak çok pahalıdır)
- 3/10 net 60 → %24,90
:::

- **Alacak yönetimi:** satış koşulları, kredi standartları ve tahsilat politikası. Kredi koşullarını gevşetmek satışları artırır ama alacak yatırımını, şüpheli alacakları ve tahsilat giderini de artırır. AOTS = alacaklar × 360 / kredili satışlar.

::: formul Ekonomik sipariş miktarı
- **ESM = √(2 × S × Cp / Ch)** (S yıllık talep, Cp sipariş başına maliyet, Ch birim elde tutma gideri)
- S 3.000, Cp 1.000, Ch 10 → **775 adet**
- Toplam maliyet = (Q/2) × Ch + (S/Q) × Cp; ESM'de iki maliyet **eşittir**
- **Sipariş noktası** = günlük kullanım × tedarik süresi (+ emniyet stoku). Günlük 10, tedarik 5 gün → **50 birim**
:::

## 7. Sermaye bütçelemesi

| Yöntem | Ölçü | Kabul |
|---|---|---|
| Ortalama kârlılık oranı | Ortalama net kâr / ortalama yatırım | Hedef orandan yüksek |
| Geri ödeme süresi | Yatırımın nakit girişleriyle geri dönme süresi | Hedef süreden kısa |
| İskonto edilmiş geri ödeme | Aynısı, bugünkü değerlerle | Hedef süreden kısa |
| **NBD** | Σ NA/(1 + k)^t − I | **> 0** |
| **İVO** | NBD'yi sıfır yapan oran | **> sermaye maliyeti** |
| **Kârlılık endeksi** | BD(girişler) / I | **> 1** |
| **YENBD** | NBD / anüite faktörü | Farklı ömürlü projelerde yüksek olan |

- Nakit akışı kuralları: **nakit akışı** esas alınır, kâr değil; **artımsal** akışlar alınır; **batık maliyet** dikkate alınmaz; **fırsat maliyeti** dahil edilir; amortisman nakit çıkışı değildir ama **vergi kalkanı** (amortisman × t) yaratır; işletme sermayesi yatırımı başta çıkış, sonda giriş olarak yazılır.
- **Geri ödeme örneği:** 1.000 TL yatırım; 400, 500, 600 TL girişler → ilk iki yılda 900 TL, kalan 100 TL üçüncü yılın 1/6'sı → **2 1/6 yıl**. Zayıflığı: paranın zaman değerini ve geri ödemeden sonraki nakitleri dikkate almaz.
- **Ortalama yatırım** = (ilk yatırım + hurda değer)/2 + işletme sermayesi.
- **İVO interpolasyonu:** İVO = düşük oran + [pozitif NBD / (pozitif NBD − negatif NBD)] × oran farkı.

::: tuzak
NBD ve İVO **kabul-red kararında** her zaman aynı sonucu verir; **sıralamada** çelişebilir. Nedenleri: **yeniden yatırım varsayımı** (NBD sermaye maliyetinden, İVO İVO'dan yeniden yatırım varsayar), **proje büyüklüğü** ve **nakit akışı zamanlaması**. Çelişkide **NBD** tercih edilir. Nakit akışının işaret değiştirmesi **birden fazla İVO** doğurabilir.
:::

- **Risk altında karar:** riske göre ayarlanmış iskonto oranı, kesinlik eşdeğeri, duyarlılık analizi, senaryo analizi, simülasyon, karar ağacı.

## 8. Birleşme ve devralma

- **Birleşme:** iki şirket hukuken tek tüzel kişilikte birleşir. **Devralma (satın alma):** bir şirket diğerini varlık ve borçlarıyla bünyesine alır.
- Türler: **yatay** (aynı sektör, rakipler), **dikey** (tedarik zincirinde ileri veya geri), **kongenerik** (ilişkili alanlar), **konglomera** (ilgisiz alanlar, çeşitlendirme).
- En önemli motivasyon **sinerji ("2 + 2 = 5")**: gelir artışı, maliyet tasarrufu (ölçek ekonomisi), vergi avantajı, finansman kolaylığı.

::: formul Prim ve sinerji (Örnek)
Alıcı ABC: PD 15 milyon, 1,25 milyon hisse (12 TL). Hedef XYZ: PD 10 milyon, 1 milyon hisse (10 TL). Sinerji 5 milyon TL. ABC hisse başına 12 TL öder.
- **Prim** = 12 − 10 = 2 milyon TL (hedef hissedarlarının kazancı)
- **Nakit ödemede alıcının kazancı** = sinerji − prim = **3 milyon TL**
- Hedefe ödenebilecek azami ek fiyat = sinerji / hedefin hisse sayısı
:::

- **Birleşme oranı** = devralanın özvarlığı / toplam özvarlık; **pay değişim oranı** devrolanın 1 payının devralanda kaç paya dönüştüğünü gösterir.

## 9. Finansal analiz ve oranlar

**Oran grupları:** likidite, finansal yapı (kaldıraç), devir hızları, kârlılık, büyüme, piyasa değeri.

| Oran | Formül | Yorum |
|---|---|---|
| **Cari oran** | Dönen varlıklar / KVB | En yaygın likidite ölçüsü |
| **Asit-test** | (Dönen varlıklar − stoklar) / KVB | Stoklar en az likit varlık |
| Nakit oranı | (Hazır değerler + menkul kıymetler) / KVB | En katı ölçü |
| Borç oranı | Toplam borç / toplam aktif | Kaldıraç |
| Borç / özsermaye | Toplam borç / özsermaye | 1 TL özsermayeye düşen borç |
| Faiz karşılama | FVÖK / faiz giderleri | Faiz ödeme gücü |
| **Alacak devir hızı** | Kredili satışlar / ortalama alacaklar | 365 / AOTS |
| **Stok devir hızı** | **SMM** / ortalama stok | Satış değil SMM kullanılır |
| Aktif devir hızı | Net satışlar / toplam aktif | Varlık kullanım etkinliği |

::: tuzak
**Cari oran 1'in üstündeyken** kısa vadeli borçla dönen varlık alınırsa (pay ve payda aynı tutarda artar) cari oran **düşer**; nakitle kısa vadeli borç ödenirse **yükselir**. Oran 1'in altındayken etkiler tersine döner. Örnek: DV 700.000, KVB 200.000 (oran 3,5); kısa vadeli krediyle **duran varlık** alınırsa oran 2'ye inene kadar alınabilecek tutar: 700.000 / (200.000 + X) = 2 → **X = 150.000 TL**.
:::

### Kârlılık ve Du Pont

- **Aktif kârlılığı** = FVÖK / toplam aktif = FVÖK marjı × aktif devir hızı.
- **Özsermaye kârlılığı** = net kâr / özsermaye.
- **Du Pont: ÖSK = net kâr marjı × aktif devir hızı × (toplam aktif / özsermaye)**. Son çarpan **özsermaye çarpanıdır** ve kaldıracı gösterir.
- **Reel büyüme** = (1 + nominal büyüme) / (1 + enflasyon) − 1.
- Piyasa oranları: **F/K** = fiyat / HBK; **PD/DD** = piyasa değeri / özsermaye; temettü verimi = HBT / fiyat.

### Diğer analiz yöntemleri

- **Dikey analiz:** bilançoda toplam aktif = 100, gelir tablosunda net satışlar = 100; kalemlerin payı incelenir.
- **Yatay (karşılaştırmalı) analiz:** kalemlerin yıllar arası değişimi.
- **Trend analizi:** baz yıl = 100 kabul edilerek seri endekslenir.
- **Nakit akım analizi:** faaliyet, yatırım ve finansman nakit akışları. Faaliyetlerden yaratılan nakit / faiz oranı 1'in altındaysa faiz ödeme gücü zayıftır.
- **Makyaj (window dressing):** dönem sonunda cari oranı iyi göstermek için borç ödeyip ertesi gün yeniden borçlanmak, satışları öne çekmek, gider aktifleştirmek gibi uygulamalar.

## 10. Leasing, faktoring, forfaiting

- **Leasing (finansal kiralama):** 6361 sayılı Kanun. Kira süresi genellikle varlığın ekonomik ömrünün **%80'inden az olamaz**. Taraflar kiralayan, kiracı, satıcı.

| Leasing türü | Özellik |
|---|---|
| **Finansal (sermaye) leasing** | Mülkiyet vade sonunda kiracıya geçebilir; bakım kiracıda; iptal edilemez |
| **Faaliyet (operasyonel) leasing** | Kısa süreli, iptal edilebilir; bakım ve risk kiralayanda |
| Sat ve geri kirala | Şirket varlığını satar, kiralayarak kullanmaya devam eder |
| Kaldıraçlı leasing | Kiralayan yatırımın %20–40'ını özkaynakla, kalanını borçla finanse eder |

- **Faktoring:** fatura ile belgelenen ticari alacakların faktoring şirketine devri. Fonksiyonları: **finansman** (alacağın genelde **%80**'ine kadar ön ödeme), tahsilat, risk üstlenme, muhasebe hizmeti. **Rücu edilebilir** faktoringde tahsil edilemeyen alacak satıcıya döner; **rücu edilemezde** risk faktördedir.
- **Forfaiting:** orta-uzun vadeli (**3 ay – 10 yıl**) ihracat alacaklarının **rücu edilmeksizin** satılması; genelde banka avalli veya garantili senetlere dayanır. Taraflar: ihracatçı, ithalatçı, garantör banka, forfaiter.

## 11. Sık çıkan kısa hesaplar

1. **Başabaş, fiyat değişince:** F 1.000, d 600, sabit 1.500.000 → başabaş **3.750** birim. Değişken gider 800'e çıkarsa başabaş **7.500** birime yükselir. Aynı talep (5.000) ve aynı kârla (500.000) devam etmek için fiyat: 500.000 = 5.000 × (F − 800) − 1.500.000 → **F = 1.200 TL**.
2. **Hedef kâr:** aynı örnekte 500.000 TL kâr için gereken satış (500.000 + 1.500.000) / 400 = **5.000** birim.
3. **FKD yorumu:** FKD 5 ise satıştaki %10 artış faaliyet kârını **%50** artırır; satıştaki %10 düşüş %50 düşürür.
4. **FiKD:** FVÖK 1.000, faiz 500 → FiKD **2**; FVÖK %10 artarsa HBK %20 artar.
5. **Tiyatro örneği:** sabit gider 1.520.000, bilet 10 TL, değişken 5 TL → başabaş **304.000** seyirci; yılda 350.000 seyircide FKD = 1.750.000 / 230.000 ≈ **7,61**.
6. **Tahvilin maliyeti fiyattan:** nominalin üstünde (primli) satılan tahvilin maliyeti kupon oranının **altında**, iskontolu satılanın **üstündedir**.
7. **Alacak tutarı:** "net 30" ile satıp 30 gün gecikmeyle tahsil eden şirkette AOTS = 60 gün; kredili satış 1.200.000 TL → alacak = 1.200.000 × 60 / 360 = **200.000 TL**.
8. **Stok elde kalma süresi:** satış ve brüt kâr marjı verilmişse önce SMM = satış × (1 − brüt marj) bulunur; süre = ortalama stok / (SMM / 360).
9. **NBD ve KE:** 1.000 TL yatırım, girişler 400, 400, 300, 200, k %10 → NBD **56 TL**, KE **1,056**; %12'de NBD 16,7 TL; İVO yaklaşık **%12,9**.
10. **Amortismanın vergi kalkanı:** yıllık amortisman 40.000 TL, vergi %20 → nakit katkısı **8.000 TL**.
11. **Eski makinenin defter değeri:** maliyet 480.000, yıllık amortisman 40.000, 2 yıl sonra → **400.000 TL**. Satış bedeli defter değerinden yüksekse fark vergilendirilir.
12. **Kaldıraç etkisi:** aktif kârlılığı %15, borç faizi %10, B/Ö = 1 → ÖSK = 15 + 1 × (15 − 10) = **%20**. Aktif kârlılığı %5 olsaydı ÖSK **%0** olurdu.

## 12. Son gün tablosu

| Konu | Formül veya kural |
|---|---|
| Başabaş miktarı | TSM / (F − d) |
| Başabaş tutarı | TSM / (1 − d/F) |
| FKD | Katkı / FVÖK = 1 + TSM/FVÖK |
| FiKD | FVÖK / (FVÖK − faiz) |
| TKD | FKD × FiKD |
| Kaldıraç etkisi | ÖSK = AK + (B/Ö)(AK − faiz) |
| AOSM | wd·kd(1 − T) + ws·ks |
| Gordon ile ks | D1/P0 + g |
| İmtiyazlı pay | Dp/Pp |
| MM vergili | VL = VU + T·D |
| Ek finansman ihtiyacı | (A/S − L/S)ΔS − S1·m·(1 − d) |
| Ticari kredi (2/10 net 30) | %44,58 |
| ESM | √(2SCp/Ch) |
| Nakit dönüşüm süresi | Stok süresi + tahsil süresi − ödeme süresi |
| Kabul kuralları | NBD > 0, İVO > k, KE > 1 |
| Çelişkide tercih | NBD |
| Du Pont | Marj × devir × özsermaye çarpanı |
| Stok devir hızı | SMM / ortalama stok |
| Leasing süresi | Ekonomik ömrün en az %80'i |
| Forfaiting vadesi | 3 ay – 10 yıl, rücusuz |
