#!/usr/bin/env python3
"""TCMB haftalık serilerini (yıl başından beri) EVDS'den çekip veriler/tcmb-haftalik.json yazar.
araclar/makro.html içindeki haftalık grafikler bu dosyayı okur.
Kullanım: EVDS_KEY=... python3 scripts/tcmb_haftalik_json.py"""
import json, os, sys, datetime as dt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tcmb_guncelle import evds, tarih

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'veriler', 'tcmb-haftalik.json')
S = {
    'h': 'TP.MKNETHAR.M7',      # yabancı hisse, net değişim
    'b': 'TP.MKNETHAR.M8',      # yabancı DİBS (kesin alım), net değişim
    'bx': 'TP.MKNETHAR.M82',    # bilgi: Türkiye'deki bankaların yurt dışı şubeleri
    'rt': 'TP.AB.TOPLAM',       # TCMB brüt rezerv
    'dt': 'TP.HPBITABLO5.1',    # yerleşik DTH, parite etkisinden arındırılmış değişim
    'gu': 'TP.HPBITABLO5.3', 'ge': 'TP.HPBITABLO5.4', 'go': 'TP.HPBITABLO5.5', 'gm': 'TP.HPBITABLO5.6',
    'tu': 'TP.HPBITABLO5.8', 'te': 'TP.HPBITABLO5.9', 'to': 'TP.HPBITABLO5.10', 'tm': 'TP.HPBITABLO5.11',
}


def main():
    key = os.environ.get('EVDS_KEY', '')
    if not key:
        print('EVDS_KEY yok'); sys.exit(2)
    bugun = dt.date.today()
    yil = bugun.year if bugun.month > 1 else bugun.year - 1   # Ocak'ta önceki yıl gösterilmeye devam eder
    start = '20-12-%d' % (yil - 1)
    end = bugun.strftime('%d-%m-%Y')
    D = {k: dict(evds(c, start, end, key)) for k, c in S.items()}
    for k in D:
        if not D[k]:
            print('seri boş:', S[k]); sys.exit(3)
    gunler = sorted(set(D['h']) & set(D['dt']) & set(D['rt']), key=tarih)
    ilk = [d for d in gunler if tarih(d).year < yil][-1:]          # yıl sonu taban haftası
    gunler = ilk + [d for d in gunler if tarih(d).year == yil]
    r = lambda v: None if v is None else round(v, 1)
    g = lambda k, d: D[k].get(d)
    rows = []
    for d in gunler:
        b, bx = g('b', d), g('bx', d) or 0
        rows.append({
            'd': d, 'h': r(g('h', d)), 'b': r(b - bx) if b is not None else None, 'bt': r(b),
            'rt': r(g('rt', d)), 'dt': r(g('dt', d)),
            'u': r((g('gu', d) or 0) + (g('tu', d) or 0)), 'e': r((g('ge', d) or 0) + (g('te', d) or 0)),
            'm': r((g('gm', d) or 0) + (g('tm', d) or 0)), 'o': r((g('go', d) or 0) + (g('to', d) or 0)),
        })
    yeni = {'yil': yil, 'taban': bool(ilk), 'w': rows}
    eski = None
    if os.path.exists(OUT):
        eski = json.load(open(OUT, encoding='utf-8'))
        eski.pop('guncel', None)
    if eski == yeni:
        print('GUNCEL', rows[-1]['d']); return
    yeni['guncel'] = bugun.strftime('%d-%m-%Y')
    json.dump(yeni, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('DEGISTI', rows[-1]['d'], '| hafta:', len(rows))


if __name__ == '__main__':
    main()
