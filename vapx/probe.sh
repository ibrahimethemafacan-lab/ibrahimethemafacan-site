cd vapx/out; rm -f p_*.html
python3 - <<'P'
import re,urllib.request,urllib.parse
UA={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36','Referer':'https://www.vap.org.tr/'}
def get(u):
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40); return r.status,r.read().decode('utf-8','ignore')
    except Exception as e: return 'HATA '+str(e)[:200],''
for pg in ('Yatirimci','Yerliyabanci'):
    base=f'https://mobil.vap.org.tr/workspace/{pg}.html'
    st,s=get(base); print('=====',pg,st,len(s)); print(s[:2500])
    srcs=re.findall(r'<script[^>]+src="([^"]+)"',s); print('SCRIPTS',srcs)
    inl=[x for x in re.findall(r'<script(?![^>]*src)[^>]*>(.*?)</script>',s,re.S) if len(x)>50]
    for x in inl: print('INLINE',len(x)); print(x[:6000])
    for sr in srcs:
        u=urllib.parse.urljoin(base,sr)
        if 'vap.org.tr' not in u: continue
        st,j=get(u); print('--JS',u,st,len(j))
        for m in re.finditer(r'(\$\.ajax|\$\.get|\$\.post|getJSON|fetch\(|XMLHttpRequest|\.json|\.csv|url\s*:)',j):
            print('   ',j[max(0,m.start()-120):m.start()+260].replace('\n',' '))
P
