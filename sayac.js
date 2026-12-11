/* Sayfa görüntülenme sayacı (GoatCounter). Ana sayfada çalışmaz; 300'ün altındaki sayıları göstermez. */
(function () {
  var ESIK = 300;
  var yol = location.pathname.replace(/\/index\.html$/, '/').replace(/\/$/, '');
  if (yol === '/cevrimdisi.html') return;
  if (!yol) { toplam(); return; }
  var h1 = document.querySelector('main h1, header.top h1, h1');
  if (!h1) return;
  var ts = '?start=2026-10-24&_=' + Math.floor(Date.now() / 600000);
  var url = 'https://ibrahimethemafacan.goatcounter.com/counter/' + encodeURIComponent(yol).replace(/%2F/g, '/') + '.json' + ts;
  fetch(url, { cache: 'no-store' }).then(function (r) { return r.ok ? r.json() : null; }).then(function (d) {
    if (!d || !d.count) return;
    var n = parseInt(String(d.count).replace(/\D/g, ''), 10);
    if (!(n >= ESIK)) return;
    var p = document.createElement('p');
    p.className = 'gc-sayac';
    p.style.cssText = 'display:flex;width:-moz-fit-content;width:fit-content;align-items:center;gap:.4rem;font-family:var(--sans,system-ui,sans-serif);font-size:.8rem;line-height:1;color:var(--muted,#6b7280);background:var(--panel,#fff);border:1px solid var(--rule,#d7e0ec);border-radius:999px;padding:.34rem .8rem .34rem .62rem;margin:.6rem 0 .7rem;font-variant-numeric:tabular-nums';
    p.setAttribute('title', 'Bu sayfanın yayına girdiği günden bu yana toplam ziyaret (aynı kişinin aynı gün içindeki tekrar açmaları tek sayılır)');
    p.innerHTML = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="color:var(--accent,#1a5fff);flex:none"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7-10-7-10-7z"/><circle cx="12" cy="12" r="3"/></svg><span><span style="color:var(--ink,#111);font-weight:600">' + n.toLocaleString('tr-TR') + '</span> ziyaret</span>';
    /* rozet her sayfada başlıktan aynı uzaklıkta dursun: başlığın alt boşluğu büyükse üst boşluk eksiye çekilir */
    var mb = parseFloat(getComputedStyle(h1).marginBottom) || 0;
    p.style.marginTop = (mb > 9 ? Math.round(9 - mb) : 9) + 'px';
    h1.insertAdjacentElement('afterend', p);
  }).catch(function () {});

  /* Ana sayfa: altbilgide sitenin toplam görüntülenmesi */
  function toplam() {
    var tel = document.querySelector('.site-foot .wrap');
    if (!tel) return;
    fetch('https://ibrahimethemafacan.goatcounter.com/counter/TOTAL.json?start=2026-10-24&_=' + Math.floor(Date.now() / 600000), { cache: 'no-store' }).then(function (r) { return r.ok ? r.json() : null; }).then(function (d) {
      if (!d || !d.count) return;
      var n = parseInt(String(d.count).replace(/\D/g, ''), 10);
      if (!(n > 0)) return;
      var p = document.createElement('p');
      p.className = 'gc-toplam';
      p.style.cssText = 'display:flex;width:-moz-fit-content;width:fit-content;align-items:center;gap:.4rem;font-family:var(--sans,system-ui,sans-serif);font-size:.8rem;line-height:1;color:var(--muted,#6b7280);background:var(--panel,#fff);border:1px solid var(--rule,#d7e0ec);border-radius:999px;padding:.34rem .8rem .34rem .62rem;margin:.2rem 0 .7rem;font-variant-numeric:tabular-nums';
      p.setAttribute('title', 'Sitenin 24 Ekim 2026\'da yayına girdiği günden bu yana toplam ziyaret (aynı kişinin aynı gün içindeki tekrar açmaları tek sayılır)');
      p.innerHTML = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="color:var(--accent,#1a5fff);flex:none"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7-10-7-10-7z"/><circle cx="12" cy="12" r="3"/></svg><span><span style="color:var(--ink,#111);font-weight:600">' + n.toLocaleString('tr-TR') + '</span> ziyaret · 24 Ekim 2026\'dan bu yana</span>';
      var son = tel.querySelector('p:last-of-type');
      if (son) tel.insertBefore(p, son); else tel.appendChild(p);
    }).catch(function () {});
  }
})();
