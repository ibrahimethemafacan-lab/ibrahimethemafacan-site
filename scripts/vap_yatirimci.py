#!/usr/bin/env python3
"""MKK Veri Analiz Platformu'ndan (vap.org.tr) yatırımcı sayılarını çekip veriler/vap-yatirimci.json dosyasına yazar.

- Günlük özet: VAP ana sayfasındaki piyasa ekranı (pay senedi, fon, kripto vb. bakiyeli yatırımcı sayısı ve piyasa değeri).
  Her çalıştırmada o günün kaydı 'gun' listesine eklenir; haftalık değişim bu birikimden üretilir.
- Aylık seri, yerli/yabancı ve gerçek/tüzel ayrımı: VAP'ın herkese açık "Uyruk Bazında Yatırımcı Sayıları" panosu.
Kullanım: python3 scripts/vap_yatirimci.py [--html dosya]   (DEGISTI / GUNCEL yazar)
"""
import json, os, re, sys, html, datetime, urllib.request, http.cookiejar

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'veriler', 'vap-yatirimci.json')
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
B = 'https://mobil.vap.org.tr/MicroStrategyLibrary/api'
PRJ = '0DDECAD844A1A9163420D5A4A08847F1'
DOS = '6828FCA44A59C19B812F5A9D39C5556B'      # Uyruk Bazında Yatırımcı Sayıları
DOSF = '858A455540835F6D2FA8A48B4B836FB6'     # Fon Türleri Bazında Değişim
KAT = {'pay': 'PAY SENEDİ', 'fon': 'FON', 'dibs': 'DEVLET İÇ BORÇLANMA SENEDİ', 'osba': 'ÖZEL SEKTÖR BORÇLANMA ARACI',
       'yap': 'YAPILANDIRILMIŞ ÜRÜNLER', 'kripto': 'KRİPTO VARLIK'}


def num(s):
    return int(s.replace('.', ''))


def ozet(sayfa):
    t = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', sayfa, flags=re.S)
    t = html.unescape(re.sub(r'<[^>]+>', '\n', t))
    t = re.sub(r'\s+', ' ', t)
    m = re.search(r'Veri Analiz Platformu (\d{2})\.(\d{2})\.(\d{4}) TR', t)
    if not m:
        raise SystemExit('VAP ana sayfasında tarih bulunamadı')
    g = {'d': '%s-%s-%s' % (m.group(3), m.group(2), m.group(1))}
    m = re.search(r'YATIRIMCI SAYISI .*?Kayıtlı ([\d.]+) %[\d,]+ Bakiyeli ([\d.]+)', t)
    g['top'] = num(m.group(2)); g['kayitli'] = num(m.group(1))
    for k, ad in KAT.items():
        m = re.search(re.escape(ad) + r' Piyasa Değeri ₺[\d,]+ \w+ \( ₺([\d.]+) \) %[\d,]+ Bakiyeli Yatırımcı Sayısı ([\d.]+)', t)
        if not m:
            raise SystemExit('VAP ana sayfasında bulunamadı: ' + ad)
        g[k] = num(m.group(2)); g[k + '_pd'] = round(num(m.group(1)) / 1e9, 2)   # milyar TL
    return g


def pano():
    op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
    H = {'Content-Type': 'application/json', 'Accept': 'application/json', 'User-Agent': UA}

    def call(m, p, body=None, h={}):
        r = urllib.request.Request(B + p, data=None if body is None else json.dumps(body).encode(), headers={**H, **h}, method=m)
        x = op.open(r, timeout=90); t = x.read().decode('utf-8', 'ignore')
        return dict(x.headers), (json.loads(t) if t.strip()[:1] in ('{', '[') else t)
    hd, _ = call('POST', '/auth/login', {'loginMode': 1, 'username': 'public', 'password': ''})
    tok = hd.get('X-MSTR-AuthToken') or hd.get('x-mstr-authtoken')
    A = {'X-MSTR-AuthToken': tok, 'X-MSTR-ProjectID': PRJ}
    _, d = call('GET', '/v2/dossiers/%s/definition' % DOS, h=A)
    _, ins = call('POST', '/dossiers/%s/instances' % DOS, {}, h=A)
    res = {}
    ch = d['chapters'][0]
    for v in ch['pages'][0]['visualizations']:
        _, r = call('GET', '/v2/dossiers/%s/instances/%s/chapters/%s/visualizations/%s?limit=2000' % (DOS, ins['mid'], ch['key'], v['key']), h=A)
        g = r['definition']['grid']; raw = r['data']['metricValues']['raw']
        rows = [e['formValues'][0] for a in g.get('rows', []) for e in a['elements']]
        if g.get('crossTab'):
            aylar = [e['formValues'][0] for e in g['columns'][0]['elements']]
            res['ay'] = [{'a': a, 'y': int(raw[0][2 * i]), 'pd': round(raw[0][2 * i + 1] / 1000, 1)} for i, a in enumerate(aylar)]   # pd: milyar TL
        else:
            tab = {rows[i]: {'pd': round(x[0] / 1000, 1), 'pd0': round(x[1] / 1000, 1), 'y': int(x[2]), 'y0': int(x[3])} for i, x in enumerate(raw)}
            res['uyruk' if 'Yerli' in tab else 'kimlik'] = tab
    for k in ('ay', 'uyruk', 'kimlik'):
        if k not in res:
            raise SystemExit('VAP panosunda bulunamadı: ' + k)
    # fon türleri: her ay ve tür için dönem sonu fon tutarı (milyar TL) ve fon sayısı
    _, d = call('GET', '/v2/dossiers/%s/definition' % DOSF, h=A)
    _, ins = call('POST', '/dossiers/%s/instances' % DOSF, {}, h=A)
    ch = d['chapters'][0]
    for v in ch['pages'][0]['visualizations']:
        _, r = call('GET', '/v2/dossiers/%s/instances/%s/chapters/%s/visualizations/%s?limit=2000' % (DOSF, ins['mid'], ch['key'], v['key']), h=A)
        g = r['definition']['grid']
        if g.get('crossTab') or len(g.get('rows', [])) != 2:
            continue
        aylar = [e['formValues'][0] for e in g['rows'][0]['elements']]
        turler = [e['formValues'][0] for e in g['rows'][1]['elements']]
        met = [e['name'] for e in g['columns'][0]['elements']]
        it, isay = met.index('Dönem Sonu Fon Tutarı (TL)'), met.index('Dönem Sonu Fon Sayısı')
        sira = sorted(set(aylar))
        T = {t: {'t': [0] * len(sira), 'n': [0] * len(sira)} for t in turler}
        for (ia, itur), x in zip(r['data']['headers']['rows'], r['data']['metricValues']['raw']):
            k = sira.index(aylar[ia])
            T[turler[itur]]['t'][k] = round(x[it] / 1e9, 1); T[turler[itur]]['n'][k] = int(x[isay])
        res['fon'] = {'ay': sira, 'tur': [{'ad': t, 't': T[t]['t'], 'n': T[t]['n']} for t in turler if max(T[t]['t']) > 0]}
    if 'fon' not in res:
        raise SystemExit('VAP fon panosunda tablo bulunamadı')
    return res


def main():
    if '--html' in sys.argv:
        sayfa = open(sys.argv[sys.argv.index('--html') + 1], encoding='utf-8').read()
    else:
        sayfa = urllib.request.urlopen(urllib.request.Request('https://www.vap.org.tr/', headers={'User-Agent': UA}), timeout=60).read().decode('utf-8', 'ignore')
    g = ozet(sayfa)
    eski = json.load(open(OUT, encoding='utf-8')) if os.path.exists(OUT) else {}
    gun = [x for x in eski.get('gun', []) if x['d'] != g['d']] + [g]
    gun.sort(key=lambda x: x['d'])
    J = dict(pano() if '--html' not in sys.argv else {k: eski.get(k) for k in ('ay', 'uyruk', 'kimlik', 'fon')})
    J['gun'] = gun[-800:]
    ayni = {k: v for k, v in eski.items() if k != 'guncel'} == J
    if ayni:
        print('GUNCEL'); return
    J['guncel'] = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=3))).strftime('%d-%m-%Y')
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(J, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('DEGISTI', g['d'], g['pay'])


if __name__ == '__main__':
    main()
