#!/usr/bin/env python3
"""Geri alım sayfasındaki fiyat grafiğinin kapanış verisini yeniler (hisseler/geri-alim-fiyat.json).

Her çalıştırmada 1 Eylül 2026'dan bugüne tüm seri baştan çekilir; böylece yeni hisseler ve
bedelsiz/bedelli sonrası geriye dönük düzeltilen fiyatlar kendiliğinden doğru gelir.

1) python3 scripts/geri_alim_fiyat.py --sorgu
     /tmp/gaf_1.sql, /tmp/gaf_2.sql ... dosyalarını yazar. Her birini Fintables `veri_sorgula` ile çalıştır.
     Sonuç büyük olduğu için araç çıktıyı bir dosyaya kaydeder (Full output saved to: ...json).
2) python3 scripts/geri_alim_fiyat.py --yukle <kaydedilen dosya 1> <dosya 2> ...
     Dosyaları okur, fiyat dosyasını baştan kurar. Tüm sorguların dosyası birlikte verilmelidir.
"""
import json, sys, os, datetime
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIYAT = os.path.join(KOK, 'hisseler', 'geri-alim-fiyat.json')
VERI = os.path.join(KOK, 'hisseler', 'geri-alim.json')
BAS = datetime.date(2026, 9, 1)
SUTUN, SATIR = 36, 280

def semboller():
    D = json.load(open(VERI, encoding='utf-8')); s = set(); b = BAS.isoformat()
    for r in D['b']:
        if any(z[0] >= b for z in r['x']) or any(z[0] >= b for z in r.get('e', [])): s.add(r['s'])
    for r in D['t']:
        if any(z[0] >= b for z in r['x']): s.add(r['s'])
    return sorted(s)

def sorgu():
    bugun = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=3)).date()
    gun = []; d = BAS
    while d <= bugun:
        if d.weekday() < 5: gun.append(d)
        d += datetime.timedelta(days=1)
    sem = semboller(); n = 0
    for i in range(0, len(sem), SATIR):
        liste = ','.join("'%s'" % s for s in sem[i:i + SATIR])
        for j in range(0, len(gun), SUTUN):
            g = gun[j:j + SUTUN]
            kol = ', '.join("MAX(CASE WHEN g=DATE '%s' THEN k END) d%s" % (x.isoformat(), x.strftime('%Y%m%d')) for x in g)
            sql = ("SELECT kod, %s FROM (SELECT kod, CAST(zaman_utc AT TIME ZONE 'Europe/Istanbul' AS date) g, ROUND(kapanis::numeric,3) k "
                   "FROM mumlar_gunluk_gh WHERE zaman_utc >= TIMESTAMP '%s 00:00:00' AND zaman_utc < TIMESTAMP '%s 21:00:00' AND kod IN (%s)) t "
                   "GROUP BY kod ORDER BY kod LIMIT 300") % (kol, (g[0] - datetime.timedelta(days=1)).isoformat(), g[-1].isoformat(), liste)
            n += 1; open('/tmp/gaf_%d.sql' % n, 'w').write(sql)
    print('%d sorgu yazıldı: /tmp/gaf_1.sql ... /tmp/gaf_%d.sql (%d hisse, %d iş günü)' % (n, n, len(sem), len(gun)))

def tablo(yol):
    ham = open(yol, encoding='utf-8').read()
    try:
        j = json.loads(ham)
        if isinstance(j, list): j = json.loads(j[0]['text'])
        ham = j['table']
    except (ValueError, KeyError, TypeError):
        pass
    sat = [[c.strip() for c in l.strip().strip('|').split('|')] for l in ham.split('\n') if l.strip().startswith('|')]
    return sat[0][1:], {r[0]: r[1:] for r in sat[2:]}

def yukle(dosyalar):
    V = {}
    for y in dosyalar:
        bas, sat = tablo(y)
        for s, deg in sat.items():
            for b, v in zip(bas, deg):
                if v not in ('', 'null', 'None'):
                    V.setdefault('%s-%s-%s' % (b[1:5], b[5:7], b[7:9]), {})[s] = float(v)
    gun = sorted(V); sem = semboller()
    eski = json.load(open(FIYAT, encoding='utf-8')) if os.path.exists(FIYAT) else {'g': [], 's': {}}
    if eski['g'] and (not gun or gun[-1] < eski['g'][-1] or gun[0] > eski['g'][0]):
        sys.exit('Yeni veri eskisinden kısa (%s–%s). Tüm sorguların dosyasını verdin mi?' % (gun[0] if gun else '-', gun[-1] if gun else '-'))
    P = {'g': gun, 's': {s: [V[g].get(s) for g in gun] for s in sem if any(s in V[g] for g in gun)}}
    yok = [s for s in sem if s not in P['s']]
    if len(P['s']) < 0.9 * len(sem): sys.exit('Hisselerin çoğu eksik (%d/%d), yazılmadı.' % (len(P['s']), len(sem)))
    json.dump(P, open(FIYAT, 'w', encoding='utf-8'), separators=(',', ':'))
    print('%d gün (%s–%s), %d hisse yazıldı. Verisi gelmeyen: %s' % (len(gun), gun[0], gun[-1], len(P['s']), ', '.join(yok) or 'yok'))

if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == '--yukle': yukle(sys.argv[2:])
    elif len(sys.argv) == 2 and sys.argv[1] == '--sorgu': sorgu()
    else: print(__doc__)
