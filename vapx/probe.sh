python3 - <<'P'
import json,re,urllib.request,http.cookiejar
UA='Mozilla/5.0 Chrome/131.0'
pg=urllib.request.urlopen(urllib.request.Request('https://mobil.vap.org.tr/workspace/Fon.html',headers={'User-Agent':UA}),timeout=60).read().decode('utf-8','ignore')
PRJ=re.search(r'projectID\s*=\s*"(\w+)"',pg).group(1); DOS=re.search(r'dossierID\s*=\s*"(\w+)"',pg).group(1); print('PRJ',PRJ,'DOS',DOS)
B='https://mobil.vap.org.tr/MicroStrategyLibrary/api'
op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
H={'Content-Type':'application/json','Accept':'application/json','User-Agent':UA}
def call(m,p,body=None,h={}):
    r=urllib.request.Request(B+p,data=None if body is None else json.dumps(body).encode(),headers={**H,**h},method=m)
    try:
        x=op.open(r,timeout=90); t=x.read().decode('utf-8','ignore'); return x.status,dict(x.headers),(json.loads(t) if t.strip()[:1] in ('{','[') else t)
    except urllib.error.HTTPError as e: return e.code,{},e.read().decode('utf-8','ignore')[:300]
st,hd,_=call('POST','/auth/login',{'loginMode':1,'username':'public','password':''}); tok=hd.get('X-MSTR-AuthToken') or hd.get('x-mstr-authtoken')
A={'X-MSTR-AuthToken':tok,'X-MSTR-ProjectID':PRJ}
st,_,d=call('GET','/v2/dossiers/%s/definition'%DOS,h=A); print('def',st)
st,_,ins=call('POST','/dossiers/%s/instances'%DOS,{},h=A); print('inst',st)
for ch in d['chapters']:
    print('CHAPTER',ch['key'],ch.get('name'),'filters',[(f.get('name'),f.get('key')) for f in ch.get('filters',[])])
    for p in ch['pages']:
        print(' PAGE',p['key'],p.get('name'))
        for v in p['visualizations']:
            st,_,r=call('GET','/v2/dossiers/%s/instances/%s/chapters/%s/visualizations/%s?limit=400'%(DOS,ins['mid'],ch['key'],v['key']),h=A)
            print('  VIZ',v['key'],v.get('name'),v.get('visualizationType'),st)
            if st!=200: print('    ',str(r)[:200]); continue
            g=r['definition']['grid']; raw=r['data'].get('metricValues',{}).get('raw',[])
            print('    ROWS',[(a.get('name'),[e.get('formValues') for e in a.get('elements',[])][:40]) for a in g.get('rows',[])])
            print('    COLS',[(a.get('name'),[e.get('formValues') or e.get('name') for e in a.get('elements',[])][:40]) for a in g.get('columns',[])])
            print('    CT',g.get('crossTab'),'paging',r['data'].get('paging'),'HDRrows',str(r['data'].get('headers',{}).get('rows'))[:300])
            print('    RAW',json.dumps(raw)[:2500])
P
