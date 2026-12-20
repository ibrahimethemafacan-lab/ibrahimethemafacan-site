#!/usr/bin/env python3
"""Piyasa Gündemi üreticisi.

Tek veri kaynağı: gundem/akis.json (en yeni en üstte). Her öğe:
  kısa haber: {"tarih": "2026-11-03", "tur": "kisa", "etiket": "Makro", "baslik": "tek satır başlık", "metin": "…(HTML)"}
  yazı:       {"tarih": "2026-10-28", "tur": "yazi", "etiket": "Mevzuat", "url": "/gundem/….html",
               "baslik": "…", "ozet": "…"}

İkinci kaynak: gundem/takvim.json (önümüzdeki gelişmeler). Her öğe:
  {"tarih": "2027-01-21", "saat": "14:00", "baslik": "…", "etiket": "Türkiye", "not": "…", "url": "…", "onemli": true}
  "liste": false verilirse kayıt yalnızca takvim ızgarasında görünür, listede görünmez (çok günlü tatillerin 2. ve 3. günleri).
  Tarihi geçen kayıtlar takvimde gri noktayla kalır; ne olduğu "sonuc" alanına tek kısa cümleyle yazılır
  (gün açılınca başlığın altında görünür). Listede (Önümüzde) yalnızca tarihi gelmemiş kayıtlar görünür.

Çalıştırınca:
  1) index.html içindeki Piyasa Gündemi bölümünü (önümüzdeki gelişmeler + son yazı + mini takvim) yeniden yazar,
  2) gundem/index.html (takvim, önümüzde ne var, yazılar, geride kalanlar) sayfasını üretir.
Kullanım: python3 scripts/gundem.py
"""
import json, os, re, html, datetime

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AYLAR = ['Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos', 'Eylül', 'Ekim', 'Kasım', 'Aralık']
ANA_SAYI = 2  # ana sayfada gösterilecek en yeni kayıt sayısı
IKON = ('<svg class="brief-ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 8a5 5 0 0 0-5 5v3h10v-3a5 5 0 0 0-5-5Z" '
        'fill="#D64545"/><rect x="5" y="16.4" width="14" height="2.6" rx="1.3" fill="#A33A2E"/><path d="M12 5V2.8M5.6 7.2 4 '
        '5.6M18.4 7.2 20 5.6" stroke="#D64545" stroke-width="1.8" stroke-linecap="round"/></svg>')


def tr_tarih(d):
    y, a, g = map(int, d.split('-'))
    return f'{g} {AYLAR[a - 1]} {y}'


AYK = ['Oca', 'Şub', 'Mar', 'Nis', 'May', 'Haz', 'Tem', 'Ağu', 'Eyl', 'Eki', 'Kas', 'Ara']

CSS = """<style>
    .tk-g{font-family:var(--sans);font-size:.74rem;font-weight:800;letter-spacing:.05em;text-transform:uppercase;color:var(--muted);margin:1.3rem 0 .2rem}
    .tk-l{list-style:none;margin:0;padding:0;border-top:1px solid var(--rule)}
    .tk-r{display:grid;grid-template-columns:3.2rem minmax(0,1fr) auto;gap:.9rem;align-items:center;padding:.7rem 0;border-bottom:1px solid var(--rule);font-family:var(--sans)}
    .tk-d{text-align:center;line-height:1.05}
    .tk-d b{display:block;font-size:1.35rem;font-weight:800;color:var(--ink)}
    .tk-d span{font-size:.68rem;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:var(--muted)}
    .tk-t{margin:0;font-size:.97rem;font-weight:650;color:var(--ink);line-height:1.35}
    .tk-t a{color:inherit;text-decoration:underline;text-decoration-color:var(--rule);text-underline-offset:3px}
    .tk-a{margin:.15rem 0 0;font-size:.8rem;color:var(--muted)}
    .tk-e{font-size:.7rem;font-weight:700;padding:.2rem .55rem;border-radius:999px;border:1px solid var(--rule);color:var(--muted);white-space:nowrap}
    .tk-on .tk-d b{color:var(--accent)} .tk-on .tk-t{font-weight:800}
    .tk-bos{font-family:var(--sans);color:var(--muted);padding:.8rem 0;margin:0}
    .gd2 h2{font-family:var(--sans);font-size:1.15rem;margin:2.4rem 0 .2rem}
    .gd2 .lede{color:var(--muted);font-family:var(--sans);font-size:.92rem;margin:0 0 .6rem}
    .gd2-w{display:grid;grid-template-columns:19rem minmax(0,1fr);gap:2.5rem;align-items:start;margin-top:1.5rem}
    .gd2-w>*{min-width:0} .gd2-w section>h2:first-child{margin-top:.2rem}
    @media (max-width:860px){.gd2-w{grid-template-columns:1fr;gap:.5rem}}
    .tk-cal .cal-g button.var i span{background:#9AA5B8} .tk-cal .cal-g button.var i span.g{background:var(--accent)} .tk-cal .cal-g button.var i span.y{background:#E0A100}
    .tk-cal .cal-g button.sec{background:var(--accent)!important;color:#fff!important;outline:0!important} .tk-cal .cal-g button.sec i span{background:#fff!important}
    .tk-cal .cal-lg span::before{background:#9AA5B8} .tk-cal .cal-lg span.g::before{background:var(--accent)} .tk-cal .cal-lg span.y::before{background:#E0A100}
    #tk-gun{margin-top:.9rem;padding-top:.8rem;border-top:1px solid var(--rule);font-family:var(--sans)}
    #tk-gun .tk-gh{margin:0 0 .4rem;font-size:.8rem;font-weight:800;display:flex;justify-content:space-between} #tk-gun .tk-gh a{color:var(--accent);cursor:pointer}
    #tk-gun ul{margin:0;padding-left:1.1rem;font-size:.86rem;line-height:1.4} #tk-gun li{margin:.3rem 0} #tk-gun small{color:var(--muted);font-weight:700} #tk-gun .tk-sn{display:block;color:var(--muted);margin-top:.15rem}
    .yzl{display:grid;grid-template-columns:repeat(auto-fill,minmax(17rem,1fr));gap:1rem;margin-top:.6rem}
    .yz{display:block;padding:1.1rem 1.2rem;border:1px solid var(--rule);border-radius:14px;background:var(--panel);text-decoration:none;color:var(--ink);font-family:var(--sans)}
    .yz small{color:var(--muted);font-size:.74rem;font-weight:700} .yz b{display:block;font-size:1.05rem;margin:.35rem 0 .3rem;line-height:1.3}
    .yz p{margin:0 0 .6rem;font-size:.86rem;color:var(--muted);line-height:1.45} .yz span{font-size:.82rem;font-weight:700;color:var(--accent)}
    .gc{border-bottom:1px solid var(--rule);font-family:var(--sans)} .gc>summary{cursor:pointer;padding:.8rem 0;font-weight:800;font-size:.95rem}
    .gc-l{border-top:0} .gc-l>li:last-child .tk-r{border-bottom:0} .gc-l .tk-t{font-weight:500;font-size:.9rem} .gc-l .tk-d b{font-size:1.05rem}
    .gc-l details>summary{list-style:none;cursor:pointer} .gc-l details>summary::-webkit-details-marker{display:none}
    .gc-l details[open]>summary .tk-t{font-weight:700}
    .gc-d{padding:.2rem 0 1rem 4.1rem;border-bottom:1px solid var(--rule)} .gc-d .note-text{margin:0;font-size:.92rem}
    @media (max-width:560px){.tk-r{grid-template-columns:2.6rem minmax(0,1fr);gap:.7rem}.tk-e{display:none}.gc-d{padding-left:0}}
  </style>
"""

# Ortak JS: bugünün tarihi, tarih biçimi, önümüzdeki gelişme satırı ve gruplama
JS_ORTAK = ('var AY=' + json.dumps(AYLAR, ensure_ascii=False) + ',AYK=' + json.dumps(AYK, ensure_ascii=False)
            + ',GUN=["Pazar","Pazartesi","Salı","Çarşamba","Perşembe","Cuma","Cumartesi"];'
            'var bg=new Date(),BS=bg.getFullYear()+"-"+String(bg.getMonth()+1).padStart(2,"0")+"-"+String(bg.getDate()).padStart(2,"0");'
            'function esc(t){return String(t).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",\'"\':"&quot;"}[c];});}'
            'function trT(d){var p=d.split("-");return (+p[2])+" "+AY[+p[1]-1]+" "+p[0];}'
            'function gunFark(d){return Math.round((new Date(d+"T12:00:00")-new Date(BS+"T12:00:00"))/864e5);}'
            'function grup(d){var f=gunFark(d);if(f<=7)return "Bu hafta";if(d.slice(0,7)===BS.slice(0,7))return AY[+d.slice(5,7)-1]+" sonuna kadar";'
            'return AY[+d.slice(5,7)-1]+" "+d.slice(0,4);}'
            'function ayIleri(k){var y=+k.slice(0,4),m=+k.slice(5,7)+1;if(m>12){m=1;y++;}return y+"-"+(m<10?"0":"")+m;}'
            'function satir(e){var dt=new Date(e.tarih+"T12:00:00"),y=e.tarih.slice(0,4)!==BS.slice(0,4)?" "+e.tarih.slice(0,4):"";'
            'var alt=[GUN[dt.getDay()]+(e.saat?" "+e.saat:""),e.not].filter(Boolean).join(" · ");'
            'return \'<li class="tk-r\'+(e.onemli?" tk-on":"")+\'"><div class="tk-d"><b>\'+(+e.tarih.slice(8))+"</b><span>"+AYK[+e.tarih.slice(5,7)-1]+y+"</span></div>"'
            '+\'<div class="tk-b"><p class="tk-t">\'+(e.url?\'<a href="\'+e.url+\'">\'+esc(e.baslik)+"</a>":esc(e.baslik))+\'</p><p class="tk-a">\'+esc(alt)+"</p></div>"'
            '+\'<span class="tk-e">\'+esc(e.etiket)+"</span></li>";}'
            'function onumuzde(T,n){var L=T.filter(function(e){return e.tarih>=BS&&e.liste!==false;}).sort(function(a,b){return a.tarih<b.tarih?-1:a.tarih>b.tarih?1:(a.saat||"")<(b.saat||"")?-1:1;});'
            'if(n)L=L.slice(0,n);var h="",son=null,pm;pm=BS.slice(0,7);L.forEach(function(e){var g=grup(e.tarih),m=e.tarih.slice(0,7);if(!n){for(var k=ayIleri(pm);k<m;k=ayIleri(k)){if(son)h+="</ul>";son=null;h+=\'<h3 class="tk-g">\'+AY[+k.slice(5,7)-1]+" "+k.slice(0,4)+\'</h3><p class="tk-bos">Henüz kayıt yok.</p>\';}pm=m;}if(!n&&g!==son){if(son)h+="</ul>";h+=\'<h3 class="tk-g">\'+g+\'</h3><ul class="tk-l">\';son=g;}h+=satir(e);});'
            'if(!n&&son)h+="</ul>";return h||\'<p class="tk-bos">Yakın tarihli kayıt yok.</p>\';}'
            # takvim ızgarası
            'function takvimKur(R,T,A,sec){var G={};T.forEach(function(e){var p=e.tarih<BS;(G[e.tarih]=G[e.tarih]||[]).push({t:p?"o":"g",b:e.baslik,a:p?"":(e.saat||""),u:e.url||"",s:p?(e.sonuc||""):""});});'
            'A.forEach(function(x){(G[x.tarih]=G[x.tarih]||[]).push({t:x.tur==="yazi"?"y":"o",b:x.baslik,a:"",u:x.url||""});});'
            'var aylar=Object.keys(G).map(function(d){return d.slice(0,7);}).concat([BS.slice(0,7)]).filter(function(v,i,a){return a.indexOf(v)===i;}).sort(),ay=BS.slice(0,7),gun=null;'
            '(function(){var t=[],k=aylar[0],z=aylar[aylar.length-1];for(;k<=z;k=ayIleri(k))t.push(k);aylar=t;})();'
            'var q=location.hash.slice(1);if(sec&&G[q]){gun=q;ay=q.slice(0,7);}'
            'function ciz(){var y=+ay.slice(0,4),m=+ay.slice(5,7);R.querySelector(".ct").textContent=AY[m-1]+" "+y;var i=aylar.indexOf(ay);'
            'R.querySelector(".cp").disabled=i<=0;R.querySelector(".cn").disabled=i>=aylar.length-1;'
            'var ilk=(new Date(y,m-1,1).getDay()+6)%7,n=new Date(y,m,0).getDate(),h=["Pt","Sa","Ça","Pe","Cu","Ct","Pz"].map(function(d){return \'<span class="dw">\'+d+"</span>";}).join("");'
            'for(var k=0;k<ilk;k++)h+="<span></span>";'
            'for(var g=1;g<=n;g++){var d=ay+"-"+String(g).padStart(2,"0"),x=G[d],c=(x?"var":"")+(d===BS?" bugun":"")+(d===gun?" sec":"");'
            'var dots=x?"<i>"+(x.some(function(z){return z.t==="g";})?\'<span class="g"></span>\':"")+(x.some(function(z){return z.t==="o";})?"<span></span>":"")+(x.some(function(z){return z.t==="y";})?\'<span class="y"></span>\':"")+"</i>":"";'
            'h+=\'<button type="button" class="\'+c+\'" data-d="\'+d+\'"\'+(x?\' aria-label="\'+trT(d)+", "+x.length+\' kayıt"\':\' tabindex="-1" disabled\')+">"+g+dots+"</button>";}'
            'var Gr=R.querySelector(".cal-g");Gr.innerHTML=h;Gr.querySelectorAll("button.var").forEach(function(b){b.onclick=function(){var d=b.dataset.d;'
            'if(!sec){location.href="/gundem/#"+d;return;}gun=gun===d?null:d;ciz();};});'
            'var K=R.querySelector("#tk-gun");if(K){if(!gun){K.hidden=true;}else{K.hidden=false;K.innerHTML=\'<p class="tk-gh">\'+trT(gun)+\'<a id="tk-x">Kapat</a></p><ul>\'+G[gun].map(function(x){'
            'return "<li>"+(x.a?"<small>"+x.a+"</small> ":"")+(x.u?\'<a href="\'+x.u+\'">\'+esc(x.b)+"</a>":esc(x.b))+(x.s?\'<span class="tk-sn">\'+esc(x.s)+"</span>":"")+"</li>";}).join("")+"</ul>";'
            'R.querySelector("#tk-x").onclick=function(){gun=null;ciz();};}}}'
            'R.querySelector(".cp").onclick=function(){var i=aylar.indexOf(ay);if(i>0){ay=aylar[i-1];ciz();}};'
            'R.querySelector(".cn").onclick=function(){var i=aylar.indexOf(ay);if(i<aylar.length-1){ay=aylar[i+1];ciz();}};ciz();}')

TAKVIM_HTML = ('<div class="cal-h"><button type="button" class="cp" aria-label="Önceki ay">‹</button><b class="ct"></b>'
               '<button type="button" class="cn" aria-label="Sonraki ay">›</button></div><div class="cal-g"></div>'
               '<div class="cal-lg"><span class="g">Önümüzde</span><span>Geride kalan</span><span class="y">Yazı</span></div>')


def js_veri(akis, takvim):
    A = [{'tarih': x['tarih'], 'tur': x['tur'], 'baslik': x['baslik'], 'url': x.get('url', '')} for x in akis]
    return ('var T=' + json.dumps(takvim, ensure_ascii=False).replace('</', '<\\/') + ',A='
            + json.dumps(A, ensure_ascii=False).replace('</', '<\\/') + ';')


def ana_sayfa(akis, takvim):
    p = os.path.join(KOK, 'index.html'); s = open(p, encoding='utf-8').read()
    yazi = next((x for x in akis if x['tur'] == 'yazi'), None)
    son_yazi = ''
    if yazi:
        son_yazi = (f'\n          <a class="gd-son-yazi" href="{yazi["url"]}"><small>Son yazı · {tr_tarih(yazi["tarih"])}</small>'
                    f'<b>{yazi["baslik"]}</b></a>')
    a = s.index('<section class="section" id="gundem">'); b = s.index('</section>', a) + len('</section>')
    blok = f'''<section class="section" id="gundem">
      {CSS.strip()}
      <div class="wrap series gd-home">
        <div class="series-about">
          <h2>Piyasa Gündemi</h2>
          <p>Önümüzdeki haftalarda piyasaları neler bekliyor, geride neler kaldı ve bunlar ne anlama geliyor.</p>
        </div>
        <div class="gd-latest">
          <h3 class="tk-g" style="margin-top:0">Önümüzde ne var</h3>
          <ul class="tk-l" id="gh-on"></ul>{son_yazi}
          <a class="gundem-all" href="/gundem/">Takvimin tamamı ve yazılar →</a>
        </div>
        <aside class="cal mini tk-cal" id="gd-mini" aria-label="Gündem takvimi">{TAKVIM_HTML}</aside>
      </div>
      <script>(function(){{{js_veri(akis, takvim)}{JS_ORTAK}document.getElementById("gh-on").innerHTML=onumuzde(T,4);takvimKur(document.getElementById("gd-mini"),T,A,false);}})();</script>
    </section>'''
    s = s[:a] + blok + s[b:]
    open(p, 'w', encoding='utf-8').write(s)
    return 4


def arsiv(akis, takvim):
    # şablon: ana sayfanın head + header + footer'ı
    s = open(os.path.join(KOK, 'index.html'), encoding='utf-8').read()
    head = s[:s.index('</head>')]
    head = re.sub(r'<title>.*?</title>', '<title>Piyasa Gündemi — İbrahim Ethem Afacan</title>', head, flags=re.S)
    desc = 'Önümüzdeki haftalarda piyasaları neler bekliyor: veri açıklamaları, toplantılar ve önemli tarihler; geride kalan gelişmeler ve yazılar.'
    for k in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
        head = re.sub(r'(<meta %s content=")[^"]*"' % k, r'\g<1>' + desc + '"', head)
    for k in ('property="og:title"', 'name="twitter:title"'):
        head = re.sub(r'(<meta %s content=")[^"]*"' % k, r'\g<1>Piyasa Gündemi — İbrahim Ethem Afacan"', head)
    head = head.replace('content="https://ibrahimethemafacan.com/"', 'content="https://ibrahimethemafacan.com/gundem/"')
    head = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="https://ibrahimethemafacan.com/gundem/">', head)
    hs = s.index('<header class="site-head">'); he = s.index('</header>', hs) + len('</header>')
    header = s[hs:he].replace('href="#', 'href="/#').replace('<a href="/gundem/">', '<a href="/gundem/" aria-current="page">')
    fs = s.index('<footer class="site-foot">'); fe = s.index('</footer>', fs) + len('</footer>')
    footer = s[fs:fe]
    tail = s[fe:]
    yz = ''.join(f'<a class="yz" href="{x["url"]}"><small>{tr_tarih(x["tarih"])} · {html.escape(x["etiket"])}</small><b>{x["baslik"]}</b>'
                 f'<p>{x["ozet"]}</p><span>Yazıyı oku →</span></a>' for x in akis if x['tur'] == 'yazi')
    ge = ''; son = None
    for x in akis:
        if x['tur'] != 'kisa':
            continue
        y, a, g = map(int, x['tarih'].split('-')); k = f'{AYLAR[a - 1]} {y}'
        if k != son:
            if son:
                ge += '</ul></details>\n'
            ge += f'        <details class="gc"{" open" if son is None else ""}><summary>{k}</summary><ul class="tk-l gc-l">\n'; son = k
        ge += (f'          <li id="h-{x["tarih"]}"><details><summary class="tk-r"><div class="tk-d"><b>{g}</b><span>{AYK[a - 1]}</span></div>'
               f'<div class="tk-b"><p class="tk-t">{html.escape(x["baslik"])}</p></div><span class="tk-e">{html.escape(x["etiket"])}</span></summary>'
               f'<div class="gc-d"><p class="note-text">{x["metin"]}</p>{x.get("ek", "")}</div></details></li>\n')
    if son:
        ge += '</ul></details>'
    body = f'''
<body>
  {header}

  <main class="wrap gd2">
    <article class="prose wide" style="margin-bottom:0">
      <h1>Piyasa Gündemi</h1>
      <p>Önümüzdeki haftalarda piyasaları neler bekliyor, geride neler kaldı ve bunlar ne anlama geliyor.</p>
    </article>
    <div class="gd2-w">
      <aside class="cal tk-cal" id="tk-cal" aria-label="Gündem takvimi">{TAKVIM_HTML}<div id="tk-gun" hidden></div></aside>
      <section>
        <h2>Önümüzde ne var</h2>
        <p class="lede">Takip edilmesi gereken veri açıklamaları, toplantılar ve tarihler.</p>
        <div id="tk-on"></div>
        <h2>Yazılar</h2>
        <p class="lede">Gelişmelerin arka planı ve ne anlama geldikleri.</p>
        <div class="yzl">{yz}</div>
        <h2>Geride kalanlar</h2>
        <p class="lede">Site açıldığından beri öne çıkan gelişmeler. Ayrıntı için satıra dokun.</p>
{ge}
      </section>
    </div>
  </main>

  {footer}
<script>
(function(){{{js_veri(akis, takvim)}{JS_ORTAK}
document.getElementById("tk-on").innerHTML=onumuzde(T,0);takvimKur(document.getElementById("tk-cal"),T,A,true);
}})();
</script>'''
    out = head + CSS + '</head>' + body + tail
    os.makedirs(os.path.join(KOK, 'gundem'), exist_ok=True)
    open(os.path.join(KOK, 'gundem', 'index.html'), 'w', encoding='utf-8').write(out)


if __name__ == '__main__':
    akis = json.load(open(os.path.join(KOK, 'gundem', 'akis.json'), encoding='utf-8'))
    akis.sort(key=lambda x: x['tarih'], reverse=True)  # kararlı sıralama: aynı gün içindeki sıra korunur
    takvim = json.load(open(os.path.join(KOK, 'gundem', 'takvim.json'), encoding='utf-8'))
    takvim.sort(key=lambda x: (x['tarih'], x.get('saat', '')))
    ana_sayfa(akis, takvim)
    arsiv(akis, takvim)
    print(f'takvim: {len(takvim)} kayıt · geride kalan: {sum(x["tur"] == "kisa" for x in akis)} · yazı: {sum(x["tur"] == "yazi" for x in akis)}')
    import subprocess, sys  # arama motoru işaretlemesini yenile (gundem/index.html ana sayfadan türetildiği için şart)
    subprocess.run([sys.executable, os.path.join(KOK, 'scripts', 'seo.py')])
