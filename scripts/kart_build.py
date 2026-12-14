#!/usr/bin/env python3
"""Makro sayfasındaki kart harcamaları verisini üretir (var KK ve var KA).

Girdi: scripts/data/kart_haftalik.json (EVDS bie_kkhartut, cuma tarihli haftalık, bin TL; dates + KT1..KT51)
       scripts/data/kart_adet.json (EVDS bie_kkislade, işlem adedi; dates + KA1..KA51) → `var KD=...;`
       İkisini ve TÜFE'yi scripts/kart_cek.py EVDS'den çeker.
       scripts/data/tufe.json (TP.TUKFIY2025.GENEL, "YYYY-AA": endeks)
Çıktı: araclar/makro.html içindeki `var KK=...;` (son 4 hafta ve yıl başından beri yıllık değişim; reel 4 haftalık ortalama seri) ve
       `var KA=...;` (son 12 tam ay, aylık reel yıllık değişim) satırları.
Aylık tahmin: haftalık tutar o haftanın yedi gününe eşit dağıtılır, takvim ayına göre toplanır.
"""
import json, re, datetime as D, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
H = json.load(open(R + '/scripts/data/kart_haftalik.json'))
TU = json.load(open(R + '/scripts/data/tufe.json'))
AY = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]
N = {2: "Araba kiralama", 3: "Araç satış, servis, yedek parça", 4: "Akaryakıt", 5: "Çeşitli gıda", 6: "Doğrudan pazarlama",
     7: "Eğitim, kırtasiye", 8: "Elektronik, bilgisayar", 9: "Giyim ve aksesuar", 10: "Havayolları", 11: "Hizmet sektörleri",
     12: "Konaklama", 13: "Kulüp, dernek", 14: "İçkili yerler", 15: "Kuyumcular", 16: "Market ve AVM", 17: "Mobilya, dekorasyon",
     18: "Müteahhit işleri", 19: "Sağlık, kozmetik", 20: "Seyahat, taşımacılık", 21: "Sigorta", 22: "Telekomünikasyon",
     23: "Yapı malzemeleri", 24: "Yemek", 25: "Kamu, vergi ödemeleri", 26: "Bireysel emeklilik", 49: "Diğer"}
dates = [D.date.fromisoformat(d) for d in H['dates']]
tr = lambda d: f"{d.day} {AY[d.month - 1]} {d.year}"
tr2 = lambda a, b: (f"{a.day} {AY[a.month - 1]}" + (f" {a.year}" if a.year != b.year else "") + f"–{tr(b)}")

# --- KK: iki görünüm, ikisi de geçen yıla göre
#   yy: son 4 hafta / geçen yılın aynı 4 haftası      y: yıl başından beri / geçen yılın aynı haftaları
# Çekirdek toplam = Toplam − kamu/vergi ödemeleri (KT25) − bireysel emeklilik (KT26) − kuyumcular (KT15)
assert (dates[-1] - dates[-53]).days == 364
HARIC = (25, 26, 15)
def seri(k):
    if k == 'c': return [a - sum(H['KT%d' % j][i] for j in HARIC) for i, a in enumerate(H['KT1'])]
    return H['KT%d' % k]
def top(k, n, kay=52):   # son n hafta ve kay hafta önceki n hafta, milyar TL
    v = seri(k)
    return sum(v[-n:]) / 1e6, sum(v[-n - kay:len(v) - kay]) / 1e6
def son4(k): return top(k, 4)
def satirlar(n, kay):
    r = [[N[k], round(top(k, n, kay)[0], 2), round(top(k, n, kay)[1], 2), ""] for k in N]
    r.append(["Toplam", round(top(1, n, kay)[0], 2), round(top(1, n, kay)[1], 2), "t"])
    r.append(["Vergi, BES, kuyum hariç toplam", round(top('c', n, kay)[0], 2), round(top('c', n, kay)[1], 2), "c"])
    r.append(["İnternetten alışveriş", round(top(50, n, kay)[0], 2), round(top(50, n, kay)[1], 2), "i"])
    return r
aylar = sorted(TU)
son_ay = aylar[-1]; y, m = map(int, son_ay.split('-'))
yy = lambda a: (TU[a] / TU[f"{int(a[:4]) - 1}{a[4:]}"] - 1) * 100
enf = yy(son_ay)
yil = dates[-1].year
ny = sum(1 for d in dates if d.year == yil)                      # bu yıl içinde biten hafta sayısı
ay_yil = [a for a in aylar if a.startswith(str(yil))]
enf_ort = sum(yy(a) for a in ay_yil) / len(ay_yil)
AYN = AY[m - 1]
def donem(n, kay, bas, tablo, kars, enf_v, enf_et):
    i0 = len(dates) - n - kay
    return {"bas": bas, "tb": tablo, "kb": kars, "a": tr2(dates[-n] - D.timedelta(6), dates[-1]),
            "o": tr2(dates[i0] - D.timedelta(6), dates[i0 + n - 1]), "enf": round(enf_v, 1), "enfEt": enf_et, "r": satirlar(n, kay)}
# reel seri: haftalık tutar son ayın fiyatlarına taşınır (TÜFE), 4 haftalık ortalama, milyar TL
def reel4(k):
    v = seri(k); out = []
    rl = [x * TU[son_ay] / TU.get(d.strftime('%Y-%m'), TU[son_ay]) / 1e6 for d, x in zip(dates, v)]
    return [round(sum(rl[i - 3:i + 1]) / 4, 1) for i in range(3, len(rl))]
KK = {"d": tr(dates[-1]), "yil": yil, "fiyat": f"{AYN} {y}",
      "seri": {"d": [d.isoformat() for d in dates[3:]], "t": reel4(1), "c": reel4('c')},
      "p": {"yy": donem(4, 52, "son dört hafta, geçen yılın aynı dört haftasına göre", "Son 4 hafta", "Geçen yıl aynı dönem", enf, f"Yıllık enflasyon, {AYN} {y}"),
            "y": donem(ny, 52, f"{yil} başından bugüne, geçen yılın aynı dönemine göre", f"{yil}", "Geçen yıl aynı dönem", enf_ort,
                       f"Ortalama yıllık enflasyon, {AY[int(ay_yil[0][5:]) - 1]}–{AY[int(ay_yil[-1][5:]) - 1]} {yil}")}}

# --- KA: aylık reel yıllık değişim, son 12 tam ay
def aylik(k):
    out = {}
    for d, v in zip(dates, H['KT%d' % k]):
        if v is None: continue
        for i in range(7):
            g = d - D.timedelta(i); out[g.strftime('%Y-%m')] = out.get(g.strftime('%Y-%m'), 0) + v / 7
    return out
ilk, son = dates[0] - D.timedelta(6), dates[-1]
def tam(a):
    y, m = map(int, a.split('-')); b = D.date(y, m, 1); e = (D.date(y + (m == 12), m % 12 + 1, 1) - D.timedelta(1))
    return b >= ilk and e <= son
A1 = aylik(1); tamlar = [a for a in sorted(A1) if tam(a) and a in TU]
hedef = [a for a in tamlar if f"{int(a[:4]) - 1}{a[4:]}" in tamlar][-12:]
assert len(hedef) == 12, hedef
def reel(k):
    A = aylik(k); o = []
    for a in hedef:
        p = f"{int(a[:4]) - 1}{a[4:]}"
        o.append(round(((A[a] / A[p]) / (TU[a] / TU[p]) - 1) * 100, 1))
    return o
tot = son4(1)[0]
KA = {"m": hedef, "t": reel(1),
      "s": sorted([[N[k], round(son4(k)[0] / tot * 100, 1), reel(k)] for k in N], key=lambda r: -r[1])}
# --- KD: işlem adedi (bie_kkislade). Sektör bazında adet, yıllık değişim, ortalama sepet ve 4 haftalık ortalama seri
AD = json.load(open(R + '/scripts/data/kart_adet.json'))
assert AD['dates'] == H['dates'], 'kart_adet.json ile kart_haftalik.json tarihleri aynı olmalı (scripts/kart_cek.py ikisini birlikte çeker)'
def atop(k, n, kay=52):   # son n hafta ve kay hafta önceki n haftanın işlem adedi, milyon
    v = AD['KA%d' % k]
    return sum(v[-n:]) / 1e6, sum(v[-n - kay:len(v) - kay]) / 1e6
def asatir(n, kay):
    r = []
    for k, ad, tip in [(k, N[k], "") for k in N] + [(1, "Toplam", "t"), (50, "İnternetten alışveriş", "i")]:
        a, ag = atop(k, n, kay); t, tg = top(k, n, kay)
        r.append([ad, round(a, 2), round(ag, 2), round(t, 2), round(tg, 2), tip])
    return r
def adonem(n, kay, kkp):
    return {"bas": kkp["bas"], "a": kkp["a"], "o": kkp["o"], "enf": kkp["enf"], "enfEt": kkp["enfEt"], "r": asatir(n, kay)}
def adet4(k):
    v = AD['KA%d' % k]
    return [round(sum(v[i - 3:i + 1]) / 4 / 1e6, 2 if max(v) < 5e6 else 1) for i in range(3, len(v))]
KD = {"d": tr(dates[-1]), "yil": yil,
      "p": {"yy": adonem(4, 52, KK["p"]["yy"]), "y": adonem(ny, 52, KK["p"]["y"])},
      "seri": {"d": [d.isoformat() for d in dates[3:]],
               "s": dict([(N[k], adet4(k)) for k in N] + [("Toplam", adet4(1)), ("İnternetten alışveriş", adet4(50))])}}
p = R + '/araclar/makro.html'; s = open(p, encoding='utf-8').read()
js = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
for nm, o in (('KK', KK), ('KA', KA), ('KD', KD)):
    s, n = re.subn(r'var %s=\{.*?\};\n' % nm, lambda _: 'var %s=%s;\n' % (nm, js(o)), s, count=1, flags=re.S)
    assert n == 1, nm + ' satırı bulunamadı'
open(p, 'w', encoding='utf-8').write(s)
print('KK', KK['d'], 'yıllık enf', KK['p']['yy']['enf'], 'seri', len(KK['seri']['t']), KK['seri']['t'][-1], KK['seri']['c'][-1], '| KA', hedef[0], '→', hedef[-1], 'toplam reel', KA['t'])
Ty=[r for r in KD['p']['yy']['r'] if r[5]=='t'][0]; print('KD toplam adet son 4 hafta', Ty[1], 'mn, geçen yıl', Ty[2], '| sepet', round(Ty[3]*1000/Ty[1]), 'TL')
for r in KA['s']: print(f"  {r[0]:32s} pay {r[1]:5.1f}  {min(r[2]):6.1f} … {max(r[2]):6.1f}  son {r[2][-1]:6.1f}")
