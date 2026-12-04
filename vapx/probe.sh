UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
cd vapx/out
for p in "" uyruk-bazinda-yatirimci-sayilari yerli-yabanci-pay-senedi-analizi fon-turleri-bazinda-degisim; do curl -sL -m 40 -A "$UA" -o "p_${p:-ana}.html" "https://www.vap.org.tr/$p"; done
python3 - <<'P'
import re,glob,html,json
for f in sorted(glob.glob('p_*.html')):
    s=open(f,encoding='utf-8',errors='ignore').read()
    print('=====',f,len(s))
    print('iframe:',re.findall(r'<iframe[^>]+src="([^"]+)"',s)[:10])
    m=re.search(r'<script type="application/json" data-drupal-selector="drupal-settings-json">(.*?)</script>',s,re.S)
    if m:
        d=json.loads(m.group(1)); print('settings keys:',list(d.keys())); 
        for k,v in d.items():
            j=json.dumps(v,ensure_ascii=False)
            if k not in('path','pluralDelimiter','ajaxPageState','cookies','user','suppressDeprecationErrors'): print(' ',k,len(j),j[:1500])
    print('script inline veri:',[x[:300] for x in re.findall(r'<script(?![^>]*src)[^>]*>(.*?)</script>',s,re.S) if re.search(r'\d{6,}|series|data',x)][:6])
    t=re.sub(r'<(script|style)[^>]*>.*?</\1>','',s,flags=re.S); t=html.unescape(re.sub(r'<[^>]+>','\n',t)); t=re.sub(r'\n\s*\n+','\n',t)
    i=t.find('Yatırımcı'); print('--- metin:'); print(t[:200] if f!='p_ana.html' else ''); print(t[max(0,i-300):i+3500])
P
