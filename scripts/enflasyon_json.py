#!/usr/bin/env python3
"""Gerçekleşen enflasyon (TÜFE) ile 12 ay sonrası enflasyon beklentilerini EVDS'den çekip veriler/enflasyon.json yazar.
araclar/makro.html içindeki Enflasyon sekmesi bu dosyayı okur.
TCMB'nin tahmin ve ara hedefleri ('tcmb' anahtarı) Enflasyon Raporu'ndan elle girilir; betik onlara dokunmaz.
'bht' anahtarı: Bloomberg HT enflasyon anketinin aylık TÜFE medyan beklentisi {'YYYY-AA': %}, elle girilir (her ayın 3'ündeki TÜFE görevi); betik korur.
Kullanım: EVDS_KEY=... python3 scripts/enflasyon_json.py"""
import json, os, sys, datetime as dt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tcmb_guncelle import evds

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'veriler', 'enflasyon.json')
S = {
    'tufe': 'TP.TUKFIY2025.GENEL',   # TÜFE genel endeks (2025=100)
    'pk': 'TP.ENFBEK.PKA12ENF',      # piyasa katılımcıları, 12 ay sonrası
    'rs': 'TP.ENFBEK.IYA12ENF',      # reel sektör, 12 ay sonrası
    'hh': 'TP.ENFBEK.HBA12ENF',      # hanehalkı, 12 ay sonrası
}
AYS = 25


def anahtar(t):   # '2026-11' / '2026-1' -> (2026, 11)
    y, m = t.split('-')[:2]
    return int(y), int(m)


def kur(D):
    T = {anahtar(t): v for t, v in D['tufe']}
    B = {k: {anahtar(t): v for t, v in D[k]} for k in ('pk', 'rs', 'hh')}
    aylar = sorted(T)[-AYS:]
    out = []
    for (y, m) in aylar:
        once = (y, m - 1) if m > 1 else (y - 1, 12)
        if (y - 1, m) not in T or once not in T:
            continue
        r = {'a': '%d-%02d' % (y, m), 'y': round((T[(y, m)] / T[(y - 1, m)] - 1) * 100, 2), 'm': round((T[(y, m)] / T[once] - 1) * 100, 2)}
        for k in B:
            if (y, m) in B[k]:
                r[k] = round(B[k][(y, m)], 2)
        out.append(r)
    son = aylar[-1]
    ytd = round((T[son] / T[(son[0] - 1, 12)] - 1) * 100, 2) if (son[0] - 1, 12) in T else None
    # anketler TÜFE'den önce gelir: son TÜFE ayından ileri anket ayı varsa 'bek' olarak ayrıca verilir
    ileri = sorted({a for k in B for a in B[k] if a > son})
    bek = None
    if ileri:
        a = ileri[-1]
        bek = {'a': '%d-%02d' % a}
        for k in B:
            if a in B[k]:
                bek[k] = round(B[k][a], 2)
    return out, ytd, bek


def main():
    key = os.environ.get('EVDS_KEY', '')
    if not key:
        print('EVDS_KEY yok'); sys.exit(2)
    bugun = dt.date.today()
    start = '01-%02d-%d' % (bugun.month, bugun.year - 4)
    D = {k: evds(c, start, bugun.strftime('%d-%m-%Y'), key) for k, c in S.items()}
    for k in S:
        if not D[k]:
            print('seri boş:', S[k]); sys.exit(3)
    ay, ytd, bek = kur(D)
    eski = json.load(open(OUT, encoding='utf-8')) if os.path.exists(OUT) else {}
    J = {'ay': ay, 'ytd': ytd, 'tcmb': eski.get('tcmb'), 'bht': eski.get('bht')}
    if bek:
        J['bek'] = bek
    if {k: v for k, v in eski.items() if k != 'guncel'} == J:
        print('GUNCEL', ay[-1]['a']); return
    J['guncel'] = bugun.strftime('%d-%m-%Y')
    json.dump(J, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('DEGISTI', ay[-1]['a'], ay[-1]['y'])


if __name__ == '__main__':
    main()
