cd vapx/out
python3 - <<'P'
import json,urllib.request
B='https://mobil.vap.org.tr/MicroStrategyLibrary/api'; PRJ='0DDECAD844A1A9163420D5A4A08847F1'
import http.cookiejar
op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
H={'Content-Type':'application/json','Accept':'application/json','User-Agent':'Mozilla/5.0 Chrome/131.0'}
def call(m,p,body=None,h={}):
    r=urllib.request.Request(B+p,data=None if body is None else json.dumps(body).encode(),headers={**H,**h},method=m)
    try:
        x=op.open(r,timeout=60); t=x.read().decode('utf-8','ignore'); return x.status,dict(x.headers),(json.loads(t) if t.strip().startswith(('{','[')) else t)
    except urllib.error.HTTPError as e: return e.code,{},e.read().decode('utf-8','ignore')[:400]
    except Exception as e: return 'HATA',{},str(e)[:300]
st,hd,_=call('POST','/auth/login',{"loginMode":1,"username":"public","password":""}); tok=hd.get('X-MSTR-AuthToken') or hd.get('x-mstr-authtoken'); print('login',st,bool(tok))
A={'X-MSTR-AuthToken':tok or '','X-MSTR-ProjectID':PRJ}
out={}
for name,did in (('Yatirimci','6828FCA44A59C19B812F5A9D39C5556B'),):
    st,_,d=call('GET',f'/v2/dossiers/{did}/definition',h=A); print('def',st)
    if st!=200: print(d); continue
    st,_,ins=call('POST',f'/dossiers/{did}/instances',{},h=A); print('inst',st, ins if st not in(200,201) else ''); iid=ins.get('mid') if isinstance(ins,dict) else None
    for ch in d.get('chapters',[]):
        print('CHAPTER',ch.get('key'),ch.get('name'))
        for pg in ch.get('pages',[]):
            print('  PAGE',pg.get('key'),pg.get('name'))
            for v in pg.get('visualizations',[]):
                print('     VIZ',v.get('key'),v.get('name'),v.get('visualizationType'))
                if not iid: continue
                st,_,r=call('GET',f"/v2/dossiers/{did}/instances/{iid}/chapters/{ch['key']}/visualizations/{v['key']}?limit=2000",h=A)
                if st!=200: print('        ->',st,str(r)[:200]); continue
                g=r.get('definition',{}).get('grid',{}); data=r.get('data',{})
                rows=[[ (a.get('name'),len(a.get('elements',[]))) for a in g.get('rows',[])]]; cols=[(a.get('name'),[m.get('name') for m in a.get('elements',[])][:8]) for a in g.get('columns',[])]
                print('        rows',rows,'cols',cols,'paging',data.get('paging'))
                out[f"{pg.get('name')}|{v.get('name')}|{v['key']}"]=r
for k,r in out.items():
    g=r['definition']['grid']; mv=r['data'].get('metricValues',{}).get('raw'); print('#####',k)
    print('ROWS',[[e.get('formValues') for e in a.get('elements',[])] for a in g.get('rows',[])])
    print('COLS',[[e.get('formValues') or e.get('name') for e in a.get('elements',[])] for a in g.get('columns',[])])
    print('CT',g.get('crossTab'),'HDR',r['data'].get('headers')); print('RAW',mv)
P

