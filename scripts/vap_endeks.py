#!/usr/bin/env python3
"""MKK Veri Analiz Platformu'ndan (vap.org.tr) MKK Kâr Endeksi ile MKK Ciro Endeksi'ni çekip veriler/mkk-endeks.json dosyasına yazar.

- Kaynak: VAP'ın herkese açık "KAP Nominal Endeks" (kâr) ve "KAP Ciro Endeks" panoları. 2016/4Ç = 100, yılda dört kez güncellenir.
- Kırılımlar: ana endeks, sınai, mali (yalnızca kâr), hizmetler, teknoloji.
- 'tufe' alanı (çeyrek sonu TÜFE endeksi) korunur; yeni çeyrek veriler/enflasyon.json'daki aylık değişimlerle zincirlenir.
- 'bist' alanı (BIST 100 Getiri Endeksi çeyrek sonu kapanışları) bu betikle çekilmez; dosyadaki değerler korunur.
  Yeni çeyrek gelince scripts/GUNCELLEME.md'deki adımla elle eklenir.
Kullanım: python3 scripts/vap_endeks.py   (DEGISTI / GUNCEL yazar)
"""
import json, os, datetime, urllib.request, http.cookiejar

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'veriler', 'mkk-endeks.json')
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
B = 'https://mobil.vap.org.tr/MicroStrategyLibrary/api'
PRJ = '0DDECAD844A1A9163420D5A4A08847F1'
DOS = {'kar': 'C0CCE0F144B2BD6B15C3EF937A8EF3BF', 'ciro': '9932A42A4D58D30A69D8A0A66DB3C571'}
AD = {'ANA ENDEKS': 'ana', 'SINAİ': 'sinai', 'MALİ': 'mali', 'HİZMETLER': 'hizmet', 'TEKNOLOJİ': 'tekno'}


def tablo(r):
    """Çapraz tablo (satır: endeks adı, sütun: dönem) -> (dönemler, {ad: [değerler]})"""
    g = r['definition']['grid']
    if not g.get('crossTab') or g['columns'][0]['name'] != 'Dönem':
        return None
    donem = [e['formValues'][0].replace('Ç', '') for e in g['columns'][0]['elements']]
    adlar = [e['formValues'][0] for e in g['rows'][0]['elements']]
    raw = r['data']['metricValues']['raw']
    return donem, {AD[a]: [round(v, 2) for v in raw[i]] for i, a in enumerate(adlar) if a in AD}


def cek():
    op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
    H = {'Content-Type': 'application/json', 'Accept': 'application/json', 'User-Agent': UA}

    def call(m, p, body=None, h={}):
        r = urllib.request.Request(B + p, data=None if body is None else json.dumps(body).encode(), headers={**H, **h}, method=m)
        x = op.open(r, timeout=120); t = x.read().decode('utf-8', 'ignore')
        return dict(x.headers), (json.loads(t) if t.strip()[:1] in ('{', '[') else t)
    hd, _ = call('POST', '/auth/login', {'loginMode': 1, 'username': 'public', 'password': ''})
    A = {'X-MSTR-AuthToken': hd.get('X-MSTR-AuthToken') or hd.get('x-mstr-authtoken'), 'X-MSTR-ProjectID': PRJ}
    res = {}
    for k, D in DOS.items():
        _, d = call('GET', '/v2/dossiers/%s/definition' % D, h=A)
        _, ins = call('POST', '/dossiers/%s/instances' % D, {}, h=A)
        ch = d['chapters'][0]
        for v in ch['pages'][0]['visualizations']:
            _, r = call('GET', '/v2/dossiers/%s/instances/%s/chapters/%s/visualizations/%s?limit=5000' % (D, ins['mid'], ch['key'], v['key']), h=A)
            t = tablo(r)
            if t:
                res[k] = t; break
        if k not in res:
            raise SystemExit('VAP panosunda endeks tablosu bulunamadı: ' + k)
    return res


def tufe_tamamla(donem, tufe):
    """Çeyrek sonu TÜFE endeksi (2003=100 zinciri). Eksik çeyreği, bir önceki çeyreğin değerini
    veriler/enflasyon.json'daki aylık değişimlerle zincirleyerek tamamlar; ay eksikse dokunmaz."""
    try:
        enf = {r['a']: r['m'] for r in json.load(open(os.path.join(ROOT, 'veriler', 'enflasyon.json'), encoding='utf-8'))['ay']}
    except Exception:
        return tufe
    for i, d in enumerate(donem):
        if d in tufe or i == 0 or donem[i - 1] not in tufe:
            continue
        y, c = int(d[:4]), int(d[5:])
        aylar = ['%d-%02d' % (y, m) for m in range(3 * c - 2, 3 * c + 1)]
        if any(enf.get(a) is None for a in aylar):
            continue
        x = tufe[donem[i - 1]]
        for a in aylar:
            x *= 1 + enf[a] / 100
        tufe[d] = round(x, 2)
    return tufe


def main():
    res = cek()
    donem, kar = res['kar']; donem2, ciro = res['ciro']
    if donem != donem2:
        raise SystemExit('Kâr ve ciro endeksinin dönemleri uyuşmuyor: %s / %s' % (donem[-1], donem2[-1]))
    if 'ana' not in kar or 'ana' not in ciro or len(donem) < 36 or kar['ana'][0] != 100:
        raise SystemExit('Beklenmeyen veri: dönem sayısı %d' % len(donem))
    eski = json.load(open(OUT, encoding='utf-8')) if os.path.exists(OUT) else {}
    if eski.get('donem') and len(donem) < len(eski['donem']):
        raise SystemExit('Yeni veri eskisinden kısa; dosya değiştirilmedi')
    yeni = {'donem': donem, 'kar': kar, 'ciro': ciro, 'bist': eski.get('bist', {}), 'tufe': tufe_tamamla(donem, dict(eski.get('tufe', {})))}
    if all(eski.get(k) == yeni[k] for k in ('donem', 'kar', 'ciro', 'tufe')):
        print('GUNCEL', donem[-1]); return
    yeni['guncel'] = datetime.date.today().isoformat()
    json.dump(yeni, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('DEGISTI', donem[-1], 'kâr', kar['ana'][-1], 'ciro', ciro['ana'][-1])


if __name__ == '__main__':
    main()
