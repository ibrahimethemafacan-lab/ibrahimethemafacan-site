#!/usr/bin/env python3
"""Geri alım ve ortak alımları tablosuna yeni işlem ekler (hisseler/geri-alim.json).

Kullanım (depo kökünden):
  python3 scripts/geri_alim_ekle.py yeni.json --asof 2026-12-09
  python3 scripts/geri_alim_ekle.py --olay KOD 2026-12-10 --bedelsiz 100 [--fiyat-katsayisi 2.0]

yeni.json bir listedir; her kayıt şu üç türden biridir (d = İŞLEM tarihi, YYYY-AA-GG):
  {"tip":"geri",  "s":"METEN", "d":"2026-12-08", "q":429580, "p":19.63}
  {"tip":"ortak", "s":"DOFRB", "d":"2026-12-04", "kisi":"MUSTAFA MERTCAN", "q":55000, "p":"46,76-47,92"}
  {"tip":"ortak", "yon":"satis", "s":"RUZYE", "d":"2026-10-12", "kisi":"MEHMED NUREDDİN ÇEVİK", "q":7000000, "p":"3,96-4,28"}
  {"tip":"elden", "s":"MAGEN", "d":"2026-11-30", "q":7699327, "p":3.1274, "kz":-235934750.35, "u":"https://www.kap.org.tr/Bildirim/1701466"}
"ortak" kayıtlarında p sayı ya da bildirimdeki metin olabilir ("5,95-5,99" → aralığın ortası alınır).
Ortak satışı ("yon":"satis") yalnızca o kişinin tabloda alımı varsa eklenir ve alımından düşülür (net gösterim).
Kullanıcı istediğinde alımı olmayan ortağın satışı da "alimsiz": true ile eklenir.
Aynı kayıt ikinci kez verilirse eklenmez. Betik sonunda ne eklediğini ve neyi atladığını yazar.
"""
import json, re, sys, os, collections, argparse

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERI = os.path.join(KOK, 'hisseler', 'geri-alim.json')
SERMAYE = os.path.join(KOK, 'scripts', 'data', 'geri-alim', 'sermaye.json')
OLAYLAR = os.path.join(KOK, 'scripts', 'data', 'geri-alim', 'olaylar.json')
W = {'eyl': '2026-09-01', 'tum': '0000-00-00'}
# Ortak alımı sayılmayanlar: yabancı bankalar, portföy ve emeklilik şirketleri, fon yöneticileri
ARACI = re.compile(r'PORTFÖY|BANK OF AMER|GOLDMAN|MORGAN STANLEY|CITIGROUP|\bUBS\b|BARCLAYS|HSBC|\bFMR\b|\bFIL\b|T\. ROWE|DALAL STREET|MENAT EQUITY|LGIP|\bFUNDS?\b|\bLLC\b|\bINC\b|\bLLP\b|WELLINGTON|EMEKLILIK')


def yuv(a):
    return round(a, 2) if a >= 10 else round(a, 3)


def fiyat(p):
    if isinstance(p, (int, float)):
        return float(p)
    f = []
    for n in re.findall(r'\d+(?:[.,]\d+)?', str(p).replace('TL', ''))[:2]:
        f.append(float(n.replace(',', '.')))
    if not f:
        return None
    if len(f) == 2 and (f[1] > f[0] * 3 or f[0] > f[1] * 3):
        return min(f)
    return sum(f) / len(f)


def ad(n):
    n = re.sub(r'\s+', ' ', n.strip()).rstrip('.').replace('i', 'İ').replace('ı', 'I').upper()
    n = re.sub(r'ANON[İI]M Ş[İI]RKET[İI]?|A\.Ş\.?|\bAŞ\b', 'A.Ş.', n)
    return re.sub(r'\s+', ' ', n).replace('A.Ş..', 'A.Ş.').strip()


def icinde(k, d0):
    return k >= d0[:len(k)]


def bos_b(s):
    r = {'s': s, 'x': [], 'e': []}
    for w in W:
        r[w] = {'q': 0, 'v': 0, 'a': 0, 'r': 0, 'n': 0, 'l': '', 'f': '', 'sq': 0, 'sv': 0, 'sa': 0, 'sr': 0, 'kz': None, 'sl': ''}
    return r


def hesap_b(rec, cap):
    for w, d0 in W.items():
        x = [z for z in rec['x'] if icinde(z[0], d0)]
        q = sum(z[1] for z in x)
        o = rec[w]
        gun = [z[0] for z in x if len(z[0]) == 10]
        o.update({'q': round(q), 'v': round(sum(z[1] * z[2] for z in x)),
                  'a': yuv(sum(z[1] * z[3] for z in x) / q) if q else 0,
                  'r': round(q / cap * 100, 4) if cap else o.get('r', 0),
                  'n': max(o.get('n', 0), len(x))})
        if gun:
            o['l'] = max([o.get('l') or ''] + gun)
            o['f'] = min([o.get('f') or '9'] + gun)
        e = [z for z in rec.get('e', []) if z[0] >= d0]
        sq = sum(z[1] for z in e)
        kzs = [z[4] for z in e if z[4] is not None]
        o.update({'sq': sq, 'sv': round(sum(z[1] * z[2] for z in e)),
                  'sa': yuv(sum(z[1] * z[2] for z in e) / sq) if sq else 0,
                  'sr': round(sum(z[3] for z in e), 4), 'kz': round(sum(kzs)) if e else None,
                  'sl': max((z[0] for z in e), default='')})


def hesap_t(rec, cap):
    # satışlar x içinde eksi adetle durur; dönem neti = alımlar - aynı kişilerin satışları
    for w, d0 in W.items():
        x = [z for z in rec['x'] if z[0] >= d0]
        al = [z for z in x if z[2] > 0]
        bq = sum(z[2] for z in al); sq = -sum(z[2] for z in x if z[2] < 0)
        if cap and bq / cap >= 0.30:      # dönem alımı sermayenin %30'unu aşıyorsa şirket satışı sayılır
            x = []; al = []; bq = sq = 0
        q = bq - sq
        who = collections.Counter()
        for z in x:
            who[z[1]] += z[2]
        rec[w] = {'q': q if q > 0 else 0, 'v': round(sum(z[2] * z[3] for z in x)) if q > 0 else 0,
                  'a': yuv(sum(z[2] * z[4] for z in al) / bq) if bq and q > 0 else 0,
                  'r': round(q / cap * 100, 4) if cap and q > 0 else 0, 'n': len(x),
                  'l': max((z[0] for z in al), default=''), 'w': [n for n, k in who.most_common(2) if k > 0],
                  'bq': bq, 'sq': sq}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('dosya', nargs='?')
    ap.add_argument('--asof')
    ap.add_argument('--olay', nargs=2, metavar=('KOD', 'TARIH'))
    ap.add_argument('--bedelsiz', type=float, default=0)
    ap.add_argument('--fiyat-katsayisi', type=float)
    a = ap.parse_args()
    D = json.load(open(VERI, encoding='utf-8'))
    cap = json.load(open(SERMAYE))
    B = {r['s']: r for r in D['b']}
    T = {r['s']: r for r in D['t']}
    eklenen, atlanan = [], []

    if a.olay:
        s, d = a.olay
        qf = 1 + a.bedelsiz / 100
        pf = a.fiyat_katsayisi or qf
        ol = json.load(open(OLAYLAR, encoding='utf-8'))
        if any(e['d'] == d for e in ol.get(s, [])):
            sys.exit('Bu olay zaten işlenmiş: %s %s' % (s, d))
        for rec in (B.get(s), T.get(s)):
            if not rec:
                continue
            for z in rec['x']:
                k = z[0] if len(z[0]) == 10 else z[0] + '-01'
                if k < d:
                    i = 1 if rec is B.get(s) else 2
                    z[i] = round(z[i] * qf); z[i + 1] = round(z[i + 1] / qf, 4); z[i + 2] = round(z[i + 2] / pf, 4)
            for z in rec.get('e', []):
                if z[0] < d:
                    z[1] = round(z[1] * qf); z[2] = round(z[2] / qf, 4)
            rec.setdefault('dz', []).append([d, a.bedelsiz, 0 if pf == qf else round((pf / qf - 1) * 100, 2)])
        for e in D['e']:
            if e['s'] == s and e['d'] < d:
                e['q'] = round(e['q'] * qf); e['p'] = round(e['p'] / qf, 4)
                if e.get('m'): e['m'] = yuv(e['m'] / pf)
        ol.setdefault(s, []).append({'d': d, 'b': a.bedelsiz, 'r': 0, 'qf': qf, 'pf': pf})
        json.dump(ol, open(OLAYLAR, 'w', encoding='utf-8'), ensure_ascii=False)
        if s in B: hesap_b(B[s], cap.get(s))
        if s in T: hesap_t(T[s], cap.get(s))
        eklenen.append(('olay', s, d, qf, pf))

    for y in (json.load(open(a.dosya, encoding='utf-8')) if a.dosya else []):
        s, d, q = y['s'], y['d'], float(y['q'])
        if not re.match(r'^\d{4}-\d{2}-\d{2}$', d) or q <= 0:
            atlanan.append((y, 'tarih ya da adet hatalı')); continue
        c = cap.get(s)
        if not c:
            atlanan.append((y, 'sermaye yok: scripts/data/geri-alim/sermaye.json dosyasına ödenmiş sermayeyi ekle')); continue
        if y['tip'] == 'geri':
            p = float(y['p']); rec = B.get(s)
            if not rec:
                rec = bos_b(s); B[s] = rec; D['b'].append(rec)
            if 'e' not in rec: rec['e'] = []
            ayni = [z for z in rec['x'] if z[0] == d]
            if ayni:
                # aynı gün zaten varsa: aynı kayıt tekrar eklenmez; ek işlem ancak "ek": true ile günün satırına katılır
                z = ayni[0]
                if abs(z[1] - q) < 1 and abs(z[2] - p) < 0.011:
                    atlanan.append((y, 'zaten var')); continue
                if not y.get('ek'):
                    atlanan.append((y, 'o gün için satır var (%d adet, %.3f TL); bu kayıt günün toplamı değil de ek bir işlemse kayda "ek": true yaz' % (z[1], z[2]))); continue
                nq = z[1] + q
                z[2] = round((z[1] * z[2] + q * p) / nq, 4); z[3] = round((z[1] * z[3] + q * p) / nq, 4); z[1] = round(nq)
            else:
                rec['x'].append([d, round(q), round(p, 4), round(p, 4)])
                rec['x'].sort(key=lambda z: z[0], reverse=True)
            hesap_b(rec, c); eklenen.append(('geri', s, d, round(q), p))
        elif y['tip'] == 'ortak':
            kisi = ad(y['kisi']); p = fiyat(y['p'])
            if p is None:
                atlanan.append((y, 'fiyat yok')); continue
            if ARACI.search(kisi.replace('İ', 'I')):
                atlanan.append((y, 'banka, portföy ya da emeklilik şirketi')); continue
            if q > c:
                atlanan.append((y, 'adet sermayeden büyük')); continue
            rec = T.get(s)
            if not rec:
                if y.get('yon') == 'satis' and not y.get('alimsiz'):
                    atlanan.append((y, 'bu kişinin tabloda alımı yok; satışı eklenmez')); continue
                rec = {'s': s, 'x': []}; T[s] = rec; D['t'].append(rec)
            satis = y.get('yon') == 'satis'
            if satis and not y.get('alimsiz') and not any(z[1] == kisi and z[2] > 0 for z in rec['x']):
                atlanan.append((y, 'bu kişinin tabloda alımı yok; satışı eklenmez')); continue
            if satis: q = -q
            if any(z[0] == d and z[1] == kisi and abs(z[2] - q) < 1 for z in rec['x']):
                atlanan.append((y, 'zaten var')); continue
            # sık görülen iki hata: TL tutarının adet diye yazılması, düzeltilen bildirimin iki kez sayılması
            if q / c > 0.01:
                print('UYARI eki oku (TL tutarı mı, pay adedi mi; virman ya da grup içi devir mi):', s, d, kisi, round(q))
            if any(z[1] == kisi and abs(int(z[0][8:]) - int(d[8:])) <= 3 and z[0][:7] == d[:7] and (z[0] == d or abs(z[2] - q) < 1) for z in rec['x']):
                print('UYARI aynı kişinin yakın tarihli kaydı var, düzeltme ya da tekrar bildirimi olabilir:', s, d, kisi, round(q))
            rec['x'].append([d, kisi, round(q), round(p, 4), round(p, 4)])
            rec['x'].sort(key=lambda z: (z[0], z[1]), reverse=True)
            hesap_t(rec, c); eklenen.append(('ortak', s, d, kisi, round(q), round(p, 4)))
        elif y['tip'] == 'elden':
            p = float(y['p']); rec = B.get(s)
            if not rec:
                rec = bos_b(s); B[s] = rec; D['b'].append(rec)
            if 'e' not in rec: rec['e'] = []
            if any(z[0] == d and abs(z[1] - q) < 1 for z in rec['e']):
                atlanan.append((y, 'zaten var')); continue
            r = round(q / c * 100, 4)
            once = [z for z in rec['x'] if (z[0] if len(z[0]) == 10 else z[0] + '-01') <= d]
            oq = sum(z[1] for z in once)
            m = yuv(sum(z[1] * z[3] for z in once) / oq) if oq else 0
            rec['e'].append([d, round(q), round(p, 4), r, y.get('kz')])
            rec['e'].sort(key=lambda z: z[0], reverse=True)
            D['e'].append({'s': s, 'd': d, 'q': round(q), 'p': round(p, 4), 'r': r, 'kz': y.get('kz'), 'u': y.get('u', ''), 'm': m})
            D['e'].sort(key=lambda e: e['d'], reverse=True)
            hesap_b(rec, c); eklenen.append(('elden', s, d, round(q), p))
        else:
            atlanan.append((y, 'tip bilinmiyor'))

    if a.asof:
        D['asof'] = a.asof
    json.dump(D, open(VERI, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('eklenen', len(eklenen))
    for e in eklenen: print('  +', e)
    print('atlanan', len(atlanan))
    for y, n in atlanan: print('  -', n, '|', json.dumps(y, ensure_ascii=False))
    b = D['b']
    print('1 Eylül\'den beri: geri alım %d şirket %.2f mlr TL | ortak alımı %d hisse %.2f mlr TL | elden çıkarma %d şirket %.2f mlr TL' % (
        sum(1 for r in b if r['eyl']['n']), sum(r['eyl']['v'] for r in b) / 1e9,
        sum(1 for r in D['t'] if r['eyl']['q']), sum(r['eyl']['v'] for r in D['t']) / 1e9,
        sum(1 for r in b if r['eyl'].get('sq')), sum(r['eyl'].get('sv', 0) for r in b) / 1e9))


if __name__ == '__main__':
    main()
