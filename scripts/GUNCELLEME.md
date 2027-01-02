# ibrahimethemafacan.com — veri güncelleme el kitabı

Bu dosya, planlı görevlerde (yeni oturumlarda) siteyi güncelleyecek olan Claude içindir.
Depo: `ibrahimethemafacan-lab/ibrahimethemafacan-site`, dal `main`, yerel kopya `/home/claude/ibrahimethemafacan-site`
(yoksa `gh repo clone ibrahimethemafacan-lab/ibrahimethemafacan-site /home/claude/ibrahimethemafacan-site`). Her işe `git pull` ile başla.

## Genel kurallar
- Kullanıcıya Türkçe yaz; işin sonunda SendUserMessage ile kısa özet gönder (ne değişti, hangi tarih, sorun varsa ne).
- Commit: `git -c user.name=Claude -c user.email=noreply@anthropic.com commit -m "..."`; mesajın sonuna oturumun
  attribution satırları (Co-Authored-By ve Claude-Session) eklenir. Push: `git push origin main`.
  Push sonrası `R=$(git ls-remote origin refs/heads/main | cut -f1) && git update-ref refs/remotes/origin/main $R`.
- Tarihçe asla yeniden yazılmaz (force push yok).
- Yayın kontrolü: `gh run list -R ibrahimethemafacan-lab/ibrahimethemafacan-site --limit 2` → "pages build and deployment" success.
- Her değişen sayfa için Playwright testi: pageerror yok, 390 px genişlikte `document.documentElement.scrollWidth` ≤ 390.
  Yerel sunucu: `npx -y http-server -p 8766 -s . -c-1 &`; kapatırken `pkill -f` KULLANMA (kabuğu öldürür);
  `for p in $(ps -eo pid,args | awk '/http-server -p 8766/{print $1}'); do kill $p; done`.
- Arama motoru işaretlemesi: `python3 scripts/seo.py` her sayfanın <head>'ine canonical, açıklama ve yapısal veri (JSON-LD) bloğunu yazar, `sitemap.xml` ve `robots.txt` üretir. Sayfa üreten betikler (gundem.py, fonlar_build.py, cfa/build.py, cfa/mock.py) sonunda kendisi çağırır; elle yeni sayfa eklendiğinde ya da bir sayfanın başlığı/açıklaması değiştiğinde ayrıca çalıştır. Yalnızca bu betiğin çıktısını içeren commit'lerin mesajı `SEO:` ile başlamalı (site haritasındaki tarihler bu commit'leri saymaz).
- `style.css` değişirse tüm html'lerde `style.css?v=` sürümünü artır. `index.html` değişince `python3 scripts/gundem.py` çalıştır (gündem bloğunu ve gundem/index.html'i yeniden üretir).
- Veri kaynağı araçları: Matriks MCP `historicalData` (günlük kapanış), Fintables MCP `veri_sorgula` (fonlar, BTC), TCMB EVDS MCP `get_series_data`.
  EVDS "Too Many Requests" verirse 90 sn bekle, tek tek dene.

## 1. Haftalık piyasa güncellemesi (cumartesi 09:10, cuma kapanışıyla; cuma akşamı çalıştırma: ABD 00:00 TSİ'de kapanır) — `scripts/piyasa_guncelle.py`
Günceller: `araclar/getiriler.html` (2026 satırları, dipnotlar, tarihler, OG sürümü), `img/og-getiriler.png`,
ana sayfa yarış kartı, `araclar/makro.html` Dünya sekmesi (DN_, US10, notlar). Ay değişimini kendisi yapar.
Dünya sekmesinde Bitcoin ve Ethereum da var: kapanis.json içinde `BTC` ve `ETH` (dolar; Matriks `BTC_USDT_BIN`, `ETH_USDT_BIN`) zorunlu.
1. Kapanışları çek (Matriks `historicalData`, interval daily, rawBars true, o günün tarihi):
   GLDGR, XAGTRY, USDTRY, XU100, XU030, NDX, SPX500, DJIC, DAX, UKX, PX1, NIKX, KOSPI, SHCOMP, XAUUSD, XAGUSD, BRENT, DXY,
   USTBOND10Y, EURUSD, GBPUSD, USDJPY, USDKRW, USDCNY (USDCNY günlük bazen boş → son dolu günü al).
   **BIST getiri endeksleri:** `XU100_GETIRI` ve `XU030_GETIRI` = ForInvest `historicalData` codes ["XU100_CFNNTLTL","XU030_CFNNTLTL"], period 1440, o günün kapanışı. ForInvest bağlı değilse verme: betik son değeri fiyat endeksiyle taşır (temettü eksik kalır), özette belirt.
   Getiriler sayfasındaki temettü dahil BIST satırları bunlarla hesaplanır (2 Ocak 2027'den beri; eski temettü çarpanı kaldırıldı). Yıl devrinde bu ikisinin de tabanı (`y0`) yenilenir.
   BTC: Fintables `SELECT zaman_utc,kapanis FROM mumlar_gunluk_gh WHERE kod='BTCUSDT' AND zaman_utc>=TIMESTAMP '<tarih-3gün>' ORDER BY zaman_utc`;
   İstanbul günü D'nin kapanışı = zaman_utc (D-1) 21:00 satırı.
   52 hafta zirvesi grafiği (`"zirve"` anahtarı): Matriks `foreignMarkets` marketType=snapshot, symbols 10'ar
   [EIDO,EWY,ARGT,TUR,EWZ,ECH,EWT,EMXC,EPHE,EZA] ve [EEM,EPU,FXI,KSA,QAT,EWM,THD] → her kod için `[price, yearHigh]`
   (lastUpdate cuma gününün ABD kapanışı olmalı; cumartesi çalıştırılırsa snapshot zaten cuma kapanışıdır).
   Mısır: `historicalData` symbol WIEGY, interval weekly, startDate 1 yıl önce → `"FTSE Mısır": [summary.lastPrice, summary.highestPrice]`.
2. `scripts/data/piyasa_bazlar.json` içindeki `mevduat_ytd`'yi gerekirse yenile (bkz. §3), TÜFE değiştiyse `tufe_ratio` ve `tufe_ay` (bkz. §4).
3. JSON yaz (örnek üstbilgide, dosyadaki docstring) ve `python3 scripts/piyasa_guncelle.py kapanis.json` çalıştır.
   Cuma günü ABD/Avrupa borsaları tatilse (BIST açıkken): o piyasalar için son işlem gününün kapanışını kullan, JSON'a `"abd_tarih": "<son ABD işlem günü>"`
   (zirve grafiği etiketi) ve `"tatil_notu": "<tek cümle: hangi piyasalar kapalıydı, hangi günün kapanışı kullanıldı>"` ekle; betik notu Dünya sekmesine
   yazar ve bir sonraki çalıştırmada kendisi siler. Matriks FX/emtia (USDTRY dahil) tatil günü bar üretmeyebilir; USDTRY için ForInvest `historicalData` ("USDTRY", period 1440) günlük barı kullan.
   Çıktıdaki ytd değerlerini sağduyuyla kontrol et (bir haftada %20'den fazla sıçrama varsa veri hatasıdır).
4. OG görselini `img/og-getiriler.png` olarak Read ile aç, bak. Test, commit ("Verileri <tarih> kapanışına güncelle"), push.

## 2. Fonlar — artık otomatik
Ayrı Fonlar sayfası kaldırıldı (araclar/fonlar.html yalnızca yönlendirme). Fon verisi Makro sayfasının "Fonlar" sekmesinde; `scripts/vap_yatirimci.py` MKK VAP'tan çeker, `.github/workflows/vap-yatirimci.yml` her gün çalıştırır. Elle yapılacak bir şey yok.

## 3. Mevduat faizi (getiriler "TL mevduat" satırı)
Yöntem (sayfanın dipnotu): 3 aya kadar vadeli TL mevduat her vade sonunda yenilenir; faiz, vade başındaki haftanın TCMB ağırlıklı
ortalama akım faizidir (EVDS `TP.TRY.MT02`, grup `bie_mt100h`, haftalık cuma). `piyasa_bazlar.json` → `getiriler.mevduat`
{vade_basi, faiz, baz_carpan}; §1 betiği her çalıştırmada ytd'yi kendisi hesaplar, elle bir şey gerekmez.
Yalnızca vade yenilenince (yılın ilk cuması, Nisan/Temmuz/Ekim'in ilk cuması: 2027 için 1 Ocak tatil → ilk veri haftası) kapanış JSON'una
`"mevduat_vade": {"vade_basi": "YYYY-MM-DD", "faiz": <o haftanın TP.TRY.MT02 değeri>}` eklenir; betik baz çarpanı taşır.
Yıl başında ayrıca c25 tabanları ve 2026* satırları 2027'ye devredilir (elle, ocak başında; kullanıcıyla birlikte).

## 4. TÜFE (her ayın 3'ü, TÜİK 10:00)
- Aylık TÜFE % → `piyasa_bazlar.json`: `tufe_ratio *= (1 + aylık/100)`, `tufe_ay = "<Ay> 2026"`; sonra §1 betiği (son kapanışlarla) çalıştırılır.
- `araclar/makro.html` → `D.para` son satırı: `tf` = yıllık TÜFE (%), `rf` = reel politika faizi ≈ ((1+pf/100)/(1+tf/100)−1)×100; KPI ve notlardaki ay adları.
- Gündeme kısa haber eklenmez (kullanıcı isterse ekler).

## 5. TCMB haftalık (perşembe 14:30) — otomatik: `.github/workflows/tcmb-haftalik.yml` → `scripts/tcmb_guncelle.py`
GitHub Actions 14:50 ve 15:40'ta çalışır; yeni hafta geldiyse makro.html'i günceller ve kendi commit'iyle yayınlar.
Planlı Claude görevi (perşembe 15:50) şunları yapar:
1. `git pull`; `git log -3` ile botun commit'i var mı bak. Yoksa `python3 scripts/tcmb_guncelle.py` ile (EVDS MCP değil, API anahtarı GitHub'da; bu oturumda
   anahtar yoksa) EVDS MCP'den serileri çekip aynı mantıkla elle güncelle (seriler: TP.MKNETHAR.M7/M8/M20 akım, M1/M2 stok; TP.AB.TOPLAM/C1/C2 rezerv; TP.HPBITABLO1.18 M3).
2. Net rezerv ve swap hariç net rezerv EVDS'de yok. Bloomberg HT / AA Finans haberinden ("TCMB rezervleri" haberi, perşembe 14:30 sonrası) al:
   `D.nres.n = [yeni, önceki]`, `D.nres.s = [yeni, önceki]`, `D.nres.nd`'yi sil (ya da `d` ile eşitle). Kaynağı kullanıcıya bildir.
3. Test, commit, push, özet mesajı.
4. `veriler/tcmb-haftalik.json` ("Son açıklanan hafta" başlığı ve yıl içi grafikler) yalnız iş akışıyla yenilenir. Bot o gün çalışmadıysa ya da makro.html elle güncellendiyse iş akışını elle tetikle: `gh api -X POST repos/ibrahimethemafacan-lab/ibrahimethemafacan-site/actions/workflows/tcmb-haftalik.yml/dispatches -f ref=main`, bitince dosyanın son satırının yeni hafta olduğunu doğrula.
Aynı iş akışı `scripts/enflasyon_json.py` ile `veriler/enflasyon.json`'u da yeniler (Enflasyon sekmesi): TÜFE, 12 ay sonrası beklentiler (pk, rs, hh) ve
`bek` = anketler TÜFE'den önce yayımlandığında son anket ayı ({"a":"YYYY-AA",pk,rs,hh}; betik üretir, sayfa KPI ve grafikte son nokta olarak gösterir; o ayın TÜFE'si gelince betik değerleri `ay` satırına taşır ve `bek`'i kaldırır; TÜFE günü dosya elle düzenlenirse aynısını yap). `bht` = Bloomberg HT enflasyon anketinin aylık TÜFE medyan beklentisi ({"YYYY-AA": %}); elle girilir, betik korur. Her ayın 3'ündeki TÜFE
görevi açıklanan ayın değerini Bloomberg HT'nin "<Ay> ayı enflasyon anketi" haberinden ("…kurumun medyan beklentisi … aylık yüzde X") ekler.
"Aylık enflasyon: beklenen ve gerçekleşen" grafiği bunu kullanır; TÜFE'si açıklanmamış bir ayın değeri girilirse kesikli çerçeveli sütun olarak görünür.

## 6. Fon Tarama — `scripts/fontar_build.py` (cuma; veri çekimi ayrı bir alt ajanla)
**DURDURULDU (17 Kasım 2026):** Borsa İstanbul fon verisi paylaşımının dağıtım lisansına tabi olduğunu bildirdi. Sayfa "yakında" yer tutucusu; ana sayfa ve Araçlar kartları "yakında". Lisans alınana kadar bu bölümü ÇALIŞTIRMA, `scripts/data/fontar_funds.json` depoda tutulmaz. Aşağıdaki adımlar yeniden açılış için saklanıyor.
1. Alt ajana Fintables sorgularını yaptır; çıktı `scripts/data/fontar_funds.json` (yapı: `{"asof","fields_note","rows":[{kod,ad,t,s,rs,uc,n,s1,s2,dd,p0,d0,p1,d1,py,m1,m3,sz,inv,fy,f3,al:{hs,yhs,kamu,ozelb,kkira,okira,kath,mev,km,pp,fonp,gsyf,gyf,vint,dgr}}]}`).
   Evren: `fonlar` tablosunda `((fon_tipi='mutual' AND tefasa_acik) OR fon_tipi IN ('pension','exchange'))`.
   Pencereler (İstanbul günü D için mumlar_gunluk_gh'de zaman_utc = (D-1) 21:00): 1 yıl: `zaman_utc >= '<D-1yıl -1gün> 21:00'`; p1: `<= '<D-1> 21:00'`;
   py: `< '2025-12-31 21:00'` son kayıt (= 31 Aralık 2025 kapanışı, zaman_utc 2025-12-30 21:00); m1: `<= '<D-1ay -1gün> 21:00'`; m3: `<= '<D-3ay -1gün> 21:00'`.
   `gunluk_fon_degerleri`: sz/inv son 10 günün son kaydı; fy 2026-01-01..D; f3 D-3ay..D. Varlık dağılımı: `gunluk_fon_varlik_sinifi_dagilimlari` son 15 günün son tarihi;
   pivot: hs=HS; yhs=YHS; kamu=DT,HB,KBA,KİBD,YBKB; ozelb=OST,FB,VDM,ÖSDB,YBOSB; kkira=KKSTL,KKSD,KKSYD; okira=OSKS,ÖKSYD; kath=KHTL,KHD,KHAU; mev=VMTL,VMD,VMAU;
   km=KM,KMBYF,KMKBA,KMKKS; pp=TR,TPP,BPP,R; fonp=YYF,BYF,YBYF; gsyf=GSYKB,GSYY; gyf=GYKB,GYY; vint=VİNT; dgr=D,BTAS,BTAA,GAS.
   Kısıtlar: yanıt ≤300 satır (fon_kodu aralıklarına böl), yasak: stddev_samp, ln, string_agg, CASE, ARRAY_AGG, FILTER, LEFT, SUBSTRING, SUBSTR, window frame.
   n/s1/s2: günlük getiri sayısı, toplamı, kareler toplamı (LAG ile); dd: pencere içi tepe noktasından en büyük düşüş.
   İpucu: Fintables yanıtı ~55K karakteri aşınca diske kaydedilir ve bağlama girmez; `unvan` gibi dolgu sütunlarıyla yanıtı büyütüp dosyadan ayrıştırmak en ucuz yol (üst sınır ~125K karakter; 3 dolgu sütunu güvenli). Harf aralığı için `(fon_kodu < 'B')::int` türü boolean sütunlar kullan (SUBSTRING yasak).
2. `scripts/fontar_build.py` içinde `ASOF = '<gün Ay 2026>'`, r1y koşulundaki `d0 <= '<D-1yıl +11gün>'`, "1 ay ve 3 ay getirileri sırasıyla <gün Ay> ve <gün Ay>'tan" metni; sonra çalıştır.

## 7. Konut sayfası (`araclar/konut.html`) — ayın 19'u ve 27'si kontrol
Kaynaklar ve EVDS grupları: KFE `bie_kfe` (aylık, ay sonuna doğru), yeni/ikinci el `bie_ykfe`/`bie_yokfend`, birim fiyat `bie_birimfiyat` ve kira `bie_bk` (üç aylık),
ticari gayrimenkul `bie_tgfe` (üç aylık), satışlar `bie_akonutsat1..4` (TÜİK, ayın 15-20'si), inşaat `bie_inyprh2`/`bie_inypkl2` (üç aylık).
`list_datagroups(20 veya 50, keywords)` ile "Bitiş" tarihine bak; sayfadaki son dönemden yeniyse veriyi çekip sayfadaki ilgili diziyi ve açıklama metinlerini güncelle
(sayfa yapısı: üst lede, `<h2 class="gh">` bölümleri, Kaynak notunda dönem cümleleri). Yeni veri yoksa dokunma, kısa "yeni veri yok" mesajı yeterli.
Her kontrolde "Bitiş" değişmemiş olsa da şunlara bak: (a) il tablosu (`D.il`): TCMB son çeyreğin m² fiyat (`TP.BIRIMFIYAT.*`) ve kiralarını (`TP.BK.*`) aylık yayınla birlikte revize ediyor;
(b) konut kredisi stoku (`D.kredi`: v milyar TL, y yıllık %): `TP.HPBITABLO6.3` son haftası, bir yıl önceki aynı haftaya göre; (c) "Aynı dönemde enflasyon" cümlesi: TP.TUKFIY2025.GENEL son ay / 10.285467 (Aralık 2017) − 1.
"Yeni kiralar" bölümü (`D.ykke`): Yeni Kiracı Kira Endeksi `bie_ykke` (aylık, KFE ile aynı gün; TP.YKKE.TR, TR10 İstanbul, TR51 Ankara, TR31 İzmir). Yeni ay gelince: `ay`, `tr`, `ist`, `enf` dizilerine
yeni ayı ekle, en eskisini düş (25 ay kalsın; yıllık % = endeks / 12 ay önceki − 1, 1 ondalık; `enf` = veriler/enflasyon.json `y`); `il` satırlarında m aylık, y yıllık, r reel = (1+y)/(1+enflasyon)−1 (endeksten, yuvarlamadan);
son 12 ayı EVDS'den yeniden çekip revizyonları işle; `#t-ykke` başlığındaki ay adını ve üst açıklamadaki "Fiyat ve yeni kira endeksleri <Ay>" ifadesini değiştir. O ayın TÜFE'si henüz yoksa bekle.
"Aylık konut satışı" grafiği (`D.aysat`): TÜİK satışlarıyla aynı gün (ayın 15-20'si) güncellenir. `ay`, `t` toplam, `ip` ipotekli, `il` ilk el, `ik` ikinci el = TP.AKONUTSAT1/2/3/4.KTRTOPLAM (Türkiye, adet).
Yeni ayı ekle, en eskisini düş (25 ay kalsın: 13'ü gösterilir, 12'si yıllık değişim için); her ay il+ik=t olmalı ve 2026 aylarının toplamı `D.sat` son satırıyla tutmalı.

## 8. Gündem kısa haberi
`gundem/akis.json` en başa `{"tarih","tur":"kisa","etiket","metin"(HTML), "ek"(isteğe bağlı HTML)}` ekle, `python3 scripts/gundem.py`, commit.
Kullanıcının metnini aynen koy; yalnızca yazım hatası düzelt.

## Makro: kart harcamaları ve işlem adedi (`araclar/makro.html`, `var KK`, `var KA`, `var KD`) — otomatik
`.github/workflows/kart-haftalik.yml` perşembe 15:17 ve cuma 10:17 çalışır: `scripts/kart_cek.py` EVDS'den
`bie_kkhartut` (tutar, `scripts/data/kart_haftalik.json`), `bie_kkislade` (işlem adedi, `scripts/data/kart_adet.json`)
ve TÜFE'yi (`scripts/data/tufe.json`) çeker; `scripts/kart_build.py` üç değişkeni üretir. Elle iş yok.
Elle çalıştırmak gerekirse: `EVDS_KEY=... python3 scripts/kart_cek.py && python3 scripts/kart_build.py`.
KK: son 4 hafta / 52 hafta önceki 4 hafta, nominal. KA: son 12 tam ay, haftalık tutar yedi güne eşit dağıtılıp takvim ayına toplanır,
yıllık TÜFE ile arındırılır. KD: işlem adedi (son 4 hafta ve yılbaşından), ortalama sepet (tutar / adet) ve sektör başına 4 haftalık seri.

## Makro: aylık seriler (`araclar/makro.html`, `var D`) — elle; ayın 15'i ve son haftası kontrol
Otomatik betik bunlara dokunmaz. EVDS'de "Bitiş" tarihi sayfadaki son aydan yeniyse güncelle; pencere uzunluğunu koru (baştan bir ay düş).
- `D.cari` — `TP.ODANA6.Q01` (milyon $ → milyar $, 2 hane). `m`: son 12 ay (geçmiş aylar revize olur, hepsini yeniden yaz), `r12`: 12 ay toplamı, `y` 2026* satırı: yılbaşından toplam.
  Metinler: "(2026: Ocak–<Ay>)" ve "(Ocak–<Ay>)", kaynak notunda "krediler ve cari denge <Ay>".
- `D.guven` — tüketici `TP.TG2.Y01`, reel kesim (mevsimsellikten arındırılmış) `TP.GY1.N2.MA`; `m` son 13 ay, `y` 2026* = yıl içi ortalama. KPI metni "Tüketici güveni, <Ay> 2026".
- `D.pka` — Piyasa Katılımcıları Anketi `TP.PKAUO.` S01.D.U (ye), S01.E.U (t12), S01.I.U (ny), S04.H.U (pfye), S04.D.U (pf12), S05.B.U (usdye), S05.C.U (usd12); son 13 ay.
  Metinler: pka-not "<Ay> 2026 anketinde" ve "<Ay>'da/de", KPI "…, <Ay> anketi".
- Kredi — `TP.KREHACBS.A1` (bin TL): `D.para` 2026* satırında `kr` = yıllık % değişim, `krv` = trilyon TL; `D.kryoy` = aynı yüzde. Metin: "banka kredileri <Ay> sonuna kadar".
- TÜFE — `D.para` 2026* `tf` = son yıllık TÜFE (scripts/data/tufe.json'dan), `rf` = ((1+pf/100)/(1+tf/100)−1)×100; metin "2026 reel faizi <Ay> itibarıyla".
- Altın ETF akımları — `var ETF=[…]` aylık milyar $ (World Gold Council, Goldhub "Gold ETF Flows: <ay>", ayın ilk haftası); metinler "toplam altın varlığı <Ay> sonunda <ton> ton", "Ocak–<Ay> toplamı".
- Paylaşım görseli `scripts/og/makro.html` (enflasyon beklentisi, tüketici güveni, cari denge) → render → `img/`; sayfadaki `og-makro.png?v=` sürümünü artır.

## Muhteşem Yedili (`araclar/nasdaq.html`, `var D`) — cumartesi, piyasa güncellemesiyle birlikte
Matriks `historicalData` barSource=nbbo, günlük: NVDA, AAPL, MSFT, GOOGL, AMZN, META, TSLA, QQQ için önceki güncelleme günü ve yeni günün kapanışı.
Her seride 2026* değeri: usd = (1+eski usd)×(yeni/eski kapanış)−1; tl = (1+usd)×(USDTRY/42,9557)−1; cu ve ct = (1+2025 kümülatifi)×(1+usd ya da tl)−1.
"Muhteşem Yedili (eşit ağırlık)" = yedi hissenin usd ve tl ortalaması. Sayfadaki tarih metinleri, `scripts/og/nasdaq.html` değerleri, görsel ve `og-nasdaq.png?v=`.
ABD borsası cuma tatilse (BIST açıkken): hisse fiyatları son ABD işlem gününün kapanışı, kur cumanın kapanışıdır; sayfadaki tarih yine cuma yazılır ve iki açıklama
metnine "ABD borsaları <gün>'de kapalıydı; hisse fiyatları <önceki gün> kapanışıdır" parantezi eklenir (25 Aralık 2026 örneği). Bir sonraki güncellemede bu parantez
silinir ve "önceki güncelleme günü" olarak parantezdeki ABD işlem günü alınır. Rakamlar değişmediyse (yalnızca kur %0,1'den az oynadıysa) görsel yeniden üretilmez.

## Geri alımlar ve ortak alımları (her gün 10:00 ve 20:00) — `scripts/geri_alim_ekle.py`
Sayfa: `hisseler/geri-alimlar.html`, veri: `hisseler/geri-alim.json`. Sayfanın amacı pay fiyatını destekleyen hamleleri göstermek:
şirketin kendi geri alımı ve şirketin ortak ya da yöneticilerinin alımı. Tek ölçü: pay adedi / bugünkü ödenmiş sermaye.

**Adımlar**
1. `git pull`. `python3 -c "import json;print(json.load(open('hisseler/geri-alim.json'))['asof'])"` ile son güncelleme gününü gör.
   Son güncellemeden bu yana geçen bütün günleri tara (hafta sonu ve kaçan çalıştırmalar dahil; emin değilsen son 4 günü tara, betik tekrarları atar).
2. Bildirimleri Fintables MCP `dokumanlarda_ara` ile listele (ToolSearch ile şemayı yükle). Filtre:
   `dokuman_tipi = "kap_haberi" AND kap_bildirim_konu IN ["Payların Geri Alınmasına İlişkin Bildirim", "Pay Alım Satım Bildirimi", "Geri Alınan Payların Elden Çıkarılması"] AND yayinlanma_tarihi_utc >= "<son tarama, UTC>"`,
   `sirala="yayinlanma_tarihi_utc:asc"`, `sayfa_basi=50`, bütün sayfalar. İçerik için `dokuman_chunk_yukle(ids=[...])` (bir çağrıda en çok 8-10).
   Bildirim "açıklama ekte yer almaktadır" diyorsa PDF ekini ForMind MCP `news` ile oku (mode general, source KAP, tags [kod], o gün; hasAttachment=true olanın ref'i ile mode attachment-download).
3. **Genel açıklama başlığını da tara.** Bazı şirketler ortak alımını "Özel Durum Açıklaması (Genel)" başlığıyla duyurur
   (DOFRB, GLRMK, MOGAN, PAHOL, PSGYO, MOPAS, CEMAS böyle yaptı). Aynı tarih filtresiyle `kap_bildirim_konu = "Özel Durum Açıklaması (Genel)"` ve şu sorguları ayrı ayrı çalıştır:
   `"Pay Alım Bildirimi"`, `"satın aldığını"`, `"alış işlemi"`, `"pay alımı"`, `"alım işlemi"`, `"satın almıştır"`. Pay alımı olanları oku.
   **Dikkat (24 Aralık 2026):** Fintables 22 Aralık 2026'dan beri şirket bildirimlerinde bu konuyu `"Özel Durum Açıklaması"` olarak kaydediyor
   ("(Genel)" eki yok; eski ad yalnızca fon bildirimlerinde kaldı). Filtreyi `kap_bildirim_konu IN ["Özel Durum Açıklaması", "Özel Durum Açıklaması (Genel)"]`
   diye yaz; sorgular hiç sonuç vermiyorsa konu adını sorgusuz bir listeyle doğrula (BORSK'un 22-23 Aralık alımları bu yüzden bir gün geç eklendi).
4. Karşı kontrol: Matriks MCP `newsAndEvents` ile `includeStockTrading` (son günler) ve `includeShareBuyback` (start/end; çıktı büyükse dosyaya düşer, Python ile oku).
   Fintables'ta görmediğin bir işlem Matriks'te varsa KAP bildirimini bulup doğrula.
5. Bulduklarını bir JSON listesine yaz (biçim betiğin başında) ve çalıştır:
   `python3 scripts/geri_alim_ekle.py /tmp/yeni.json --asof <bugün>`. Betik aynı kaydı ikinci kez eklemez, neyi atladığını yazar.
   Yeni bir hisse için "sermaye yok" derse Fintables `SELECT odenmis_sermaye FROM hisse_senetleri WHERE hisse_senedi_kodu='KOD'` ile bulup `scripts/data/geri-alim/sermaye.json` dosyasına ekle.
   **Fiyat grafiği verisi (her çalıştırmada, yeni bildirim olmasa da):** açılan satırdaki grafik `hisseler/geri-alim-fiyat.json`
   dosyasındaki günlük kapanışlarla çizilir. `python3 scripts/geri_alim_fiyat.py --sorgu` çalıştır; yazdığı `/tmp/gaf_N.sql`
   dosyalarının her birini Fintables `veri_sorgula` ile çalıştır (sorgu metnini aynen ver). Sonuçlar büyük olduğu için araç
   bunları dosyaya kaydeder; o dosyaların hepsini birlikte `python3 scripts/geri_alim_fiyat.py --yukle <dosya1> <dosya2> ...`
   ile yükle. Seri her seferinde 1 Eylül'den baştan kurulur (yeni hisse ve bedelsiz düzeltmesi kendiliğinden gelir).
   Sonra `geri-alimlar.html` içindeki `geri-alim-fiyat.json?v=` sürümünü artır. Fintables çalışmazsa bu adımı atla, özetinde belirt.
   Kontrol: yeni eklenen bir alımın fiyatı o günkü kapanıştan %30'dan fazla sapıyorsa kaydı tekrar incele.
6. `hisseler/geri-alimlar.html` içinde `geri-alim.json?v=` sürümünü artır (örn. tarih + harf). Playwright ile sayfayı aç: pageerror yok, 390 px'te taşma yok.
7. Commit + push. Sonunda SendUserMessage ile özet: kaç bildirim tarandı, hangi hisseye ne eklendi, emin olunmayanlar.

**Ne eklenir**
- `geri`: geri alım bildirimindeki tablonun yeni satırları. Her işlem günü için günün toplam adedi ve ağırlıklı ortalama fiyatı tek kayıt
  (aynı günde birden çok fiyat satırı varsa toplayıp ağırlıklı ortalamasını al). `d` işlem tarihidir, bildirim tarihi değil.
  Bildirim programın bütün geçmişini tekrar listeler; yalnızca tabloda olmayan günleri ver. Şirketin beyan ettiği toplam adet ile tablodaki toplamı karşılaştır.
  **Tabloda olan bir günün adedi KAP bildirimiyle tutmuyorsa kullanıcıya sormadan KAP'a göre düzelt** (kullanıcı onayı, 17 Aralık 2026; OZGYO 07.12 örneği:
  796.113 → 500.000). Düzeltme: `hisseler/geri-alim.json` içinde o hissenin `b` kaydındaki `x` satırında adet ve fiyatı (x[1], x[2], x[3]) KAP'taki günlük toplam ve
  ağırlıklı ortalamayla değiştir, sonra `scripts/geri_alim_ekle.py` içindeki `hesap_b(rec, sermaye)` ile özetleri yeniden hesapla. Yalnızca günlük satırlar düzeltilir;
  tarihi belli olmayan aylık satırlardaki ("2026-04" gibi) farklar düzeltilmez, özet mesajında sorulur. Yapılan her düzeltmeyi (eski → yeni) özet mesajında yaz.
  Bağlı ortaklığın ana şirket payını geri alım programı kapsamında alması da `geri` sayılır (KLRHO örneği).
- `ortak`: şirketin ortağı, yöneticisi, ana ortağı ya da grup şirketinin ALIMI. `kisi` gerçek alıcıdır; bildirimi şirket ortağı adına yaptıysa alıcı ortaktır, şirket değil.
  Fiyatı bildirimdeki gibi ver ("5,95-5,99" ya da ağırlıklı ortalama varsa onu).
- Ortak satışı (net gösterim): tabloda alımı olan bir ortak ya da yönetici satış yaptıysa `{"tip":"ortak","yon":"satis",...}` kaydıyla ekle; betik alımından düşer, sayfada kırmızı satır olur.
  Aracı kurumun resen yaptığı satışlar da satıştır (RUZYE, Ekim 2026). Bildirim aynı gün hem alım hem satım içeriyorsa ikisini ayrı kayıt ver (Matriks o günü yalnızca net olarak verir; KAP ekinden brüt rakamları oku).
  Devir sayılan işlemin satış ayağı eklenmez.
- `elden`: "Geri Alınan Payların Elden Çıkarılması" bildirimindeki satışlar; `kz` şirketin beyan ettiği kazanç (+) ya da kayıp (−), `u` KAP bağlantısı.
  Satış geri alım bildiriminin içinde de duyurulabilir (MAGEN örneği).

**Ne eklenmez**
- Yabancı bankalar (Bank of America, Goldman Sachs, Morgan Stanley vb.), portföy yönetim şirketleri, emeklilik şirketleri, fon yöneticileri (betik adından tanıyıp atar).
- Fonların pay sahipliği oran bildirimleri (i-SPK.15.2, %3-%5 eşiği): işlem değil, durum bildirimi.
- Ortaklar arası devirler: aynı gün aynı fiyattan bir ortağın sattığını öbürünün alması (BINHO örneği). Şirketin geri alınmış payını aynı gün ortağına satması da böyle (FRIGO, 3 Eylül 2026): ekleme, özet mesajında belirt.
- Tabloda alımı OLMAYAN kişilerin satışları, fiyatı olmayan alım bildirimleri, program açılış/kapanış duyuruları (işlem içermez).
- Rüçhan hakkı alımları (Şekerbank vakfı, 30 Ekim 2026: 0,91 TL'den 7 milyon rüçhan): hisse alımı değildir.
- Ekte "virman" ya da "devir" yazan alımlar (BİM, 19 Ekim 2026: Naspak'ın aile içinden devraldığı 4 milyon pay). Büyük ve tek fiyatlı ortak alımında eki mutlaka oku.
- Kardemir: bildirim üç kodla (KRDMA, KRDMB, KRDMD) gelir; payın hangi gruptan olduğunu bildirimden oku ve o koda yaz. Fiyatsız gelen Matriks kaydı atlanmasın, eki oku.
- Grup içi devirler: AYCES (Yaşar Holding'in grup şirketlerine satışı), CELHA (Aslan Lena'nın ortaklarına virmanı), KRPLS (Korozo Ambalaj'ın bağlı ortaklığına virmanı; satış da yazılmaz).
- Kişi adıyla gelen fon bildirimi: MAVI (Gökhan Muhtaranlar imzası, alıcı Macar HOLD fonları).
- **Adet yerine TL tutarı**: veri akışı bazı bildirimlerde işlem bedelini adet sanıyor (BLUME, TKFEN, KMPUR, BEGYO örnekleri). Adedi ekteki tablonun "net nominal" sütunundan al; adet o günkü işlem hacmini aşıyorsa kesin yanlıştır.
- **Düzeltme ve tekrar bildirimleri**: ekte "Düzeltme mi? EVET" yazıyorsa eski kaydı sil (BALSU 29 Eylül, GENIL 30 Ekim, OZKGY 29 Eylül). Önceki günleri de listeleyen bildirimde yalnız yeni günü ekle (SSAAT).
- Emin olmadığın kayıt: ekleme, özet mesajında kullanıcıya sor.

**Sermaye artırımı**
Tablodaki bir hisse bedelsiz ya da bedelli yaptıysa (Fintables `hisse_senedi_sermaye_artirimlari`, son güncellemeden sonraki tarihler; `scripts/data/geri-alim/olaylar.json` işlenmişleri tutar):
`python3 scripts/geri_alim_ekle.py --olay KOD <tarih> --bedelsiz <oran>` (bedelli için ayrıca `--fiyat-katsayisi <ForMind corporateActions AdjustmentRatio>`),
sonra `sermaye.json` içinde o hissenin sermayesini yeni değere çek. Betik o tarihten önceki işlemlerin adedini çoğaltır, fiyatını düşürür.
Tahsisli artırım ve birleşmede yalnızca `sermaye.json` güncellenir (o hissede bir kayıt eklenince oran yeniden hesaplanır).
Bekleyenler: GRTHO (%950 bedelsiz), ARMGD (%1.510 bedelsiz).

**Bilinen sınırlar**: Ortak alımlarında fiyat aralığının ortası kullanılır. Eski kayıtlar Matriks'in yapılandırılmış akışından geldi; KAP ile tek tek karşılaştırılmadı.

- Bildirimi yapan şirket ile payı alınan şirket farklı olabilir: Sarkuysan'ın (SARKY) bildirdiği alımlar Demisaş (DMSAS) paylarıdır, DMSAS'a ortak alımı olarak yazılır. Kayıt eklemeden önce işlem fiyatını hissenin o günkü fiyatıyla karşılaştır; çok uzaksa bildirimde hangi şirketin payının alındığına bak.

## Gündem takvimi (haftalık)
- `gundem/takvim.json`: önümüzdeki gelişmeler (veri açıklamaları, toplantılar, önemli tarihler). Tarihi geçen kayıtlar listeden (Önümüzde) düşer ama takvimde gri noktayla kalır; dosyadan SİLİNMEZ.
- Kabine toplantıları: Cumhurbaşkanlığı Kabinesi toplantıları ÖNERMEDEN doğrudan eklenir (kullanıcı istedi). Tarih genelde birkaç gün önce
  haberlerde duyurulur; baslik "Kabine toplantısı" (yılın son/ilk ise belirt), etiket "Türkiye", onemli true, saat yazma (resmi saat yoksa),
  not: haberlerdeki ana gündem maddeleri tek cümlede ve "Toplantı sonrası Erdoğan'ın açıklaması bekleniyor".
- Geçmiş kayıtların sonucu: tarihi geçen her kayda (liste:false olanlar dahil, çok günlü etkinlikte aynı cümle) `"sonuc"` alanı eklenir: ne olduğunu anlatan TEK kısa cümle (~15–25 kelime), rakamla ve beklentiyle kıyasla. Örnekler:
  "Beklendiği gibi 25 baz puan artırıldı; mevduat faizi %2,75 oldu." · "ÜFE aylık %0,1 düştü (beklenti −%0,2), yıllık artış %5,7 oldu."
  Kaynak: haber siteleri (WebSearch), merkez bankası açıklamaları; TCMB haftalık için makro sayfasındaki rakamlar. Takvimde güne dokununca başlığın altında görünür.
- Kaynak: Matriks ve ForInvest ekonomik takvimleri (TR + ABD, yüksek önem). En az 4–6 hafta ilerisi dolu tutulur.
- Geride kalan gelişmeler `gundem/akis.json` içinde `tur: kisa` kayıtlarıdır; her birinde tek satırlık `baslik` zorunlu.
- Değişiklikten sonra: `python3 scripts/gundem.py`

Yatırımcı konferansları: etiketi "Konferans" olan kayıtlar elle eklenir (kaynak: TÜYİD etkinlik takvimi,
https://www.tuyid.org/tr/etkinlik.php?tur=organizasyon&id=32). Haftalık görev bunlara dokunmaz. Çok günlü
etkinlikte ilk gün listede görünür, diğer günler `"liste": false` ile yalnızca takvimde işaretlenir.

Takvime önce öner, sonra ekle: Olağan veri takvimi (enflasyon, faiz kararları, işsizlik vb.) ve borsa tatilleri
dışındaki her şey (yatırımcı konferansları, zirveler, liderler görüşmeleri, endeks değişiklikleri, mevzuat
tarihleri gibi) takvime doğrudan EKLENMEZ. Önce kullanıcıya tarih, başlık ve kaynakla önerilir; onay verirse
eklenip yayına alınır. Haftalık görev de böyle bir gelişme bulursa eklemez, özet mesajında "Önerilenler"
başlığıyla sıralar.

## Şirket kârları sekmesi (MKK Kâr ve Ciro Endeksi)

Makro sayfasının "Şirket kârları" sekmesi `veriler/mkk-endeks.json` dosyasını okur. `scripts/vap_endeks.py` MKK VAP'taki
"KAP Nominal Endeks" ve "KAP Ciro Endeks" panolarından çeker; `.github/workflows/vap-endeks.yml` pazartesi ve perşembe
çalıştırır. MKK yeni çeyreği yayımlayınca dosya kendiliğinden güncellenir.

Elle yapılacak tek şey: yeni çeyrek geldiğinde (`donem` listesinin son elemanı `bist` içinde yoksa) BIST 100 Getiri
Endeksi'nin o çeyreğin son işlem günü kapanışını `bist` alanına eklemek. ForInvest kodu `XU100_CFNNTLTL`
(historicalData, period "m"; mart/haziran/eylül/aralık mumunun kapanışı). Örnek: `"2026/4": 22166.66`.
Eklenmezse grafikte BIST çizgisi son çeyrekte eksik kalır, sayfa bozulmaz.

Sayfadaki bütün rakamlar reeldir: nominal endeks çeyrek sonu TÜFE'ye bölünür (`tufe` alanı; betik yeni çeyreği
`veriler/enflasyon.json`daki aylık değişimlerle kendisi zincirler, elle iş yok). Nominal değerler yalnızca alt satırda
karşılaştırma için verilir. Okuma uyarısı sayfada durmalı: 2023 yıl sonundan itibaren TMS 29 uygulanır, MKK geçmişi
yeniden hesaplamaz ve TÜFE'ye bölmek öncesi ile sonrası arasındaki ölçüm farkını gidermez. Çerçeve Tankut Taner Çelik'in yazısından alınmıştır (sayfada atıf var).

Merkez bankası faiz kararları: FED, TCMB, Avrupa Merkez Bankası (ECB), İngiltere Merkez Bankası (BoE) ve Japonya
Merkez Bankası (BoJ) faiz kararı günleri takvimde mutlaka bulunur (etiket: FED "ABD", TCMB "Türkiye", diğerleri
"Dünya"; hepsi `"onemli": true`). `not` alanına mevcut faiz ve beklenti yazılır: "Politika faizi: %4,00 · Beklenti:
25 baz puan artışla %4,25". Beklenti toplantıdan önceki hafta WebSearch ile güncel haberlerden (AA, Bloomberg HT,
Reuters anketi, piyasa fiyatlaması) alınır; ekonomistlerle piyasa ayrışıyorsa ikisi de yazılır. Beklenti henüz
oluşmadıysa yalnızca mevcut faiz yazılır, toplantı haftasında not güncellenir. BoJ sabit saatte açıklamaz; saat yazılmaz.
Bu kayıtlar olağan takvim sayılır, öneri beklemeden eklenir.

## Bekçi (prompt'suz denetim) — `scripts/bekci.py`, `.github/workflows/bekci.yml`
Günde üç kez (10:10, 16:20, 21:40) çalışır: veri dosyalarının son tarihini beklenen tarihle karşılaştırır, `veriler/durum.json` yazar
(sayfa: `/yonetim/`, noindex), GitHub işiyle güncellenen veri eskidiyse o işi yeniden tetikler (TCMB haftalık, MKK yatırımcı),
sorun varsa `bekci` etiketli kayıt (issue) açar, düzelince kapatır. Yeni bir veri/sayfa eklenince `KONTROLLER` listesine bir işlev ekle.
Deneme: `python3 scripts/bekci.py --yerel --simdi "2027-01-08 09:00"`. Tatiller gündem takvimindeki "Borsa İstanbul kapalı" maddelerinden okunur.

## Krediler sekmesi (`araclar/makro.html#krediler`) — otomatik
Veri: `veriler/krediler.json` (son 130 hafta; faizler TP.KTF10/11/12/17, takip oranı = takipteki/(canlı+takipteki), TP.HPBITABLO6.*).
`scripts/krediler_json.py` TCMB haftalık iş akışının içinde her perşembe çalışır; Bekçi izler. Elle yapılacak bir şey yok.

## Şirketler ve Sektörler (hisseler/sektorler/)

Bölüm: `index.html` (ana sayfa), `makro/`, `cimento/`, `gida/`, `elektrik/`, `bankacilik/`, `otomotiv/`, `havayolu/`, `sigorta/`, `gyo/`. Sayfalar elle düzenlenir; üretici betik yoktur. Şirket kartları ilgili sektör sayfasında `<article class="sk" id="s-KOD">` olarak durur.

**İçerik kuralları**
- Hedef fiyat, öneri, tahmin, çarpan ve değerleme yok. Aracı kurum adı ve raporu anılmaz. Şirketin kendi hedefi ancak "şirketin hedefi" diye yazılır.
- Rakam birincil kaynaktan alınır (kurumun ya da derneğin sitesi, KAP, EVDS); basın yalnız sağlama içindir. Teyit edilemeyen rakam yazılmaz, eskisi dönemiyle birlikte kalır. "Teyit bekliyor" gibi etiket konmaz.
- Kaynak satırında yalnız kurum adı bulunur. Cümleler sade Türkçe ve kendi cümlemizdir.
- Depo herkese açıktır: ham not, rapor metni, kaynak defteri eklenmez.

**Bir göstergeyi güncellerken**
1. Panodaki kartı (`<div class="card">`): dönem, değer, yön etiketi, açıklama. Mini grafik (`<svg>` polyline) varsa en eski noktayı at, yenisini ekle, noktaları yeniden ölçekle.
2. Aynı rakam sayfada başka nerede geçiyorsa (pano özeti, "Küresel resim", şirket kartlarındaki "neyi izlemeli" maddeleri, makro sayfası) `grep` ile bul ve hepsini birlikte değiştir. Özet cümlesinin yönü hâlâ doğru mu oku.
3. Sayfadaki ilk "Son güncelleme" tarihini, ana sayfada o sektör kutusundaki tarihi değiştir. Sayfanın "Son değişenler" listesine ve ana sayfadaki `ul.dgs` listesine en üste tek cümle ekle; ana sayfada en fazla 8 satır kalsın.
4. Sağlama: yeni değer öncekinden olağandışı sapıyorsa ikinci kaynağa bak; açıklanamıyorsa yazma. Aylık değer ile yılbaşından bugüne değeri karıştırma, dönem adını yaz.

**Bitiş:** `python3 scripts/seo.py`; Playwright ile 390 ve 1100 pikselde değişen sayfalar ve ana sayfa (sayfa hatası yok, yatay taşma yok, `#s-KOD` kartı ve `details` açılıyor, `#ara` çalışıyor); commit, push, yayın kontrolü.
