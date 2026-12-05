#!/usr/bin/env python3
"""Makro sayfasındaki kart harcamaları verisini üretir (var KK ve var KA).

Girdi: scripts/data/kart_haftalik.json (EVDS bie_kkhartut, cuma tarihli haftalık, bin TL; dates + KT1..KT51)
       scripts/data/tufe.json (TP.TUKFIY2025.GENEL, "YYYY-AA": endeks)
Çıktı: araclar/makro.html içindeki `var KK=...;` (son 4 hafta, son 13 hafta ve yıl başından beri; nominal yıllık değişim) ve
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

# --- KK: üç dönem (son 4 hafta, son 13 hafta, yıl başından beri); her biri 52 hafta önceki aynı haftalarla karşılaştırılır
assert (dates[-1] - dates[-53]).days == 364
def top(k, n):   # son n hafta ve 52 hafta önceki n hafta, milyar TL
    v = H['KT%d' % k]
    return sum(v[-n:]) / 1e6, sum(v[-n - 52:-52]) / 1e6
def son4(k): return top(k, 4)
def satirlar(n):
    r = [[N[k], round(top(k, n)[0], 2), round(top(k, n)[1], 2), ""] for k in N]
    r.append(["Toplam", round(top(1, n)[0], 2), round(top(1, n)[1], 2), "t"])
    r.append(["İnternetten alışveriş", round(top(50, n)[0], 2), round(top(50, n)[1], 2), "i"])
    return r
aylar = sorted(TU)
son_ay = aylar[-1]; y, m = map(int, son_ay.split('-'))
yy = lambda a: (TU[a] / TU[f"{int(a[:4]) - 1}{a[4:]}"] - 1) * 100
enf = yy(son_ay)
yil = dates[-1].year
ny = sum(1 for d in dates if d.year == yil)                      # bu yıl içinde biten hafta sayısı
ay_yil = [a for a in aylar if a.startswith(str(yil))]
enf_ort = sum(yy(a) for a in ay_yil) / len(ay_yil)
enf3 = sum(yy(a) for a in aylar[-3:]) / 3
def donem(n, ad, tablo, enf_v, enf_et):
    return {"ad": ad, "tb": tablo, "a": tr2(dates[-n] - D.timedelta(6), dates[-1]),
            "o": tr2(dates[-n - 52] - D.timedelta(6), dates[-53]), "enf": round(enf_v, 1), "enfEt": enf_et, "r": satirlar(n)}
KK = {"d": tr(dates[-1]), "yil": yil,
      "p": {"a": donem(4, "son dört hafta", "Son 4 hafta", enf, f"Yıllık enflasyon, {AY[m - 1]} {y}"),
            "u": donem(13, "son 13 hafta", "Son 13 hafta", enf3, f"Ortalama yıllık enflasyon, {AY[int(aylar[-3][5:]) - 1]}–{AY[m - 1]} {y}"),
            "y": donem(ny, f"{yil} yılı", f"{yil}", enf_ort, f"Ortalama yıllık enflasyon, {AY[int(ay_yil[0][5:]) - 1]}–{AY[int(ay_yil[-1][5:]) - 1]} {yil}")}}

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
p = R + '/araclar/makro.html'; s = open(p, encoding='utf-8').read()
js = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
for nm, o in (('KK', KK), ('KA', KA)):
    s, n = re.subn(r'var %s=\{.*?\};\n' % nm, lambda _: 'var %s=%s;\n' % (nm, js(o)), s, count=1, flags=re.S)
    assert n == 1, nm + ' satırı bulunamadı'
open(p, 'w', encoding='utf-8').write(s)
print('KK', KK['d'], 'enf', KK['p']['a']['enf'], 'yıl', KK['p']['y']['a'], KK['p']['y']['enf'], '| KA', hedef[0], '→', hedef[-1], 'toplam reel', KA['t'])
for r in KA['s']: print(f"  {r[0]:32s} pay {r[1]:5.1f}  {min(r[2]):6.1f} … {max(r[2]):6.1f}  son {r[2][-1]:6.1f}")
