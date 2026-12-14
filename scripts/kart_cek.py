#!/usr/bin/env python3
"""Kart harcamaları sekmesinin ham verisini EVDS'den çeker.

- scripts/data/kart_haftalik.json : bie_kkhartut, harcama tutarı (bin TL), TP.KKHARTUT.KTn
- scripts/data/kart_adet.json     : bie_kkislade, işlem adedi,            TP.KKISLADE.KAn
- scripts/data/tufe.json          : TP.TUKFIY2025.GENEL, yeni aylar eklenir
İki dosya da aynı biçimdedir: "dates" (cuma, ISO) ve her seri için aynı uzunlukta liste.
Kullanım: EVDS_KEY=... python3 scripts/kart_cek.py   → ardından python3 scripts/kart_build.py
"""
import json, os, sys, datetime as D, urllib.request

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NO = list(range(1, 27)) + [49, 50, 51]
ILK = '25-10-2024'


def evds(kodlar, start, end, key):
    url = 'https://evds3.tcmb.gov.tr/igmevdsms-dis/series=%s&startDate=%s&endDate=%s&type=json' % ('-'.join(kodlar), start, end)
    req = urllib.request.Request(url, headers={'key': key, 'User-Agent': 'ibrahimethemafacan.com guncelleme'})
    with urllib.request.urlopen(req, timeout=90) as r:
        return json.load(r).get('items', [])


def cek(on, ek, key, bugun):
    """on: 'TP.KKHARTUT.KT', ek: 'KT' → {'dates': [...], 'KT1': [...], ...}"""
    satir = {}
    for i in range(0, len(NO), 10):
        kodlar = ['%s%d' % (on, n) for n in NO[i:i + 10]]
        for it in evds(kodlar, ILK, bugun, key):
            g, a, y = it['Tarih'].split('-')
            t = '%s-%s-%s' % (y, a, g)
            for k in kodlar:
                v = it.get(k.replace('.', '_'))
                if v not in (None, ''):
                    satir.setdefault(t, {})[ek + k.rsplit(ek, 1)[1]] = float(v)
    adlar = ['%s%d' % (ek, n) for n in NO]
    tarihler = [t for t in sorted(satir) if all(a in satir[t] for a in adlar)]   # eksik seri olan son haftayı alma
    out = {'dates': tarihler}
    for a in adlar:
        out[a] = [satir[t][a] for t in tarihler]
    return out


def main():
    key = os.environ.get('EVDS_KEY', '')
    if not key:
        print('EVDS_KEY yok'); sys.exit(2)
    bugun = D.date.today().strftime('%d-%m-%Y')
    tut = cek('TP.KKHARTUT.KT', 'KT', key, bugun)
    adt = cek('TP.KKISLADE.KA', 'KA', key, bugun)
    n = min(len(tut['dates']), len(adt['dates']))
    assert n >= 100 and tut['dates'][:n] == adt['dates'][:n], 'tutar ve adet tarihleri uyuşmuyor'
    for d in (tut, adt):
        for k in d:
            d[k] = d[k][:n]
    yol = lambda a: os.path.join(R, 'scripts', 'data', a)
    eski = json.load(open(yol('kart_haftalik.json')))
    ort = [t for t in eski['dates'] if t in tut['dates']]
    assert len(ort) >= len(eski['dates']) - 1, 'eski verideki haftalar yeni çekimde yok'
    json.dump(tut, open(yol('kart_haftalik.json'), 'w'), separators=(',', ':'))
    json.dump(adt, open(yol('kart_adet.json'), 'w'), separators=(',', ':'))
    # TÜFE (2025=100), aylık
    tu = json.load(open(yol('tufe.json')))
    for it in evds(['TP.TUKFIY2025.GENEL'], '01-10-2024', bugun, key):
        v = it.get('TP_TUKFIY2025_GENEL')
        if v in (None, ''):
            continue
        p = it['Tarih'].split('-')          # "2026-11" ya da "11-2026"
        a = '%s-%s' % ((p[0], p[1].zfill(2)) if len(p[0]) == 4 else (p[1], p[0].zfill(2)))
        tu.setdefault(a, float(v))
    json.dump(dict(sorted(tu.items())), open(yol('tufe.json'), 'w'), indent=0)
    print('KART', tut['dates'][-1], 'hafta', n, 'toplam tutar', tut['KT1'][-1], 'adet', adt['KA1'][-1], 'tufe son', sorted(tu)[-1])


if __name__ == '__main__':
    main()
