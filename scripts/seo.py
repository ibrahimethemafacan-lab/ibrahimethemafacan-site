#!/usr/bin/env python3
"""Arama motoru işaretlemesi. Görünen sayfada hiçbir şeyi değiştirmez.
Kullanım: python3 scripts/seo.py   (her yayından önce çalıştırılabilir; tekrar çalıştırmak güvenlidir)

Yaptıkları:
  1. Her dizine girecek sayfanın <head> bölümüne `<!-- seo:start -->…<!-- seo:end -->` bloğu yazar:
     eksikse canonical, açıklama (description) ve paylaşım (og/twitter) etiketleri; her zaman yapısal veri (JSON-LD).
  2. SPL ders sayfalarının <title> etiketine "— SPL Lisanslama Sınavı" ekler (yoksa).
  3. sitemap.xml ve robots.txt dosyalarını üretir.
noindex işaretli sayfalar (fon-tarama, cevrimdisi) atlanır. Çalışma setlerinin açıklamaları Çalışma Masası kartlarından alınır."""
import html, json, os, pathlib, re, subprocess

KOK = pathlib.Path(__file__).resolve().parents[1]
SITE = "https://ibrahimethemafacan.com"
AD = "İbrahim Ethem Afacan"
KISI_ID, SITE_ID = SITE + "/#person", SITE + "/#website"
KISI = {"@type": "Person", "@id": KISI_ID, "name": AD, "url": SITE + "/hakkinda.html", "jobTitle": "Portföy Yöneticisi",
        "sameAs": ["https://www.linkedin.com/in/ibrahim-ethem-afacan-563142a1/", "https://x.com/ibrahim___ethem", "https://www.instagram.com/ibrahimethemafacan"]}
WEBSITE = {"@type": "WebSite", "@id": SITE_ID, "url": SITE + "/", "name": AD, "inLanguage": "tr", "publisher": {"@id": KISI_ID}}
BOLUM = {"araclar": ("Veriler", "/veriler/"), "hisseler": ("Hisseler", "/hisseler/"), "calisma-masasi": ("Çalışma Masası", "/calisma-masasi/"), "gundem": ("Gündem", "/gundem/"), "veriler": ("Veriler", "/veriler/")}
GRUP = {"grp-spl": ("SPL lisanslama sınavlarına hazırlık için ücretsiz çalışma seti.", "SPL lisanslama sınavları"),
        "grp-masak": ("MASAK uyum görevlisi sınavına hazırlık için ücretsiz çalışma seti.", "MASAK uyum görevlisi sınavı"),
        "grp-cfa": ("CFA Level I sınavına hazırlık için ücretsiz çalışma seti.", "CFA Level I")}
VARSAYILAN_GORSEL = SITE + "/img/og-calisma-masasi.png"
BAS, SON = "<!-- seo:start -->", "<!-- seo:end -->"


def sayfalar():
    for f in sorted(KOK.rglob("*.html")):
        r = f.relative_to(KOK).as_posix()
        if r.startswith(("scripts/", "node_modules/", ".")):
            continue
        yield f, r


def adres(r):
    if r == "index.html":
        return "/"
    return "/" + (r[:-len("index.html")] if r.endswith("/index.html") else r)


def meta(h, desen):
    m = re.search(desen, h, re.S)
    return html.unescape(m.group(1)).strip() if m else None


def kartlar():
    """Çalışma Masası kartları: adres -> (başlık, açıklama cümlesi, [özet parçaları], grup)."""
    h = (KOK / "calisma-masasi/index.html").read_text(encoding="utf-8")
    out = {}
    for sec in re.finditer(r'<section id="(grp-[a-z]+)">(.*?)</section>', h, re.S):
        for a in re.finditer(r'<article class="tool[^"]*">(.*?)</article>', sec.group(2), re.S):
            b = a.group(1)
            href = meta(b, r'<a class="go" href="([^"]+)"')
            ad = re.sub(r"<span.*?</span>", "", meta(b, r"<h3>(.*?)</h3>") or "").strip()
            p = re.search(r"<p(?: data-meta=\"([^\"]*)\")?>(.*?)</p>", b, re.S)
            if not href or not p:
                continue
            out[href] = (html.unescape(ad), html.unescape(re.sub("<[^>]+>", "", p.group(2))).strip(), [x for x in (p.group(1) or "").split("|") if x], sec.group(1))
    return out


def git_tarih(r):
    """Dosyanın son içerik değişikliği (yalnızca işaretleme güncelleyen 'SEO:' commit'leri sayılmaz)."""
    try:
        o = subprocess.run(["git", "log", "--format=%cs%x09%s", "--", r], cwd=KOK, capture_output=True, text=True).stdout
        for satir in o.splitlines():
            t, _, konu = satir.partition("\t")
            if not konu.startswith("SEO:"):
                return t
    except Exception:
        pass
    return None


def kirinti(url, ad):
    p = [x for x in url.strip("/").split("/") if x]
    if not p:
        return None
    oge = [("Ana Sayfa", "/")]
    if p[0] in BOLUM and url != BOLUM[p[0]][1]:
        oge.append(BOLUM[p[0]])
    if len(p) > 2 and p[1] == "cfa-level-1":
        oge.append(("CFA Level 1", "/calisma-masasi/cfa-sinavlari/"))
    oge.append((ad, url))
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(oge)]}


def main():
    K = kartlar()
    akis = json.loads((KOK / "gundem/akis.json").read_text(encoding="utf-8"))
    yazilar = {x["url"]: x for x in akis if x.get("tur") == "yazi" and x.get("url")}
    harita, eksik = [], []
    for f, r in sayfalar():
        h = f.read_text(encoding="utf-8")
        h0 = h
        h = re.sub(r"[ \t]*" + re.escape(BAS) + r".*?" + re.escape(SON) + r"\n?", "", h, flags=re.S)
        if re.search(r'<meta name="robots" content="[^"]*noindex', h):
            if h != h0:
                f.write_text(h, encoding="utf-8")
            continue
        url = adres(r)
        tam = SITE + url
        kart = K.get(url)
        baslik = meta(h, r"<title>(.*?)</title>") or AD
        if kart and kart[3] == "grp-spl" and "SPL" not in baslik:      # ders sayfası başlığına sınav adını ekle
            yeni = baslik + " — SPL Lisanslama Sınavı"
            h = h.replace("<title>" + html.escape(baslik, quote=False) + "</title>", "<title>" + html.escape(yeni, quote=False) + "</title>", 1)
            baslik = yeni
        ad = re.sub(r"\s*[—|]\s*" + re.escape(AD) + r"\s*$", "", baslik).strip() or AD
        acik = meta(h, r'<meta name="description" content="([^"]*)"')
        ek = []
        if not acik:
            if kart:
                parca = ", ".join({"Deneme": "deneme sınavı", "Sesli": "sesli anlatım"}.get(x, x) for x in kart[2])
                acik = (kart[1].rstrip(".") + ". " + (parca[0].upper() + parca[1:] + ". " if parca else "") + GRUP[kart[3]][0]).strip()
            else:
                eksik.append(r)
                acik = ad
            ek.append('<meta name="description" content="%s">' % html.escape(acik))
        if not re.search(r'<link rel="canonical"', h):
            ek.append('<link rel="canonical" href="%s">' % tam)
        gorsel = meta(h, r'<meta property="og:image" content="([^"]*)"') or VARSAYILAN_GORSEL
        if not re.search(r'<meta property="og:title"', h):
            ek += ['<meta property="og:type" content="website">', '<meta property="og:site_name" content="%s">' % AD, '<meta property="og:locale" content="tr_TR">',
                   '<meta property="og:title" content="%s">' % html.escape(ad), '<meta property="og:description" content="%s">' % html.escape(acik),
                   '<meta property="og:url" content="%s">' % tam, '<meta property="og:image" content="%s">' % gorsel,
                   '<meta name="twitter:card" content="summary_large_image">', '<meta name="twitter:site" content="@ibrahim___ethem">']
        # ---- yapısal veri
        dil = "en" if "/cfa-level-1/" in url and "english-for-the-exam" not in url else "tr"
        g = []
        if url == "/":
            g = [WEBSITE, KISI, {"@type": "WebPage", "@id": tam, "url": tam, "name": ad, "description": acik, "inLanguage": "tr", "isPartOf": {"@id": SITE_ID}, "about": {"@id": KISI_ID}}]
        elif r == "hakkinda.html":
            g = [WEBSITE, KISI, {"@type": "ProfilePage", "@id": tam, "url": tam, "name": ad, "inLanguage": "tr", "isPartOf": {"@id": SITE_ID}, "mainEntity": {"@id": KISI_ID}}]
        elif url in yazilar:
            y = yazilar[url]
            g = [WEBSITE, KISI, {"@type": "Article", "@id": tam + "#article", "headline": y.get("baslik") or ad, "description": acik, "datePublished": y["tarih"],
                                 "dateModified": git_tarih(r) or y["tarih"], "inLanguage": "tr", "image": gorsel, "author": {"@id": KISI_ID}, "publisher": {"@id": KISI_ID},
                                 "mainEntityOfPage": tam, "isPartOf": {"@id": SITE_ID}}]
        elif kart or "/cfa-level-1/" in url:
            konu = GRUP[kart[3]][1] if kart else "CFA Level I"
            g = [WEBSITE, KISI, {"@type": "LearningResource", "@id": tam, "url": tam, "name": ad, "description": acik, "inLanguage": dil,
                                 "learningResourceType": ["Çalışma notları", "Çalışma soruları"], "educationalUse": "Sınav hazırlığı", "about": konu,
                                 "isAccessibleForFree": True, "author": {"@id": KISI_ID}, "isPartOf": {"@id": SITE_ID}}]
        else:
            g = [WEBSITE, KISI, {"@type": "WebPage", "@id": tam, "url": tam, "name": ad, "description": acik, "inLanguage": "tr", "isPartOf": {"@id": SITE_ID}, "author": {"@id": KISI_ID}}]
        k = kirinti(url, ad)
        if k:
            g.append(k)
        ld = json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
        blok = BAS + "\n" + "".join("  " + x + "\n" for x in ek) + '  <script type="application/ld+json">' + ld + "</script>\n" + SON + "\n"
        i = h.find("</head>")
        assert i > 0, r
        h = h[:i] + blok + h[i:]
        if h != h0:
            f.write_text(h, encoding="utf-8")
        harita.append((tam, git_tarih(r)))
    # ---- site haritası ve robots
    oncelik = lambda u: (0 if u == SITE + "/" else 1, u)
    x = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u, t in sorted(harita, key=lambda z: oncelik(z[0])):
        x.append("  <url><loc>%s</loc>%s</url>" % (u, "<lastmod>%s</lastmod>" % t if t else ""))
    x.append("</urlset>")
    (KOK / "sitemap.xml").write_text("\n".join(x) + "\n", encoding="utf-8")
    (KOK / "robots.txt").write_text("User-agent: *\nAllow: /\nDisallow: /scripts/\n\nSitemap: %s/sitemap.xml\n" % SITE, encoding="utf-8")
    print("sayfa:", len(harita), "| açıklaması kartta bulunamayan:", eksik or "yok")


if __name__ == "__main__":
    main()
