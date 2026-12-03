"""Hap notlar: scripts/hap/<slug>.md -> calisma-masasi/<slug>/hap-not/index.html
Kullanım: python3 scripts/hap/build.py [slug ...]   (boşsa hepsi)
md başı:  ---\nders: Ders adı\nlisans: Düzey 3, Türev\n---
Kutular:  ::: ezber Başlık\n...\n:::   (ezber | tuzak | formul)"""
import re,sys,os,glob,subprocess,html,markdown
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
TPL=open(os.path.join(ROOT,'calisma-masasi/spl-sinavlari/index.html'),encoding='utf-8').read()
KUTU={'ezber':'Ezberle','tuzak':'Sınav tuzağı','formul':'Formül'}
CSS='''<style>
.hap{max-width:46rem}
.hap h1{margin-bottom:.4rem}
.hap .hap-meta{font-family:var(--sans);font-size:14px;color:var(--muted);margin:0 0 1rem}
.hap .hap-bar{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 1.6rem}
.hap .hap-bar a,.hap .hap-bar button{font:600 14px var(--sans);height:38px;padding:0 14px;border-radius:8px;border:1px solid var(--rule);background:var(--panel);color:var(--ink);text-decoration:none;display:inline-flex;align-items:center;cursor:pointer}
.hap .hap-bar button{background:var(--navy);border-color:var(--navy);color:#fff}
:root[data-theme="dark"] .hap .hap-bar button{color:#06101F}
.hap .toc{font-family:var(--sans);font-size:14px;border:1px solid var(--rule);border-radius:12px;padding:12px 16px;list-style:none;margin:0 0 2rem;background:var(--panel);columns:2 16rem;column-gap:2rem}
.hap .toc li{margin:3px 0;break-inside:avoid}
.hap .toc a{color:var(--ink);text-decoration:none}
.hap .toc a:hover{color:var(--accent)}
.hap h2{font-family:var(--sans);font-size:1.15rem;font-weight:600;color:var(--navy);border-top:2px solid var(--navy);padding-top:.7rem;margin:2.2rem 0 .8rem;scroll-margin-top:1rem}
.hap h3{font-family:var(--sans);font-size:1rem;font-weight:600;margin:1.4rem 0 .4rem}
.hap p,.hap li{font-size:1rem;line-height:1.6}
.hap ul,.hap ol{padding-left:1.25rem;margin:.4rem 0 .9rem}
.hap li{margin:.25rem 0}
.hap strong{font-weight:600}
.hap table{width:100%;border-collapse:collapse;font-family:var(--sans);font-size:14px;margin:.6rem 0 1.1rem;font-variant-numeric:tabular-nums}
.hap th,.hap td{text-align:left;vertical-align:top;padding:6px 8px;border-bottom:1px solid var(--rule)}
.hap thead th{font-weight:600;color:var(--muted);border-bottom:1px solid var(--ink)}
.hap .tw{overflow-x:auto}
.hap .box{border:1px solid var(--rule);border-left:3px solid var(--navy);border-radius:8px;background:var(--panel);padding:10px 14px;margin:.9rem 0 1.1rem;font-family:var(--sans);font-size:14.5px}
.hap .box p,.hap .box li{font-size:14.5px;line-height:1.55}
.hap .box>b{display:block;font-size:12px;font-weight:600;color:var(--navy);margin-bottom:4px}
.hap .box.tuzak{border-left-color:#C0392B}.hap .box.tuzak>b{color:#C0392B}
.hap .box.formul{border-left-color:#0E8F7E}.hap .box.formul>b{color:#0E8F7E}
.hap .box ul{margin:.2rem 0}
.hap .son{font-family:var(--sans);font-size:13px;color:var(--muted);border-top:1px solid var(--rule);padding-top:1rem;margin-top:2.5rem}
@media print{
  @page{size:A4;margin:14mm 15mm 16mm}
  .site-head,.site-foot,.hap .hap-bar,.hap .calc-note,.gc-sayac,.theme-toggle{display:none!important}
  body{background:#fff!important;color:#000}
  .wrap{max-width:none;padding:0}
  .hap{max-width:none}
  .hap h1{font-size:20pt;margin-top:0}
  .hap p,.hap li{font-size:10.2pt;line-height:1.42}
  .hap li{margin:1.5pt 0}
  .hap th,.hap td{padding:3pt 5pt}
  .hap .box{padding:6pt 9pt;margin:6pt 0 8pt}
  .hap table,.hap .box,.hap .box p,.hap .box li{font-size:9pt}
  .hap h2{font-size:12.5pt;margin:12pt 0 5pt;padding-top:5pt;break-after:avoid}
  .hap h3{font-size:11pt;break-after:avoid}
  .hap .box,.hap tr{break-inside:avoid}
  .hap .toc{columns:2;font-size:9.5pt}
  .hap a{color:inherit;text-decoration:none}
}
</style>'''
def kutular(t):
    def f(m):
        k,bas,ic=m.group(1),(m.group(2) or '').strip(),m.group(3)
        return f'<div class="box {k}" markdown="1">\n<b>{html.escape(bas or KUTU[k])}</b>\n\n{ic}\n</div>'
    return re.sub(r'^::: (ezber|tuzak|formul) ?(.*?)\n(.*?)\n:::\s*$',f,t,flags=re.S|re.M)
def slugify(s):
    tr=str.maketrans('çğıöşüÇĞİÖŞÜ','cgiosuCGIOSU'); return re.sub(r'[^a-z0-9]+','-',s.translate(tr).lower()).strip('-')
def build(slug):
    src=open(os.path.join(ROOT,'scripts/hap',slug+'.md'),encoding='utf-8').read()
    fm,body=re.match(r'---\n(.*?)\n---\n(.*)',src,re.S).groups()
    meta=dict(l.split(': ',1) for l in fm.strip().split('\n'))
    ders=meta['ders']; wc=len(re.sub(r'<[^>]+>|[#|:*-]',' ',body).split())
    h=markdown.markdown(kutular(body),extensions=['tables','md_in_html','sane_lists'])
    toc=[]
    def hid(m):
        t=re.sub(r'<[^>]+>','',m.group(1)); i=slugify(t); toc.append((i,t)); return f'<h2 id="{i}">{m.group(1)}</h2>'
    h=re.sub(r'<h2>(.*?)</h2>',hid,h)
    h=re.sub(r'<table>(.*?)</table>',r'<div class="tw"><table>\1</table></div>',h,flags=re.S)
    dk=max(5,round(wc/200/5)*5)
    title=f'{ders} — Hap Not'
    desc=f'{ders} dersi için sınavdan önce okumalık hap not: en çok sorulan konular, ezber noktaları ve sınav tuzakları.'
    url=f'https://ibrahimethemafacan.com/calisma-masasi/{slug}/hap-not/'
    main=f'''<main class="wrap">
    <article class="prose hap">
      <p class="calc-note"><a href="/calisma-masasi/{slug}/">← {html.escape(ders)} sınav defteri</a></p>
      <h1>{html.escape(ders)}: hap not</h1>
      <p class="hap-meta">Sınavdan önce okumalık özet · {html.escape(meta.get('lisans',''))} · yaklaşık {dk} dakika</p>
      <div class="hap-bar"><button type="button" onclick="window.print()">PDF olarak kaydet</button><a href="/calisma-masasi/{slug}/">Sınav defterine dön</a></div>
      <ol class="toc">{''.join(f'<li><a href="#{i}">{t}</a></li>' for i,t in toc)}</ol>
{h}
      <p class="son">Bu not, sitedeki {html.escape(ders)} sınav defterinin özetidir; ayrıntı ve sorular için deftere dönün. Mevzuattaki tutar ve oranlar değişebilir, sınavdan önce güncel düzenlemeyi kontrol edin.</p>
    </article>
  </main>'''
    p=TPL
    p=re.sub(r'<!-- seo:start -->.*?<!-- seo:end -->\n?','',p,flags=re.S)
    p=re.sub(r'<title>.*?</title>',f'<title>{html.escape(title)} — İbrahim Ethem Afacan</title>',p)
    p=re.sub(r'(<meta (?:name="description"|property="og:description"|name="twitter:description") content=")[^"]*',lambda m:m.group(1)+html.escape(desc),p)
    p=re.sub(r'(<meta (?:property="og:title"|name="twitter:title") content=")[^"]*',lambda m:m.group(1)+html.escape(title),p)
    p=p.replace('https://ibrahimethemafacan.com/calisma-masasi/spl-sinavlari/',url)
    p=re.sub(r'<main class="wrap">.*?</main>',lambda m:main,p,flags=re.S)
    p=p.replace('</head>',CSS+'\n</head>',1)
    out=os.path.join(ROOT,'calisma-masasi',slug,'hap-not'); os.makedirs(out,exist_ok=True)
    open(os.path.join(out,'index.html'),'w',encoding='utf-8').write(p)
    print(slug,wc,'kelime')
if __name__=='__main__':
    sl=sys.argv[1:] or [os.path.basename(f)[:-3] for f in sorted(glob.glob(os.path.join(ROOT,'scripts/hap/*.md')))]
    for s in sl: build(s)
    subprocess.run([sys.executable,os.path.join(ROOT,'scripts/seo.py')],check=False,stdout=subprocess.DEVNULL)
