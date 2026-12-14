import json, re, urllib.parse, urllib.request, http.cookiejar, html
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
B='https://mobil.vap.org.tr/MicroStrategyLibrary/api'; PRJ='0DDECAD844A1A9163420D5A4A08847F1'
ids=set()
for u in ['https://www.vap.org.tr/en/mkk-profit-index','https://www.vap.org.tr/en/mkk-revenue-index','https://www.vap.org.tr/mkk-kar-endeksi','https://www.vap.org.tr/mkk-ciro-endeksi']:
    try:
        s=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA}),timeout=60).read().decode('utf-8','ignore')
    except Exception as e:
        print('SAYFA HATA',u,e); continue
    print('SAYFA',u,len(s))
    for m in set(re.findall(r'(?:src|href|data-[a-z-]+)="([^"]*(?:MicroStrategy|mobil\.vap)[^"]*)"',s)): print('  URL',html.unescape(m))
    h=set(re.findall(r'\b[0-9A-F]{32}\b',s)); print('  HEX',h); ids|=h
    t=re.sub(r'<(script|style)[^>]*>.*?</\1>','',s,flags=re.S); t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t)))
    i=t.find('Endeks'); print('  METIN',t[max(0,i-200):i+1500])
op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
H={'Content-Type':'application/json','Accept':'application/json','User-Agent':UA}
def call(m,p,body=None,h={}):
    r=urllib.request.Request(B+p,data=None if body is None else json.dumps(body).encode(),headers={**H,**h},method=m)
    x=op.open(r,timeout=90); t=x.read().decode('utf-8','ignore'); return dict(x.headers),(json.loads(t) if t.strip()[:1] in '{[' else t)
hd,_=call('POST','/auth/login',{'loginMode':1,'username':'public','password':''})
A={'X-MSTR-AuthToken':hd.get('X-MSTR-AuthToken') or hd.get('x-mstr-authtoken'),'X-MSTR-ProjectID':PRJ}
for q in ['Endeks','Kar','Kâr','Ciro','Index','Oran']:
    try:
        _,r=call('GET','/searches/results?name=%s&type=55&limit=100'%urllib.parse.quote(q),h=A)
        for o in r.get('result',[]): print('ARA',q,o.get('id'),o.get('name')); 
        if q in('Endeks','Index','Kâr','Kar','Ciro'): ids|={o['id'] for o in r.get('result',[])}
    except Exception as e: print('ARA HATA',q,e)
ids-={PRJ}
for D in sorted(ids):
    try:
        _,d=call('GET','/v2/dossiers/%s/definition'%D,h=A); _,ins=call('POST','/dossiers/%s/instances'%D,{},h=A)
    except Exception as e: print('DOS HATA',D,e); continue
    print('=== DOSYA',D,d.get('name'))
    for ch in d['chapters']:
        for pg in ch['pages']:
            for v in pg['visualizations']:
                print('--- VIZ',ch.get('name'),'/',pg.get('name'),'/',v.get('name'),v['key'])
                try:
                    _,r=call('GET','/v2/dossiers/%s/instances/%s/chapters/%s/visualizations/%s?limit=3000'%(D,ins['mid'],ch['key'],v['key']),h=A)
                    print(json.dumps(r,ensure_ascii=False)[:6000])
                except Exception as e: print('VIZ HATA',e)
