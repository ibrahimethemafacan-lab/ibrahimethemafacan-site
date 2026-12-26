#!/usr/bin/env python3
"""Bekçi: sitedeki verilerin güncelliğini denetler; eskiyeni bildirir, otomatik işleri yeniden tetikler.

Çalıştırma (GitHub Actions `bekci.yml` günde üç kez çalıştırır; prompt gerekmez):
  python3 scripts/bekci.py            # denetle, veriler/durum.json yaz, gerekiyorsa iş akışı tetikle ve kayıt (issue) aç/kapat
  python3 scripts/bekci.py --yerel    # yalnız denetle ve ekrana yaz (ağ ve GitHub işlemleri yok)
  python3 scripts/bekci.py --simdi "2026-12-24 17:00"   # deneme için saati sabitle (İstanbul saati)

Yeni bir veri eklendiğinde KONTROLLER listesine bir işlev eklemek yeterlidir.
Her kontrol {ad, durum: 'tamam'|'eski'|'hata', son, beklenen, not, tetikle?} döndürür.
"""
import json, os, re, sys, urllib.request, urllib.error
from datetime import datetime, timedelta, date, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.environ.get('GITHUB_REPOSITORY', 'ibrahimethemafacan-lab/ibrahimethemafacan-site')
TOKEN = os.environ.get('GITHUB_TOKEN', '')
SITE = 'https://ibrahimethemafacan.com'
TR = timezone(timedelta(hours=3))
AYLAR = ['Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos', 'Eylül', 'Ekim', 'Kasım', 'Aralık']
YEREL = '--yerel' in sys.argv
if '--simdi' in sys.argv:
    SIMDI = datetime.strptime(sys.argv[sys.argv.index('--simdi') + 1], '%Y-%m-%d %H:%M').replace(tzinfo=TR)
else:
    SIMDI = datetime.now(TR)
BUGUN = SIMDI.date()


def oku(yol):
    with open(os.path.join(ROOT, yol), encoding='utf-8') as f:
        return json.load(f)


def gun(s):
    """'24-12-2026', '2026-12-24' ya da '24 Aralık 2026' -> date"""
    s = s.strip()
    m = re.match(r'^(\d{4})-(\d{2})-(\d{2})', s)
    if m:
        return date(int(m[1]), int(m[2]), int(m[3]))
    m = re.match(r'^(\d{2})-(\d{2})-(\d{4})', s)
    if m:
        return date(int(m[3]), int(m[2]), int(m[1]))
    m = re.match(r'^(\d{1,2}) (\S+) (\d{4})', s)
    return date(int(m[3]), AYLAR.index(m[2]) + 1, int(m[1]))


def yaz(d):
    return '%d %s %d' % (d.day, AYLAR[d.month - 1], d.year)


def tatiller():
    """Gündem takvimindeki 'Borsa İstanbul kapalı' günleri"""
    try:
        return {x['tarih'] for x in oku('gundem/takvim.json') if 'kapalı' in x['baslik'].lower() and 'borsa istanbul' in x['baslik'].lower()}
    except Exception:
        return set()


def son_isgunu(d):
    t = tatiller()
    while d.weekday() >= 5 or d.isoformat() in t:
        d -= timedelta(days=1)
    return d


def onceki_cuma(d):
    """d'den önceki (d dahil değil) son cuma"""
    d -= timedelta(days=1)
    while d.weekday() != 4:
        d -= timedelta(days=1)
    return d


def sonuc(ad, son, beklenen, nott='', tetikle=None):
    return {'ad': ad, 'durum': 'tamam' if son >= beklenen else 'eski', 'son': yaz(son), 'beklenen': yaz(beklenen),
            'not': nott, **({'tetikle': tetikle} if tetikle and son < beklenen else {})}


# --- Kontroller -----------------------------------------------------------------------------

def k_piyasa():
    # Cumartesi 09:10 görevi cuma kapanışını yazar; cumartesi 12:00'den sonra son cuma beklenir.
    son = gun(oku('scripts/data/piyasa_bazlar.json')['son_tarih'])
    c = onceki_cuma(BUGUN + timedelta(days=1))          # bugün cumaysa bugünü verir
    if (BUGUN - c).days < 1 or ((BUGUN - c).days == 1 and SIMDI.hour < 12):
        c = onceki_cuma(c)
    c = son_isgunu(c)                                   # cuma tatilse bir önceki iş günü
    return sonuc('Piyasa kapanışları (getiriler, dünya)', son, c, 'Cumartesi sabahı cuma kapanışıyla güncellenir (Claude görevi).')


def k_tcmb():
    # Perşembe 14:30'da bir önceki cumanın haftası açıklanır.
    son = gun(oku('veriler/tcmb-haftalik.json')['w'][-1]['d'])
    c = onceki_cuma(BUGUN)
    # c'nin haftası, c'den sonraki perşembe 16:00'dan itibaren beklenir
    persembe = c + timedelta(days=6)
    if SIMDI < datetime(persembe.year, persembe.month, persembe.day, 16, 0, tzinfo=TR):
        c = onceki_cuma(c)
    return sonuc('TCMB haftalık (yabancı işlemleri, rezerv, para arzı)', son, c,
                 'Perşembe 14:30 açıklanır; GitHub işi günceller.', 'tcmb-haftalik.yml')


def k_kredi():
    # TCMB haftalık verileriyle aynı takvim: perşembe açıklanır, bir önceki cumanın haftası
    son = gun(oku('veriler/krediler.json')['d'][-1])
    r = k_tcmb()
    return sonuc('Krediler (faizler, takip oranları)', son, gun(r['beklenen']), 'Perşembe 14:30 açıklanır; GitHub işi günceller.', 'tcmb-haftalik.yml')


def k_vap():
    son = gun(oku('veriler/vap-yatirimci.json')['guncel'])
    return sonuc('MKK yatırımcı sayıları', son, BUGUN - timedelta(days=1), 'Her gün iki kez GitHub işi günceller.', 'vap-yatirimci.yml')


def k_geri_alim():
    son = gun(oku('hisseler/geri-alim.json')['asof'])
    # 10:00 ve 20:00 görevleri; son iş gününden bir gün gecikmeye kadar hoşgörü
    b = son_isgunu(BUGUN) if SIMDI.hour >= 12 or BUGUN.weekday() >= 5 else son_isgunu(BUGUN - timedelta(days=1))
    return sonuc('Geri alımlar', son, b, 'Günde iki kez KAP taranır (Claude görevi).')


def k_gundem():
    t = oku('gundem/takvim.json')
    esik = (BUGUN - timedelta(days=1)).isoformat()   # dün ve öncesi sonuçlanmış olmalı (23:13 görevi)
    eksik = [x for x in t if x['tarih'] < esik and not x.get('sonuc') and 'kapalı' not in x['baslik'].lower()]
    ileri = [x for x in t if x['tarih'] >= BUGUN.isoformat()]
    r = {'ad': 'Gündem takvimi', 'durum': 'tamam', 'son': '%d gelecek madde' % len(ileri), 'beklenen': 'geçmiş maddelerde sonuç cümlesi',
         'not': 'Geçen maddelere her gece sonuç yazılır (Claude görevi).'}
    if eksik:
        r['durum'] = 'eski'
        r['not'] = 'Sonucu yazılmamış: ' + '; '.join('%s %s' % (x['tarih'], x['baslik'][:50]) for x in eksik[:5])
    elif len(ileri) < 5:
        r['durum'] = 'eski'
        r['not'] = 'Takvimde 5\'ten az gelecek madde kaldı; pazartesi görevi çalışmamış olabilir.'
    return r


def k_enflasyon():
    # TÜİK ayın 3'ünde (hafta sonuna gelirse izleyen iş günü) 10:00'da önceki ayı açıklar; 6'sının sonuna kadar süre tanınır.
    a = oku('veriler/enflasyon.json')['ay'][-1]['a']
    son = date(int(a[:4]), int(a[5:7]), 1)
    ilk = BUGUN.replace(day=1)
    onceki = (ilk - timedelta(days=1)).replace(day=1)
    beklenen = onceki if BUGUN.day >= 7 else (onceki - timedelta(days=1)).replace(day=1)
    r = sonuc('Enflasyon (TÜFE)', son, beklenen, 'Ayın 3\'ünde açıklanır (Claude görevi).')
    r['son'], r['beklenen'] = '%s %d' % (AYLAR[son.month - 1], son.year), '%s %d' % (AYLAR[beklenen.month - 1], beklenen.year)
    return r


KONTROLLER = [k_piyasa, k_tcmb, k_kredi, k_vap, k_geri_alim, k_gundem, k_enflasyon]


# --- GitHub ve site ---------------------------------------------------------------------------

def gh(yol, veri=None, yontem=None):
    istek = urllib.request.Request('https://api.github.com/repos/%s%s' % (REPO, yol), method=yontem or ('POST' if veri is not None else 'GET'),
                                   data=json.dumps(veri).encode() if veri is not None else None,
                                   headers={'Authorization': 'Bearer ' + TOKEN, 'Accept': 'application/vnd.github+json', 'User-Agent': 'bekci'})
    with urllib.request.urlopen(istek, timeout=30) as r:
        g = r.read()
        return json.loads(g) if g else {}


def k_yayin():
    """Canlı sitedeki veri dosyası depodakiyle aynı mı (yayın takılmış mı)?"""
    r = {'ad': 'Yayın (canlı site)', 'durum': 'tamam', 'son': '', 'beklenen': '', 'not': 'Depodaki son hâl sitede olmalı.'}
    try:
        with urllib.request.urlopen(urllib.request.Request(SITE + '/veriler/vap-yatirimci.json?b=%d' % SIMDI.timestamp(), headers={'User-Agent': 'bekci'}), timeout=30) as c:
            canli = json.loads(c.read())['guncel']
        depo = oku('veriler/vap-yatirimci.json')['guncel']
        r['son'], r['beklenen'] = canli, depo
        if gun(canli) < gun(depo) - timedelta(days=1):
            r['durum'], r['not'] = 'eski', 'Canlı site depodan geride; yayın (pages) işi takılmış olabilir.'
    except Exception as e:
        r['durum'], r['not'] = 'hata', 'Siteye ulaşılamadı: %s' % str(e)[:120]
    return r


def k_isler():
    """Son 3 günde başarısız olan GitHub işleri"""
    r = {'ad': 'GitHub işleri', 'durum': 'tamam', 'son': '', 'beklenen': '', 'not': 'Son 3 günde başarısız iş yok.'}
    try:
        esik = (SIMDI - timedelta(days=3)).astimezone(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
        kosular = gh('/actions/runs?per_page=60&created=%%3E%s' % esik)['workflow_runs']
        son = {}
        for k in kosular:                      # en yeni önce gelir; iş başına en son koşu
            son.setdefault(k['name'], k)
        kotu = [a for a, k in son.items() if k['conclusion'] == 'failure' and a != 'Bekçi']
        if kotu:
            r['durum'], r['not'] = 'hata', 'Son koşusu başarısız: ' + ', '.join(kotu)
    except Exception as e:
        r['not'] = 'İş listesi okunamadı: %s' % str(e)[:100]
    return r


def tetikle(dosya):
    try:
        gh('/actions/workflows/%s/dispatches' % dosya, {'ref': 'main'})
        return True
    except Exception as e:
        print('tetikleme hatası', dosya, e)
        return False


def kayit(sorunlar, metin):
    """Açık 'Bekçi' kaydını (issue) günceller; sorun yoksa kapatır. Yeni kayıt e-posta/bildirim olarak düşer."""
    acik = [i for i in gh('/issues?state=open&labels=bekci&per_page=10') if 'pull_request' not in i]
    if not sorunlar:
        for i in acik:
            gh('/issues/%d/comments' % i['number'], {'body': 'Hepsi güncel. Kayıt kapatıldı. (%s)' % SIMDI.strftime('%d.%m %H:%M')})
            gh('/issues/%d' % i['number'], {'state': 'closed'}, 'PATCH')
        return
    baslik = 'Bekçi: ' + ', '.join(s['ad'].split(' (')[0] for s in sorunlar)[:110]
    if acik:
        i = acik[0]
        if i['title'] != baslik:               # durum değiştiyse yorum düş (yeni bildirim)
            gh('/issues/%d' % i['number'], {'title': baslik, 'body': metin}, 'PATCH')
            gh('/issues/%d/comments' % i['number'], {'body': metin})
    else:
        gh('/issues', {'title': baslik, 'body': metin, 'labels': ['bekci']})


def main():
    liste = []
    for k in KONTROLLER:
        try:
            liste.append(k())
        except Exception as e:
            liste.append({'ad': k.__name__, 'durum': 'hata', 'son': '', 'beklenen': '', 'not': 'Kontrol çalışmadı: %s' % str(e)[:120]})
    if not YEREL:
        liste += [k_yayin(), k_isler()]
        for s in liste:
            if s.get('tetikle'):
                ok = tetikle(s['tetikle'])
                s['not'] += ' Bekçi işi yeniden tetikledi.' if ok else ' Yeniden tetikleme başarısız.'
    sorunlar = [s for s in liste if s['durum'] != 'tamam']
    for s in liste:
        print('%-6s %-48s son: %-22s beklenen: %-22s %s' % (s['durum'].upper(), s['ad'], s['son'], s['beklenen'], s['not'] if s['durum'] != 'tamam' else ''))
    cikti = {'denetim': SIMDI.strftime('%d-%m-%Y %H:%M'), 'sorun': len(sorunlar), 'k': [{a: b for a, b in s.items() if a != 'tetikle'} for s in liste]}
    if YEREL:
        return
    yol = os.path.join(ROOT, 'veriler', 'durum.json')
    eski = None
    if os.path.exists(yol):
        eski = json.load(open(yol, encoding='utf-8'))
    # yalnız içerik değiştiyse yaz (her denetimde yayın tetiklenmesin); günde bir kez saat damgası yenilenir
    if not eski or eski.get('k') != cikti['k'] or eski.get('denetim', '')[:10] != cikti['denetim'][:10]:
        json.dump(cikti, open(yol, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    metin = 'Denetim: %s (İstanbul)\n\n' % SIMDI.strftime('%d.%m.%Y %H:%M') + '\n'.join(
        '- **%s** — son: %s, beklenen: %s. %s' % (s['ad'], s['son'], s['beklenen'], s['not']) for s in sorunlar)
    if TOKEN:
        try:
            kayit(sorunlar, metin + '\n\nDurum sayfası: %s/yonetim/' % SITE)
        except Exception as e:
            print('kayıt hatası', e)


if __name__ == '__main__':
    main()
