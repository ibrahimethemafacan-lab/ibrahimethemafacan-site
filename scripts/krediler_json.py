#!/usr/bin/env python3
"""Kredi faizleri ve takipteki kredi oranlarını EVDS'den çekip veriler/krediler.json yazar (son 130 hafta).
araclar/makro.html "Krediler" sekmesi bu dosyayı okur. TCMB haftalık iş akışı her perşembe çalıştırır.
Kullanım: EVDS_KEY=... python3 scripts/krediler_json.py"""
import json, os, sys, datetime as dt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tcmb_guncelle import evds, tarih

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'veriler', 'krediler.json')
HAFTA = 130
FAIZ = {'kon': 'TP.KTF12', 'iht': 'TP.KTF10', 'tas': 'TP.KTF11', 'tic': 'TP.KTF17'}          # yeni açılan TL krediler, akım, %
# (takipteki, canlı kredi) — bin TL; Bankacılık Sektörü Seçilmiş Kredi Büyüklükleri (yurt içi şubeler)
TAKIP = {'kart': ('TP.HPBITABLO6.54', 'TP.HPBITABLO6.16'), 'iht': ('TP.HPBITABLO6.53', 'TP.HPBITABLO6.11'),
         'kon': ('TP.HPBITABLO6.51', 'TP.HPBITABLO6.3'), 'tas': ('TP.HPBITABLO6.52', 'TP.HPBITABLO6.7'),
         'tic': ('TP.HPBITABLO6.55', 'TP.HPBITABLO6.19')}


def main():
    key = os.environ.get('EVDS_KEY', '')
    if not key:
        print('EVDS_KEY yok'); sys.exit(2)
    bugun = dt.date.today()
    start = (bugun - dt.timedelta(weeks=HAFTA + 6)).strftime('%d-%m-%Y')
    end = bugun.strftime('%d-%m-%Y')
    cek = lambda c: dict(evds(c, start, end, key))
    F = {k: cek(c) for k, c in FAIZ.items()}
    T = {k: (cek(a), cek(b)) for k, (a, b) in TAKIP.items()}
    for k in F:
        if not F[k]:
            print('seri boş:', FAIZ[k]); sys.exit(3)
    for k in T:
        if not T[k][0] or not T[k][1]:
            print('seri boş:', TAKIP[k]); sys.exit(3)
    ortak = set(F['kon'])
    for k in F:
        ortak &= set(F[k])
    for k in T:
        ortak &= set(T[k][0]) & set(T[k][1])
    d = sorted(ortak, key=tarih)[-HAFTA:]
    if len(d) < 60:
        print('yetersiz hafta:', len(d)); sys.exit(3)
    son = d[-1]
    J = {'d': d,
         'f': {k: [F[k][x] for x in d] for k in F},
         't': {k: [round(100 * T[k][0][x] / (T[k][0][x] + T[k][1][x]), 2) for x in d] for k in T},
         'tt': {k: round(T[k][0][son] / 1e6, 1) for k in T},      # takipteki, milyar TL
         'st': {k: round(T[k][1][son] / 1e6, 1) for k in T},      # canlı kredi, milyar TL
         'guncel': bugun.strftime('%d-%m-%Y')}
    eski = None
    if os.path.exists(OUT):
        eski = json.load(open(OUT, encoding='utf-8'))
    if eski and {k: v for k, v in eski.items() if k != 'guncel'} == {k: v for k, v in J.items() if k != 'guncel'}:
        print('KREDI GUNCEL', son); return
    json.dump(J, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('KREDI DEGISTI', son, 'konut %s kart takip %s' % (J['f']['kon'][-1], J['t']['kart'][-1]))


if __name__ == '__main__':
    main()
