import json, urllib.request, http.cookiejar
UA='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
B='https://mobil.vap.org.tr/MicroStrategyLibrary/api'; PRJ='0DDECAD844A1A9163420D5A4A08847F1'
op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
H={'Content-Type':'application/json','Accept':'application/json','User-Agent':UA}
def call(m,p,body=None,h={}):
    r=urllib.request.Request(B+p,data=None if body is None else json.dumps(body).encode(),headers={**H,**h},method=m)
    x=op.open(r,timeout=120); t=x.read().decode('utf-8','ignore'); return dict(x.headers),(json.loads(t) if t.strip()[:1] in ('{','[') else t)
hd,_=call('POST','/auth/login',{'loginMode':1,'username':'public','password':''})
A={'X-MSTR-AuthToken':hd.get('X-MSTR-AuthToken') or hd.get('x-mstr-authtoken'),'X-MSTR-ProjectID':PRJ}
out={}
for ad,D in [('kar','C0CCE0F144B2BD6B15C3EF937A8EF3BF'),('ciro','9932A42A4D58D30A69D8A0A66DB3C571')]:
    _,d=call('GET','/v2/dossiers/%s/definition'%D,h=A); _,ins=call('POST','/dossiers/%s/instances'%D,{},h=A)
    o=out[ad]={'def':d,'viz':{}}
    for ch in d['chapters']:
        for pg in ch['pages']:
            for v in pg['visualizations']:
                k='%s|%s|%s|%s'%(ch.get('name'),pg.get('name'),v.get('name'),v['key']); print(ad,k)
                try:
                    _,r=call('GET','/v2/dossiers/%s/instances/%s/chapters/%s/visualizations/%s?limit=5000'%(D,ins['mid'],ch['key'],v['key']),h=A); o['viz'][k]=r
                except Exception as e: o['viz'][k]={'HATA':str(e)}; print('  HATA',e)
json.dump(out,open('kesif.json','w'),ensure_ascii=False)
