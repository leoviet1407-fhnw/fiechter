#!/usr/bin/env python3
"""Builds the static Fiechter website mockup.

Run:  python3 build.py
Every page is written as <slug>/index.html, so URLs stay clean (/uhren/longines/).
Shared header, footer, SEO tags and structured data live in this file.
"""
import json
import os
from html import escape

ROOT = os.path.dirname(os.path.abspath(__file__))

# Icons: Hugeicons free set (MIT, @hugeicons/core-free-icons), rendered inline as SVG.
# The paths live in images/icons/hugeicons.json; licence in images/icons/HUGEICONS-LICENSE.md.
with open(os.path.join(ROOT, "images", "icons", "hugeicons.json"), encoding="utf-8") as _f:
    ICONS = json.load(_f)


def icon(name, size=24, cls="icon", label=None):
    a11y = f'role="img" aria-label="{escape(label)}"' if label else 'aria-hidden="true" focusable="false"'
    return (f'<svg class="{cls}" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'xmlns="http://www.w3.org/2000/svg" {a11y}>{ICONS[name]}</svg>')
SITE = "https://fiechter.ch"

PHONE = "+41 44 312 19 49"
PHONE_LINK = "+41443121949"
EMAIL = "info@fiechter.ch"
MAPS = "https://www.google.com/maps/search/?api=1&query=Fiechter+Uhren+Bijouterie+Edisonstrasse+14+8050+Z%C3%BCrich"

# Official brand imagery.
# Longines, Rado and Certina block scripted downloads, so the mockup loads their images from the
# brands' own image servers. Before launch, download them from the brand dealer portals and host locally.
RADO = "https://www.rado.com/media/catalog/product/"
RIM = "?im=Resize=(800,800),aspect=fit;Crop=(0,0,800,800),gravity=Center,allowExpansion"
LG = "https://api.ecom.longines.com/media/catalog/product/w/a/watch-collection-"
IMG = {
    "lg_master": LG + "the-longines-master-collection-l2-450-4-97-6-57ca24-hero.png?w=800",
    "lg_conquest": LG + "conquest-l3-430-5-80-6-3e1e36-hero.png?w=800",
    "lg_lgc": LG + "la-grande-classique-de-longines-l4-512-4-87-6-b99193-hero.png?w=800",
    "lg_dolcevita": LG + "longines-mini-dolcevita-l5-200-4-87-6-523674-hero.png?w=800",
    "lg_hydro": LG + "hydroconquest-l3-788-4-96-6-225bb5-hero.png?w=800",
    "lg_mood": "https://cms.longines.com/media/4195/download/hp_monopusher_2col_d.jpg?v=1&w=1920",
    "rado_cc": "https://www.rado.com/media/catalog/category/Captain_Cook_web_collection.jpg",
    "rado_centrix": "https://www.rado.com/media/catalog/category/CENTRIX_web_collection.jpg",
    "rado_ts": "https://www.rado.com/media/catalog/category/True_Square_web_collection.jpg",
    "rado_tt": "https://www.rado.com/media/catalog/category/True_Thinline_web_collection.jpg",
    "rado_cc_m": RADO + "c/a/captaincook_discover_r32279312_sld_web.png" + RIM,
    "rado_centrix_m": RADO + "c/e/centrix_r30029952_sld_web_1.png" + RIM,
    "rado_ts_m": RADO + "t/r/truesquare_r27181902_sld_web_1.png" + RIM,
    "rado_tt_m": RADO + "r/g/rgb_cat_true_thinline_420_0006_3_091_4.png" + RIM,
    "ce_lady": "https://www.certina.com/sites/default/files/images/certina/C032-051-22-096-00_SLD.png?im=Resize=(427,640),aspect=fit",
    "ce_lady_auto": "https://www.certina.com/sites/default/files/images/certina/C032-207-11-336-00_SLD.png?im=Resize=(427,640),aspect=fit",
    "ce_ph": "https://www.certina.com/sites/default/files/images/certina/C050-607-44-051-02_SLD.png?im=Resize=(427,640),aspect=fit",
    "ce_mood": "https://www.certina.com/sites/default/files/images/2026-11/imagestaticbranding4certina_2.png?im=Crop=(317,0,1767,1254);Resize=(600,426)&itok=7Gv_JxSH",
}

NAV = [
    ("Uhren", "/uhren/", [
        ("Longines", "/uhren/longines/"), ("Rado", "/uhren/rado/"), ("Tissot", "/uhren/tissot/"),
        ("Certina", "/uhren/certina/"), ("Citizen", "/uhren/citizen/"), ("QLOCKTWO", "/uhren/qlocktwo/")]),
    ("Schmuck", "/schmuck/", [
        ("Verlobungsringe", "/schmuck/verlobungsringe/"), ("Trauringe", "/schmuck/trauringe/"),
        ("MEISTER", "/schmuck/#meister")]),
    ("Service", "/service/", []),
    ("Über uns", "/ueber-uns/", []),
    ("Kontakt", "/kontakt/", []),
]

STORE_SCHEMA = {
    "@context": "https://schema.org",
    "@type": "JewelryStore",
    "@id": SITE + "/#store",
    "name": "Fiechter Uhren & Bijouterie",
    "alternateName": "Fiechter",
    "url": SITE + "/",
    "logo": SITE + "/images/logos/fiechter-logo.svg",
    "image": SITE + "/images/shop/schmuck-neu-in-zuerich.jpg",
    "description": "Uhren und Schmuck in Zürich-Oerlikon seit 1960: Longines, Rado, Tissot, Certina, Citizen, QLOCKTWO sowie MEISTER Verlobungsringe und Trauringe. Eigenes Atelier, Goldschmied und Uhrenservice.",
    "telephone": PHONE,
    "faxNumber": "+41 44 312 19 14",
    "email": EMAIL,
    "foundingDate": "1960",
    "priceRange": "CHF",
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "Edisonstrasse 14",
        "postalCode": "8050",
        "addressLocality": "Zürich",
        "addressRegion": "ZH",
        "addressCountry": "CH",
    },
    "areaServed": ["Zürich", "Zürich-Oerlikon", "Zürich-Nord", "Schwamendingen", "Seebach", "Affoltern", "Wallisellen", "Opfikon"],
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "09:00", "closes": "18:30"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "09:00", "closes": "16:00"},
    ],
    "brand": [{"@type": "Brand", "name": n} for n in ["Longines", "Rado", "Tissot", "Certina", "Citizen", "QLOCKTWO", "MEISTER"]],
    "hasMap": MAPS,
}


def nav_html(current):
    items = []
    for label, href, subs in NAV:
        cur = ' aria-current="page"' if current.startswith(href) else ""
        sub = ""
        if subs:
            sub = '<ul class="sub">' + "".join(f'<li><a href="{h}">{escape(l)}</a></li>' for l, h in subs) + "</ul>"
        items.append(f'<li><a class="top" href="{href}"{cur}>{escape(label)}</a>{sub}</li>')
    return "".join(items)


def crumbs_html(crumbs):
    if not crumbs:
        return ""
    parts = ['<a href="/">Startseite</a>']
    for label, href in crumbs[:-1]:
        parts.append(f'<a href="{href}">{escape(label)}</a>')
    parts.append(f'<span aria-current="page" style="margin:0;color:inherit">{escape(crumbs[-1][0])}</span>')
    return '<nav class="crumbs" aria-label="Brotkrumen">' + "<span>/</span>".join(parts) + "</nav>"


def crumbs_schema(crumbs):
    items = [{"@type": "ListItem", "position": 1, "name": "Startseite", "item": SITE + "/"}]
    for i, (label, href) in enumerate(crumbs, start=2):
        items.append({"@type": "ListItem", "position": i, "name": label, "item": SITE + href})
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}


def page(path, title, desc, body, crumbs=None, extra_schema=None, og_image="/images/shop/schmuck-neu-in-zuerich.jpg"):
    schemas = [STORE_SCHEMA]
    if crumbs:
        schemas.append(crumbs_schema(crumbs))
    if extra_schema:
        schemas.extend(extra_schema)
    ld = "\n".join(
        '<script type="application/ld+json">' + json.dumps(s, ensure_ascii=False) + "</script>" for s in schemas
    )
    og_img = og_image if og_image.startswith("http") else SITE + og_image
    html = f"""<!DOCTYPE html>
<html lang="de-CH">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:locale" content="de_CH">
<meta property="og:site_name" content="Fiechter Uhren &amp; Bijouterie">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{escape(og_img)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0d1b2e">
<link rel="icon" href="/images/logos/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/css/style.css?v=15">
{ld}
</head>
<body class="{'home' if path == '/' else 'inner'}">
<a class="skip" href="#main">Zum Inhalt springen</a>
<div class="utility"><div class="wrap">
  <a href="{MAPS}" target="_blank" rel="noopener">{icon('location', 16)}Edisonstrasse 14, 8050 Zürich-Oerlikon</a>
  <span class="hide-sm">{icon('clock', 16)}Di–Fr 09:00–18:30 · Sa 09:00–16:00</span>
  <a class="hide-sm" href="/kontakt/#termin">{icon('calendar', 16)}Beratungstermin vereinbaren</a>
</div></div>
<header class="site-header"><div class="wrap">
  <a class="brand" href="/" aria-label="Fiechter Uhren &amp; Bijouterie – Startseite"><img src="/images/logos/fiechter-logo.svg" alt="Fiechter Uhren Bijouterie, Est. 1960" width="210" height="43"></a>
  <div class="header-left">
    <button class="menu-toggle" aria-controls="nav" aria-expanded="false" aria-label="Menü öffnen">{icon('menu', 26, 'icon i-open')}{icon('close', 26, 'icon i-close')}</button>
    <a class="header-link" href="tel:{PHONE_LINK}">{icon('call', 22)}<span>{PHONE}</span></a>
  </div>
  <div class="header-right">
    <a class="header-icon" href="{MAPS}" target="_blank" rel="noopener" aria-label="Route planen">{icon('location', 24)}</a>
    <a class="header-icon hide-sm" href="mailto:{EMAIL}" aria-label="E-Mail schreiben">{icon('mail', 24)}</a>
    <a class="header-icon" href="/kontakt/#termin" aria-label="Termin vereinbaren">{icon('calendar', 24)}<span class="hide-md">Termin</span></a>
  </div>
  <nav class="nav" id="nav" aria-label="Hauptnavigation">
    <ul>{nav_html(path)}</ul>
    <div class="nav-mobile-extra">
      <a class="btn" href="/kontakt/#termin">Termin vereinbaren</a>
      <a class="nav-phone" href="tel:{PHONE_LINK}">{icon('call', 18)}{PHONE}</a>
    </div>
  </nav>
</div></header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="cols">
      <div>
        <img class="logo" src="/images/logos/fiechter-light-footer.svg" alt="Fiechter Uhren Bijouterie" width="200" height="41" loading="lazy">
        <p>Ihr Fachgeschäft für Uhren und Schmuck in Zürich-Oerlikon. Familiengeführt seit 1960.</p>
      </div>
      <div>
        <h4>Öffnungszeiten</h4>
        <ul><li>Montag geschlossen</li><li>Di–Fr 09:00–18:30</li><li>Sa 09:00–16:00</li></ul>
      </div>
      <div>
        <h4>Kontakt</h4>
        <ul>
          <li class="ic">{icon('location', 18)}<span>Edisonstrasse 14<br>8050 Zürich-Oerlikon</span></li>
          <li class="ic">{icon('call', 18)}<a href="tel:{PHONE_LINK}">{PHONE}</a></li>
          <li class="ic">{icon('mail', 18)}<a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li class="ic">{icon('navigation', 18)}<a href="{MAPS}" rel="noopener" target="_blank">Route planen</a></li>
        </ul>
      </div>
      <div>
        <h4>Sortiment</h4>
        <ul>
          <li><a href="/uhren/longines/">Longines</a></li><li><a href="/uhren/rado/">Rado</a></li>
          <li><a href="/uhren/tissot/">Tissot</a></li><li><a href="/uhren/certina/">Certina</a></li><li><a href="/uhren/citizen/">Citizen</a></li>
          <li><a href="/schmuck/verlobungsringe/">Verlobungsringe</a></li><li><a href="/schmuck/trauringe/">Trauringe</a></li>
        </ul>
      </div>
    </div>
    <div class="legal">
      <span>© Fiechter Uhren &amp; Bijouterie, Zürich-Oerlikon</span>
      <span><a href="/impressum/">Impressum</a> · <a href="/datenschutz/">Datenschutz</a></span>
    </div>
  </div>
</footer>
<script src="/js/main.js?v=15" defer></script>
</body>
</html>
"""
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path != "/" else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    PAGES.append(path)


PAGES = []


PRICE_NOTE = "Unverbindliche Preisempfehlung des Herstellers in CHF inkl. MwSt., Stand Dezember 2026."


def chf(v):
    return "CHF " + f"{v:,}".replace(",", "\u2019") + ".\u2013"


def price_label(price, from_=False):
    if price is None:
        return ""
    if price == "request":
        return "Preis auf Anfrage"
    return ("ab " if from_ else "") + chf(price)


def abs_url(u):
    return SITE + u if u.startswith("/") else u


def product_schema(name, brand, img, price, sku="", high=None, url=""):
    """schema.org Product with the manufacturer's CHF price (AggregateOffer when it is a from-price)."""
    d = {"@context": "https://schema.org", "@type": "Product", "name": name,
         "brand": {"@type": "Brand", "name": brand}, "image": abs_url(img)}
    if sku:
        d["sku"] = sku
        d["mpn"] = sku
    if isinstance(price, int):
        if high:
            d["offers"] = {"@type": "AggregateOffer", "priceCurrency": "CHF", "lowPrice": f"{price}.00", "highPrice": f"{high}.00",
                           "seller": {"@id": SITE + "/#store"}}
        else:
            d["offers"] = {"@type": "Offer", "priceCurrency": "CHF", "price": f"{price}.00",
                           "url": SITE + url if url else SITE + "/", "seller": {"@id": SITE + "/#store"}}
    return d


def card(href, img, alt, title, text, meta="", cover=False, external=False, price=None, ref="", from_=False):
    tag_open = f'<a class="card" href="{href}">' if href else '<div class="card">'
    tag_close = "</a>" if href else "</div>"
    more = f'<span class="more">Entdecken{icon("arrow", 16)}</span>' if href else ""
    meta_html = f'<span class="meta">{escape(meta)}</span>' if meta else ""
    cls = "img cover" if cover else "img"
    ref_html = f'<span class="ref">Ref. {escape(ref)}</span>' if ref else ""
    pl = price_label(price, from_)
    price_html = f'<span class="price">{pl}</span>' if pl else ""
    return f"""{tag_open}<div class="{cls}"><img src="{img}" alt="{escape(alt)}" loading="lazy"></div>
<div class="body">{meta_html}<h3>{escape(title)}</h3>{ref_html}<p>{text}</p>{price_html}{more}</div>{tag_close}"""


def cta_band(title="Persönliche Beratung in Zürich-Oerlikon", text="Nehmen Sie sich Zeit – wir tun es auch. Vereinbaren Sie einen unverbindlichen Beratungstermin, damit wir Ihre Wunschmodelle bereitlegen können."):
    return f"""<section class="dark cta-band"><div class="wrap">
<span class="eyebrow">Termin vereinbaren</span>
<h2>{escape(title)}</h2>
<p>{text}</p>
<a class="btn light" href="/kontakt/#termin">{icon('calendar', 18)}Beratungstermin anfragen</a>
</div></section>"""


def faq_block(items):
    html = '<div class="faq">' + "".join(
        f"<details><summary><span>{escape(q)}</span>{icon('chevron', 22)}</summary><p>{a}</p></details>" for q, a in items
    ) + "</div>"
    schema = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items
        ],
    }
    return html, schema


BRANDS_STRIP = f"""<div class="brand-tiles">
<a href="/uhren/longines/"><img class="bg" src="{IMG['lg_master']}" alt="" loading="lazy"><img class="logo" src="/images/logos/longines.svg" alt="Longines Uhren" loading="lazy"></a>
<a href="/uhren/rado/"><img class="bg" src="{IMG['rado_cc_m']}" alt="" loading="lazy"><img class="logo" src="/images/logos/rado.svg" alt="Rado Uhren" loading="lazy"></a>
<a href="/uhren/tissot/"><img class="bg" src="/images/tissot/prx-40.png" alt="" loading="lazy"><img class="logo" src="/images/logos/tissot.svg" alt="Tissot Uhren" loading="lazy"></a>
<a href="/uhren/certina/"><img class="bg" src="{IMG['ce_lady']}" alt="" loading="lazy"><img class="logo" src="/images/logos/certina.svg" alt="Certina Uhren" loading="lazy"></a>
<a href="/uhren/citizen/"><img class="bg" src="/images/citizen/nk0032-56a.jpg" alt="" loading="lazy"><img class="logo" src="/images/logos/citizen.svg" alt="Citizen Uhren" loading="lazy"></a>
<a href="/uhren/qlocktwo/"><img class="bg" src="/images/qlocktwo/earth-45-stainless-steel.jpg" alt="" loading="lazy"><img class="logo" src="/images/logos/qlocktwo.svg" alt="QLOCKTWO Wortuhren" loading="lazy"></a>
<a href="/schmuck/"><img class="bg" src="/images/meister/verlobungsring-platin-2220.png" alt="" loading="lazy"><img class="logo" src="/images/logos/meister.svg" alt="MEISTER Ringe" loading="lazy"></a>
</div>"""


# ---------------------------------------------------------------- Home
faq_home, faq_home_schema = faq_block([
    ("Welche Uhrenmarken führt Fiechter in Zürich-Oerlikon?",
     "Wir sind offizieller Fachhändler für Longines, Rado, Tissot, Certina und Citizen und führen die Wortuhren von QLOCKTWO. Gerne legen wir Ihnen Ihre Wunschmodelle für einen Beratungstermin bereit."),
    ("Wo finde ich MEISTER Verlobungsringe und Trauringe in Zürich-Nord?",
     "Bei uns an der Edisonstrasse 14 in Zürich-Oerlikon. Als MEISTER Premium-Partner präsentieren wir die vollständige Kollektion an Verlobungsringen, Trauringen und Memoireringen."),
    ("Wechseln Sie Uhrenbatterien und reparieren Sie Uhren?",
     "Ja. Batteriewechsel erledigen wir in kurzer Zeit, Revisionen und Reparaturen übernimmt unser Atelier. Zudem führen wir eine grosse Auswahl an Lederbändern."),
    ("Wie komme ich zu Fiechter?",
     "Unser Geschäft liegt an der Edisonstrasse 14, 8050 Zürich, wenige Gehminuten vom Bahnhof Zürich Oerlikon entfernt."),
])

page("/", "Fiechter Uhren & Bijouterie | Zürich-Oerlikon seit 1960",
     "Uhren & Schmuck in Zürich-Oerlikon seit 1960: Longines, Rado, Tissot, Certina, QLOCKTWO und MEISTER Verlobungs- & Trauringe. Beratung & Uhrenservice.",
     f"""
<section class="hero hero-video">
  <div class="wrap hero-grid">
  <div class="hero-media">
    <video id="hero-video" autoplay muted loop playsinline preload="metadata" poster="/video/rado-festive-26-poster.jpg" aria-label="Rado Festtagskampagne 2026: Uhren aus High-Tech-Keramik">
      <source src="/video/rado-festive-26-web.mp4" type="video/mp4">
    </video>
    <button class="video-toggle" type="button" aria-controls="hero-video" aria-label="Video pausieren"><span class="i-pause">{icon('pause', 18)}</span><span class="i-play">{icon('play', 18)}</span></button>
  </div>
  <div class="hero-text">
    <span class="eyebrow">Uhren · Bijouterie · Seit 1960</span>
    <h1>Uhren und Schmuck in Zürich-Oerlikon</h1>
    <p>Offizieller Fachhändler für Longines, Rado, Tissot, Certina und Citizen – und MEISTER Premium-Partner für Verlobungsringe und Trauringe.</p>
    <div class="actions">
      <a class="btn" href="/kontakt/#termin">Termin vereinbaren</a>
      <a class="btn ghost" href="/uhren/">Kollektionen entdecken</a>
    </div>
  </div>
  </div>
</section>

<section class="tight brands-sec"><div class="wrap">
  <div class="section-head center"><div><span class="eyebrow">Offizieller Fachhändler</span><h2>Unsere Marken</h2></div></div>
  {BRANDS_STRIP}
</div></section>

<section><div class="wrap">
  <div class="section-head center">
    <div><span class="eyebrow">Die Welt von Fiechter</span><h2>Was Sie bei uns finden</h2></div>
  </div>
  <div class="grid c3">
    <a class="tile" href="/uhren/"><div class="ph"><img src="{IMG['lg_mood']}" alt="Longines Master Collection Chrono Monopusher" loading="lazy"></div><div class="cap"><span>Longines · Rado · Tissot · Certina</span><h3>Uhren</h3><span class="more">Entdecken{icon('arrow', 16)}</span></div></a>
    <a class="tile" href="/schmuck/verlobungsringe/"><div class="ph"><img src="/images/meister/verlobungsringe-mood.webp" alt="MEISTER Verlobungsring an der Hand" loading="lazy"></div><div class="cap"><span>MEISTER Premium-Partner</span><h3>Verlobungsringe</h3><span class="more">Entdecken{icon('arrow', 16)}</span></div></a>
    <a class="tile" href="/schmuck/trauringe/"><div class="ph"><img src="/images/meister/trauringe-mood.webp" alt="MEISTER Trauringe Paar" loading="lazy"></div><div class="cap"><span>Gold · Platin · Diamanten</span><h3>Trauringe</h3><span class="more">Entdecken{icon('arrow', 16)}</span></div></a>
  </div>
</div></section>

<section class="stone"><div class="wrap split">
  <div>
    <span class="eyebrow">MEISTER Premium-Partner</span>
    <h2>Die vollständige MEISTER Kollektion in Zürich-Oerlikon</h2>
    <p>In der MEISTER Manufaktur entstehen Verlobungsringe, Trauringe und Memoireringe, die einzeln für Sie gefertigt werden. Als Premium-Partner dürfen wir Ihnen die gesamte Kollektion präsentieren – in echtem Gold, echtem Platin und mit echten Diamanten, damit Sie die Unterschiede selbst spüren.</p>
    <p>Unsere speziell geschulten Ringexperten nehmen sich Zeit für Ihre Wünsche.</p>
    <div class="badge-row" style="margin-top:28px">
      <img src="/images/logos/meister-premium-partner.svg" alt="MEISTER Premium-Partner Siegel" loading="lazy" width="120" height="120">
      <a class="link-arrow" href="/schmuck/verlobungsringe/">Verlobungsringe ansehen{icon('arrow', 18)}</a>
    </div>
  </div>
  <div class="media"><img src="/images/meister/manufaktur.webp" alt="Goldschmied in der MEISTER Manufaktur bei der Arbeit an einem Ring" loading="lazy"></div>
</div></section>

<section><div class="wrap">
  <div class="section-head center">
    <div><span class="eyebrow">Ausgewählte Zeitmesser</span><h2>Aktuelle Modelle</h2></div>
  </div>
  <div class="grid c4 keep2">
    {card('/uhren/longines/', IMG['lg_master'], 'Longines Master Collection 34 mm L2.450.4.97.6', 'Master Collection 34 mm', 'Automatikuhr mit frostblauem Zifferblatt.', 'Longines', price=2450, ref='L2.450.4.97.6')}
    {card('/uhren/rado/', IMG['rado_cc_m'], 'Rado Captain Cook Discover R32279312', 'Captain Cook Discover', 'Automatik, 40.7 mm, mit Keramiklünette.', 'Rado', price=3550, ref='R32279312')}
    {card('/uhren/tissot/', '/images/tissot/prx-40.png', 'Tissot PRX 40 mm T137.410.11.041.00', 'PRX 40 mm', 'Die Ikone der 70er im Stahlgehäuse mit integriertem Band.', 'Tissot', price=365, ref='T137.410.11.041.00')}
    {card('/uhren/citizen/', '/images/citizen/nk0032-56a.jpg', 'Citizen Tsuyosa 60 NK0032-56A', 'Tsuyosa 60', 'Automatik, 37 mm, goldfarbenes Edelstahlgehäuse.', 'Citizen', price=429, ref='NK0032-56A')}
  </div>
  <p class="note-src">{PRICE_NOTE}</p>
  <p class="center" style="margin-top:48px"><a class="link-arrow" href="/uhren/">Alle Uhrenmarken{icon('arrow', 18)}</a></p>
</div></section>

<section class="stone"><div class="wrap">
  <div class="section-head center"><div><span class="eyebrow">Warum Fiechter</span><h2>Fachgeschäft mit eigenem Atelier</h2></div></div>
  <div class="usps">
    <div class="usp">{icon('store', 44)}<h3>Familiengeführt</h3><p>Seit über 65 Jahren in Zürich-Nord, heute in zweiter Generation.</p></div>
    <div class="usp">{icon('certificate', 44)}<h3>Offizielle Marken</h3><p>Longines, Rado, Tissot, Certina, QLOCKTWO und MEISTER.</p></div>
    <div class="usp">{icon('wrench', 44)}<h3>Eigenes Atelier</h3><p>Uhrmacher und Goldschmied vor Ort – für Service, Revision und Ringänderungen.</p></div>
    <div class="usp">{icon('diamond', 44)}<h3>Ringexperten</h3><p>Geschulte MEISTER-Berater für Verlobungs- und Trauringe.</p></div>
  </div>
</div></section>

<section class="statement"><div class="wrap">
  <p>«Seit über sechs Jahrzehnten begleiten wir die schönsten Momente in Zürich-Nord – mit Uhren, die bleiben, und Ringen, die verbinden.»</p>
  <span class="sig">Familie Fiechter · seit 1960</span>
  <div style="margin-top:36px"><a class="link-arrow" href="/ueber-uns/">Unsere Geschichte{icon('arrow', 18)}</a></div>
</div></section>

<section><div class="wrap split rev">
  <div>
    <span class="eyebrow">Service</span>
    <h2>Uhrenservice und Goldschmiedearbeiten</h2>
    <p>Batterie leer, Lederband abgenutzt, Kette gerissen oder Ring zu klein? Unser Atelier kümmert sich darum – schnell und fachgerecht. Zudem kaufen wir Ihr Altgold zum Tageskurs an.</p>
    <a class="link-arrow" href="/service/">Alle Dienstleistungen{icon('arrow', 18)}</a>
  </div>
  <div class="media"><img src="/images/meister/handarbeit.webp" alt="Handarbeit am Ring in der Goldschmiede" loading="lazy"></div>
</div></section>

<section class="ivory"><div class="wrap" style="max-width:860px">
  <span class="eyebrow">Häufige Fragen</span>
  <h2>Gut zu wissen</h2>
  {faq_home}
</div></section>
{cta_band()}
""", extra_schema=[faq_home_schema], og_image=IMG["lg_mood"])

# ---------------------------------------------------------------- Uhren overview
page("/uhren/", "Uhren kaufen in Zürich-Oerlikon – Longines, Rado, Tissot | Fiechter",
     "Schweizer Uhren für Damen und Herren in Zürich-Oerlikon: offizieller Fachhändler für Longines, Rado, Tissot, Certina, Citizen und QLOCKTWO. Beratung & Uhrenservice.",
     f"""
<div class="page-hero"><div class="wrap">
  <div>
    {crumbs_html([('Uhren', '/uhren/')])}
    <span class="eyebrow">Uhren</span>
    <h1>Schweizer Uhren in Zürich-Oerlikon</h1>
    <p class="lead">Uhren sind heute weit mehr als reine Zeitmesser: Sie sind edler Schmuck, modisches Accessoire und oft ein Begleiter fürs Leben. Entdecken Sie unser Sortiment an Damen- und Herrenuhren – persönlich beraten und mit Service aus dem eigenen Atelier.</p>
    <a class="btn" href="/kontakt/#termin">Beratung vereinbaren</a>
  </div>
  <div class="media"><img src="{IMG['lg_mood']}" alt="Longines Master Collection" fetchpriority="high"></div>
</div></div>

<section><div class="wrap">
  <div class="section-head"><div><span class="eyebrow">Unsere Marken</span><h2>Offizieller Fachhändler</h2></div></div>
  <div class="grid c3">
    {card('/uhren/longines/', IMG['lg_lgc'], 'Longines La Grande Classique', 'Longines', 'Eleganz seit 1832: Master Collection, Conquest, La Grande Classique und DolceVita.', 'Saint-Imier, Schweiz')}
    {card('/uhren/rado/', IMG['rado_centrix_m'], 'Rado Centrix Open Heart Diamonds', 'Rado', 'Master of Materials: Uhren aus High-Tech-Keramik – Captain Cook, Centrix, True Square.', 'Lengnau, Schweiz', cover=True)}
    {card('/uhren/tissot/', '/images/tissot/ballade-39.png', 'Tissot Ballade 39 mm', 'Tissot', 'Schweizer Uhren seit 1853: PRX, Ballade, Désir und T-Touch Connect.', 'Le Locle, Schweiz')}
    {card('/uhren/certina/', IMG['ce_lady_auto'], 'Certina DS Action Lady Automatik', 'Certina', 'Robuste Sportuhren mit Double-Security-Konzept: DS Action, DS PH200M, DS-7.', 'Grenchen, Schweiz')}
    {card('/uhren/citizen/', '/images/citizen/at8390-55e.jpg', 'Citizen Funkuhr AT8390-55E aus Super Titanium', 'Citizen', 'Japanische Uhren mit Eco-Drive-Lichtantrieb: Promaster, Tsuyosa, Funkuhren aus Super Titanium.', 'Tokio, Japan')}
    {card('/uhren/qlocktwo/', '/images/qlocktwo/earth-45-olive.jpg', 'QLOCKTWO EARTH 45 Olive Wortuhr', 'QLOCKTWO', 'Die Zeit in Worten: Design-Wanduhren und Tischuhren, die jeden Raum prägen.', 'Design-Objekte', cover=True)}
  </div>
</div></section>

<section class="ivory"><div class="wrap split">
  <div>
    <span class="eyebrow">Uhrenservice</span>
    <h2>Batteriewechsel, Lederbänder, Revision</h2>
    <p>Ihre Uhr braucht eine neue Batterie oder ein neues Band? Wir wechseln die Batterie in kurzer Zeit und führen eine grosse Auswahl an Lederbändern. Revisionen und Reparaturen übernimmt unser Atelier.</p>
    <a class="btn ghost" href="/service/">Zum Uhrenservice</a>
  </div>
  <div class="media"><img src="/images/tissot/gifting-him.jpg" alt="Tissot Herrenuhr als Geschenk" loading="lazy"></div>
</div></section>
{cta_band()}
""", crumbs=[("Uhren", "/uhren/")], og_image=IMG["lg_mood"])


# ---------------------------------------------------------------- Brand pages
def brand_page(slug, name, title, desc, logo, hero_img, hero_alt, claim, intro, models, hero_contain=False):
    path = f"/uhren/{slug}/"
    cards = "".join(card("", m[0], m[1], m[2], m[3], name, price=m[4], ref=m[5], cover=m[6] if len(m) > 6 else False) for m in models)
    products = [product_schema(f"{name} {m[2]}", name, m[0], m[4], sku=m[5], url=path) for m in models if isinstance(m[4], int)]
    faq_html, faq_schema = faq_block([
        (f"Wo kann ich {name} Uhren in Zürich kaufen?",
         f"Bei Fiechter Uhren & Bijouterie an der Edisonstrasse 14 in 8050 Zürich-Oerlikon. Wir sind offizieller {name} Fachhändler und beraten Sie gerne persönlich."),
        (f"Kann ich ein bestimmtes {name} Modell reservieren?",
         f"Ja. Teilen Sie uns Ihr Wunschmodell per Telefon ({PHONE}) oder über das Terminformular mit – wir prüfen die Verfügbarkeit und legen die Uhr für Sie bereit."),
        (f"Bieten Sie Service für {name} Uhren an?",
         "Batteriewechsel und Bandwechsel erledigen wir direkt im Geschäft. Für Revisionen und Garantiefälle kümmern wir uns um die Abwicklung mit dem Hersteller."),
    ])
    contain = " contain" if hero_contain else ""
    cols = 4 if len(models) == 4 else 3
    page(path, title, desc, f"""
<div class="page-hero"><div class="wrap">
  <div>
    {crumbs_html([('Uhren', '/uhren/'), (name, path)])}
    <img class="brand-logo" src="/images/logos/{logo}" alt="{escape(name)} Logo">
    <h1>{escape(name)} Uhren in Zürich-Oerlikon</h1>
    <p class="lead"><em>{escape(claim)}</em> – {intro}</p>
    <a class="btn" href="/kontakt/#termin">{escape(name)} Beratung vereinbaren</a>
  </div>
  <div class="media{contain}"><img src="{hero_img}" alt="{escape(hero_alt)}" fetchpriority="high"></div>
</div></div>

<section><div class="wrap">
  <div class="section-head"><div><span class="eyebrow">Kollektionen</span><h2>{escape(name)} bei Fiechter</h2></div>
  <p class="lead" style="max-width:46ch">Eine Auswahl der Modelle, die wir führen. Fragen Sie nach Verfügbarkeit und weiteren Modellen.</p></div>
  <div class="grid c{cols}">{cards}</div>
  <p class="note-src">{PRICE_NOTE} Bilder: © {escape(name)}. Abbildungen können vom Lagerbestand abweichen.</p>
</div></section>

<section class="ivory"><div class="wrap" style="max-width:860px">
  <span class="eyebrow">Fragen</span>
  <h2>{escape(name)} in Zürich – gut zu wissen</h2>
  {faq_html}
</div></section>
{cta_band(f'{name} persönlich erleben')}
""", crumbs=[("Uhren", "/uhren/"), (name, path)], extra_schema=[faq_schema] + products, og_image=hero_img)


brand_page("longines", "Longines",
           "Longines Uhren Zürich-Oerlikon – offizieller Fachhändler | Fiechter",
           "Longines Uhren in Zürich-Oerlikon: Master Collection, Conquest, La Grande Classique, Mini DolceVita & HydroConquest. Offizieller Fachhändler mit Beratung.",
           "longines.svg", IMG["lg_mood"], "Longines Master Collection Chrono Monopusher", "Elegance is an attitude",
           "zeitlos elegante Uhren für Sie und Ihn, die Massstäbe setzen bei Design und Qualität. Als offizieller Longines Fachhändler in Zürich-Oerlikon zeigen wir Ihnen die wichtigsten Kollektionen der Marke mit der geflügelten Sanduhr.",
           [
               (IMG["lg_master"], "Longines Master Collection 34 mm L2.450.4.97.6 Automatik", "Master Collection 34 mm", "Seit 2005 Inbegriff der traditionellen Uhrmacherkunst von Longines – Automatik, frostblaues Zifferblatt.", 2450, "L2.450.4.97.6"),
               (IMG["lg_conquest"], "Longines Conquest 34 mm L3.430.5.80.6", "Conquest 34 mm", "Seit 1954 steht die Conquest für Leistung und Eleganz – mit weissem Perlmutt-Zifferblatt.", 3350, "L3.430.5.80.6"),
               (IMG["lg_lgc"], "Longines La Grande Classique 29 mm L4.512.4.87.6", "La Grande Classique 29 mm", "Seit 1992 ein Klassiker: äusserst flaches Profil und grosse Variantenvielfalt.", 1550, "L4.512.4.87.6"),
               (IMG["lg_dolcevita"], "Longines Mini DolceVita L5.200.4.87.6", "Mini DolceVita", "Ein Meisterwerk für moderne Frauen – Luxus und Eleganz im rechteckigen Gehäuse.", 2250, "L5.200.4.87.6"),
               (IMG["lg_hydro"], "Longines HydroConquest 42 mm L3.788.4.96.6", "HydroConquest 42 mm", "Die Taucheruhr von Longines mit Keramiklünette, Automatikwerk und blauem Zifferblatt.", 1850, "L3.788.4.96.6"),
           ])

brand_page("rado", "Rado",
           "Rado Uhren Zürich-Oerlikon – Captain Cook, Centrix | Fiechter",
           "Rado Uhren in Zürich-Oerlikon: Captain Cook, Centrix, True Square und True Thinline aus High-Tech-Keramik. Offizieller Rado Fachhändler mit Beratung.",
           "rado.svg", IMG["rado_cc_m"], "Rado Captain Cook Discover R32279312", "Master of Materials",
           "Rado hat die Uhr aus High-Tech-Keramik nicht nur perfektioniert, sondern erfunden. Farbecht, kratzfest und angenehm leicht – entdecken Sie die Kollektionen bei uns in Zürich-Oerlikon.",
           [
               (IMG["rado_cc_m"], "Rado Captain Cook Discover R32279312", "Captain Cook Discover", "Die Wahl für moderne Entdecker: Automatikwerk, 40.7 mm, Vintage-Details.", 3550, "R32279312"),
               (IMG["rado_centrix_m"], "Rado Centrix Open Heart Diamonds R30029952", "Centrix Open Heart Diamonds", "Die beliebteste Rado-Linie – hier als Automatik mit offenem Herz und Diamanten, 35 mm.", 3500, "R30029952"),
               (IMG["rado_ts_m"], "Rado True Square Diamonds R27181902", "True Square Diamonds", "Gehäuse und Band aus High-Tech-Keramik, 29.2 mm, mit Diamanten.", 1950, "R27181902"),
               (IMG["rado_tt_m"], "Rado True Round Thinline R27006912", "True Thinline", "Extraflach und federleicht – minimalistisches Design aus Keramik, 39 mm.", 2000, "R27006912"),
           ], hero_contain=True)

brand_page("tissot", "Tissot",
           "Tissot Uhren Zürich-Oerlikon – PRX, Ballade, Désir | Fiechter",
           "Tissot Uhren in Zürich-Oerlikon: PRX, Ballade, Désir und T-Touch Connect Solar. Offizieller Tissot Fachhändler – Beratung, Batteriewechsel & Service.",
           "tissot.svg", "/images/tissot/prx-40.png", "Tissot PRX 40 mm mit blauem Zifferblatt", "Focus forward",
           "Schweizer Uhren aus Le Locle mit einem hervorragenden Preis-Leistungs-Verhältnis. Von der Ikone PRX bis zur smarten T-Touch Connect – bei uns finden Sie die passende Tissot.",
           [
               ("/images/tissot/prx-40.png", "Tissot PRX 40 mm T137.410.11.041.00", "PRX 40 mm", "Die Neuinterpretation des ikonischen 70er-Jahre-Designs mit integriertem Stahlband.", 365, "T137.410.11.041.00"),
               ("/images/tissot/ballade-39.png", "Tissot Ballade 39 mm T156.408.11.033.00", "Ballade 39 mm", "Zeitlos schöne Automatikuhr mit grauem Zifferblatt und feinen Details.", 925, "T156.408.11.033.00"),
               ("/images/tissot/desir-29-6.png", "Tissot Désir 29.6 mm T152.223.11.493.00 Damenuhr", "Désir 29.6 mm", "Feminine Eleganz im kompakten Format, blaues Zifferblatt.", 395, "T152.223.11.493.00"),
               ("/images/tissot/t-touch-connect-solar.png", "Tissot T-Touch Connect Solar T121.420.44.051.00", "T-Touch Connect Solar", "Swiss Made Sportuhr mit Solarantrieb, Touchscreen und Connect-Funktionen.", 795, "T121.420.44.051.00"),
           ], hero_contain=True)

brand_page("certina", "Certina",
           "Certina Uhren Zürich-Oerlikon – DS Action, DS PH200M | Fiechter",
           "Certina Uhren in Zürich-Oerlikon: DS Action, DS Action Lady, DS PH200M und DS-7. Robuste Schweizer Sportuhren beim offiziellen Fachhändler.",
           "certina.svg", IMG["ce_mood"], "Certina Uhren Kampagnenbild", "Count on me",
           "robuste Schweizer Uhren aus Grenchen mit dem Double-Security-Konzept (DS). Präzise, wasserdicht und gebaut für ein aktives Leben.",
           [
               (IMG["ce_lady"], "Certina DS Action Lady Diamonds C032.051.22.096.00", "DS Action Lady Diamonds", "Sportlich-elegante Begleiterin mit grünem Zifferblatt und Diamanten, wasserdicht bis 200 m.", 560, "C032.051.22.096.00"),
               (IMG["ce_lady_auto"], "Certina DS Action Lady Powermatic 80 C032.207.11.336.00", "DS Action Lady Powermatic 80", "Die Automatikversion mit 80 Stunden Gangreserve und rosé Zifferblatt.", 795, "C032.207.11.336.00"),
               (IMG["ce_ph"], "Certina DS Super PH2000M C050.607.44.051.02 Titan", "DS Super PH2000M", "Maritimer Zeitmesser aus Titan, Automatik, wasserdicht bis 2000 m.", 1235, "C050.607.44.051.02"),
           ])

brand_page("citizen", "Citizen",
           "Citizen Uhren Zürich-Oerlikon – Eco-Drive, Promaster | Fiechter",
           "Citizen Uhren in Zürich-Oerlikon: Eco-Drive Funkuhren aus Super Titanium, Promaster Taucheruhren und Tsuyosa Automatik. Beratung beim Fachhändler.",
           "citizen.svg", "/images/citizen/at8390-55e.jpg", "Citizen Funkuhr AT8390-55E aus Super Titanium", "Better Starts Now",
           "Uhren aus Japan mit Eco-Drive: Licht genügt als Energiequelle, ein Batteriewechsel ist nicht mehr nötig. Von der robusten Taucheruhr bis zur funkgesteuerten Titanuhr finden Sie bei uns die passende Citizen.",
           [
               ("/images/citizen/at8390-55e.jpg", "Citizen Funkuhr AT8390-55E Super Titanium", "Radio Controlled AT8390-55E", "Funkgesteuerte Eco-Drive-Uhr aus Super Titanium, 40.5 mm, schwarzes Zifferblatt.", 695, "AT8390-55E"),
               ("/images/citizen/bn0268-01e.jpg", "Citizen Promaster Marine BN0268-01E Taucheruhr", "Promaster Marine", "Eco-Drive-Taucheruhr, wasserdicht bis 200 m, 40.55 mm, mit Kautschukband.", 299, "BN0268-01E"),
               ("/images/citizen/nk0032-56a.jpg", "Citizen Tsuyosa 60 NK0032-56A Automatik", "Tsuyosa 60", "Automatik im goldfarbenen Edelstahlgehäuse, 37 mm, silberfarbenes Zifferblatt.", 429, "NK0032-56A"),
               ("/images/citizen/bj6560-53w.jpg", "Citizen Photon BJ6560-53W Super Titanium", "Photon", "Eco-Drive aus Super Titanium, 39.6 mm, Zifferblatt in Schwarz und Blau.", 895, "BJ6560-53W"),
           ], hero_contain=True)

page("/uhren/qlocktwo/", "QLOCKTWO Wortuhr kaufen in Zürich-Oerlikon | Fiechter",
     "QLOCKTWO Wortuhren in Zürich-Oerlikon: EARTH, Creator's Editions und die Armbanduhr W. Design-Uhren, die die Zeit in Worten zeigen – bei Fiechter.",
     f"""
<div class="page-hero"><div class="wrap">
  <div>
    {crumbs_html([('Uhren', '/uhren/'), ('QLOCKTWO', '/uhren/qlocktwo/')])}
    <img class="brand-logo" src="/images/logos/qlocktwo.svg" alt="QLOCKTWO Logo">
    <h1>QLOCKTWO Wortuhren in Zürich</h1>
    <p class="lead"><em>Zeit in Worten</em> – die Zeitobjekte von QLOCKTWO sind von zeitloser Ästhetik und setzen in jedem Raum einen besonderen Akzent. Erhältlich in verschiedenen Grössen und Ausführungen.</p>
    <a class="btn" href="/kontakt/#termin">QLOCKTWO ansehen</a>
  </div>
  <div class="media"><img src="/images/qlocktwo/earth-45-umbra.jpg" alt="QLOCKTWO EARTH 45 Limited Creator's Edition Umbra" fetchpriority="high"></div>
</div></div>
<section><div class="wrap">
  <div class="grid c3">
    {card('', '/images/qlocktwo/earth-45-umbra.jpg', "QLOCKTWO EARTH Limited Creator's Edition UMBRA", "EARTH Limited Creator's Edition UMBRA", 'Handvergoldete Oberfläche, limitierte Auflage – neu bei uns.', 'QLOCKTWO', cover=True, price='request')}
    {card('', '/images/qlocktwo/earth-45-olive.jpg', 'QLOCKTWO EARTH 45 Olive', 'EARTH 45', 'Die Wanduhr, die die Zeit in Worten anzeigt – in vielen Farben und Sprachen.', 'QLOCKTWO', cover=True, price=1670, from_=True)}
    {card('', '/images/qlocktwo/earth-13-5-deep-black.jpg', 'QLOCKTWO EARTH 13.5 Deep Black', 'EARTH 13.5', 'Das kompakte Format für Schreibtisch und Sideboard.', 'QLOCKTWO', cover=True, price=1040)}
  </div>
  <p class="note-src">{PRICE_NOTE} Bilder: © QLOCKTWO.</p>
</div></section>
{cta_band('QLOCKTWO bei uns erleben')}
""", crumbs=[("Uhren", "/uhren/"), ("QLOCKTWO", "/uhren/qlocktwo/")],
     extra_schema=[product_schema("QLOCKTWO EARTH 45 Olive", "QLOCKTWO", "/images/qlocktwo/earth-45-olive.jpg", 1670, high=None, url="/uhren/qlocktwo/"),
                   product_schema("QLOCKTWO EARTH 13.5 Deep Black", "QLOCKTWO", "/images/qlocktwo/earth-13-5-deep-black.jpg", 1040, url="/uhren/qlocktwo/")], og_image="/images/qlocktwo/earth-45-umbra.jpg")

# ---------------------------------------------------------------- Schmuck overview
page("/schmuck/", "Schmuck Zürich-Oerlikon – MEISTER Ringe & Bijouterie | Fiechter",
     "Schmuck in Zürich-Oerlikon: MEISTER Verlobungsringe, Trauringe und Memoireringe beim Premium-Partner, dazu ausgewählter Schmuck und Goldschmiedearbeiten.",
     f"""
<div class="page-hero"><div class="wrap">
  <div>
    {crumbs_html([('Schmuck', '/schmuck/')])}
    <span class="eyebrow">Bijouterie</span>
    <h1>Schmuck und Ringe in Zürich-Oerlikon</h1>
    <p class="lead">Von der Frage aller Fragen bis zum Jahrestag: Bei uns finden Sie Verlobungsringe, Trauringe und Memoireringe der Manufaktur MEISTER sowie ausgewählten Schmuck – und einen Goldschmied, der sich um Ihre Lieblingsstücke kümmert.</p>
    <a class="btn" href="/kontakt/#termin">Ringberatung vereinbaren</a>
  </div>
  <div class="media"><img src="/images/shop/schmuck-neu-in-zuerich.jpg" alt="Goldener Ring und Armreif mit Diamanten" fetchpriority="high"></div>
</div></div>
<section><div class="wrap">
  <div class="grid c3">
    <a class="tile" href="/schmuck/verlobungsringe/"><div class="ph"><img src="/images/meister/verlobungsringe-mood.webp" alt="MEISTER Verlobungsringe" loading="lazy"></div><div class="cap"><span>Für die Frage aller Fragen</span><h3>Verlobungsringe</h3><span class="more">Entdecken{icon('arrow', 16)}</span></div></a>
    <a class="tile" href="/schmuck/trauringe/"><div class="ph"><img src="/images/meister/trauringe-mood.webp" alt="MEISTER Trauringe" loading="lazy"></div><div class="cap"><span>Für immer verbunden</span><h3>Trauringe</h3><span class="more">Entdecken{icon('arrow', 16)}</span></div></a>
    <a class="tile" href="/schmuck/trauringe/#memoire"><div class="ph"><img src="/images/meister/memoireringe-mood.webp" alt="MEISTER Memoireringe" loading="lazy"></div><div class="cap"><span>Für besondere Momente</span><h3>Memoireringe</h3><span class="more">Entdecken{icon('arrow', 16)}</span></div></a>
  </div>
</div></section>
<section class="ivory" id="meister"><div class="wrap split">
  <div>
    <img src="/images/logos/meister-premium-partner.svg" alt="MEISTER Premium-Partner" width="130" height="130" style="margin-bottom:24px" loading="lazy">
    <h2>Ihr MEISTER Premium-Partner in Zürich-Nord</h2>
    <p>Als Premium-Partner der Schmuckmanufaktur MEISTER haben wir das Privileg, Ihnen die vollständige Kollektion zu präsentieren. Dabei profitieren Sie von einzigartigen Premium-Vorteilen.</p>
    <p>Erleben Sie die aktuellen MEISTER Verlobungsringe, Trauringe und Memoireringe in hochwertigen Materialien und spüren Sie die Unterschiede in echtem Gold, echtem Platin und echten Diamanten.</p>
  </div>
  <div class="media"><img src="/images/meister/diamanten.webp" alt="Diamanten werden für einen MEISTER Ring ausgewählt" loading="lazy"></div>
</div></section>
{cta_band('Ringberatung mit Zeit und Ruhe')}
""", crumbs=[("Schmuck", "/schmuck/")], og_image="/images/meister/verlobungsringe-mood.webp")

# ---------------------------------------------------------------- Verlobungsringe
faq_vr, faq_vr_schema = faq_block([
    ("Wie finde ich die richtige Ringgrösse für den Verlobungsring?",
     "Bringen Sie einen Ring mit, der passt – oder kommen Sie direkt mit Ihrer Partnerin oder Ihrem Partner vorbei. Falls der Ring eine Überraschung bleiben soll, beraten wir Sie gerne, wie Sie die Grösse unauffällig herausfinden. Eine spätere Anpassung ist bei vielen Modellen möglich."),
    ("Welche Materialien gibt es für MEISTER Verlobungsringe?",
     "MEISTER Verlobungsringe gibt es in Gelbgold, Weissgold, Rotgold (Roségold), Platin und Bicolor – meist mit Brillant. Bei uns sehen und spüren Sie die Materialien im Original."),
    ("Führen Sie Verlobungsringe für jedes Budget?",
     "Ja. Neben den Ringen der Manufaktur MEISTER führen wir eine Auswahl an Antragsringen verschiedener Hersteller – für jeden Geschmack und jedes Budget."),
    ("Brauche ich einen Termin?",
     "Sie sind jederzeit während der Öffnungszeiten willkommen. Mit einem Termin nehmen wir uns aber garantiert Zeit für Sie und legen passende Modelle bereit."),
])

VR = [
    ("verlobungsring-platin-2210.png", "MEISTER Verlobungsring Platin mit Brillant 111.2210", "Solitär in Platin", "Klassischer Solitär mit Brillant – das zeitlose Versprechen.", "111.2210", 2260, 4145),
    ("verlobungsring-gelbgold-2210.png", "MEISTER Verlobungsring Gelbgold mit Brillant 111.2210", "Solitär in Gelbgold", "Warmes Gelbgold, schlichte Fassung, grosse Wirkung.", "111.2210", 2260, 4145),
    ("verlobungsring-weissgold-2176-027.png", "MEISTER Verlobungsring Weissgold mit Brillant 111.2176", "Weissgold mit Brillant", "Modern und klar – Weissgold mit funkelndem Brillanten.", "111.2176", 1565, 3905),
    ("verlobungsring-platin-2220.png", "MEISTER Verlobungsring Platin mit Brillanten in der Schiene 111.2220", "Platin mit Brillantschiene", "Zusätzliche Brillanten in der Ringschiene für mehr Glanz.", "111.2220", 3465, 5330),
]
ring_cards = "".join(card("", f"/images/meister/{f}", alt, t, txt, "MEISTER", price=lo, ref=ref, from_=True) for f, alt, t, txt, ref, lo, hi in VR)
vr_products = [product_schema(f"MEISTER Verlobungsring {t}", "MEISTER", f"/images/meister/{f}", lo, sku=ref, high=hi) for f, alt, t, txt, ref, lo, hi in VR]
MEISTER_NOTE = "Preise gemäss MEISTER Ring-Konfigurator in CHF inkl. MwSt., Stand Dezember 2026; der Endpreis hängt von Material, Breite, Grösse und Steinbesatz ab."

page("/schmuck/verlobungsringe/", "Verlobungsringe Zürich-Oerlikon – MEISTER Premium-Partner | Fiechter",
     "Verlobungsringe in Zürich: MEISTER Verlobungsringe in Gold & Platin mit Brillant beim Premium-Partner in Oerlikon. Für jedes Budget. Jetzt Beratung vereinbaren.",
     f"""
<div class="page-hero"><div class="wrap">
  <div>
    {crumbs_html([('Schmuck', '/schmuck/'), ('Verlobungsringe', '/schmuck/verlobungsringe/')])}
    <span class="eyebrow">MEISTER Premium-Partner</span>
    <h1>Verlobungsringe in Zürich-Oerlikon</h1>
    <p class="lead">Krönen Sie Ihren besonderen Tag mit einem Ring, der ganz Ihrer Persönlichkeit entspricht. Wir führen ein breites Sortiment an Verlobungsringen für jeden Geschmack und jedes Budget – allen voran die vollständige Kollektion der Manufaktur MEISTER.</p>
    <a class="btn" href="/kontakt/#termin">Unverbindliche Beratung vereinbaren</a>
  </div>
  <div class="media"><img src="/images/meister/verlobungsringe-mood.webp" alt="Paar mit MEISTER Verlobungsring" fetchpriority="high" style="object-position:center 30%"></div>
</div></div>

<section><div class="wrap">
  <div class="section-head"><div><span class="eyebrow">Auswahl</span><h2>MEISTER Verlobungsringe</h2></div>
  <p class="lead" style="max-width:46ch">In Gelbgold, Weissgold, Rotgold und Platin – jeder Ring wird einzeln für Sie gefertigt.</p></div>
  <div class="grid c4 keep2">{ring_cards}</div>
  <p class="note-src">{MEISTER_NOTE} Bilder: © MEISTER. Weitere Modelle bei uns im Geschäft.</p>
</div></section>

<section class="ivory"><div class="wrap split">
  <div>
    <span class="eyebrow">Ihre Vorteile</span>
    <h2>Warum Sie Ihren Verlobungsring bei uns finden</h2>
    <ul style="padding-left:1.1em;color:var(--muted)">
      <li>Vollständige MEISTER Kollektion zum Anprobieren</li>
      <li>Echtes Gold, echtes Platin, echte Diamanten – keine Muster</li>
      <li>Speziell geschulte Ringexperten mit viel Zeit für Sie</li>
      <li>Antragsringe verschiedener Hersteller für jedes Budget</li>
      <li>Eigener Goldschmied für Grössenanpassungen</li>
    </ul>
    <a class="btn" href="/kontakt/#termin">Termin vereinbaren</a>
  </div>
  <div class="media"><img src="/images/meister/handarbeit.webp" alt="Ring wird in Handarbeit gefertigt" loading="lazy"></div>
</div></section>

<section><div class="wrap" style="max-width:860px">
  <span class="eyebrow">Häufige Fragen</span>
  <h2>Verlobungsring kaufen in Zürich</h2>
  {faq_vr}
  <p style="margin-top:28px">Schon verlobt? Entdecken Sie unsere <a href="/schmuck/trauringe/">MEISTER Trauringe</a>.</p>
</div></section>
{cta_band('Bereit für die Frage aller Fragen?')}
""", crumbs=[("Schmuck", "/schmuck/"), ("Verlobungsringe", "/schmuck/verlobungsringe/")], extra_schema=[faq_vr_schema] + vr_products,
     og_image="/images/meister/verlobungsringe-mood.webp")

# ---------------------------------------------------------------- Trauringe
faq_tr, faq_tr_schema = faq_block([
    ("Wie lange dauert die Fertigung von MEISTER Trauringen?",
     "MEISTER Trauringe werden einzeln für Sie gefertigt. Die genaue Lieferzeit hängt vom Modell ab – planen Sie am besten einige Wochen vor der Hochzeit ein. Wir informieren Sie bei der Beratung verbindlich."),
    ("Kann ich unsere Trauringe gravieren lassen?",
     "Ja, MEISTER Trauringe können individuell graviert werden – mit Namen, Datum oder einem persönlichen Motiv."),
    ("Welches Material eignet sich für Eheringe?",
     "Gelbgold, Weissgold, Rotgold, Platin oder Bicolor – jedes Material hat seinen Charakter. Bei uns vergleichen Sie die Originale direkt nebeneinander."),
])
TR = [
    ("trauringe-weissgold-1574.png", "MEISTER Trauringe Weissgold Paar 110.1574", "Klassisch in Weissgold", "Zeitlos schlicht, perfekt verarbeitet.", "110.1574", 835, 4080),
    ("trauringe-gelbgold-9084.png", "MEISTER Trauringe CLASSICS Gelbgold mit Diamanten 112.9084", "Gelbgold mit Diamanten", "Geschwungene Form mit Diamantbesatz.", "112.9084", 3540, 7075),
    ("trauringe-platin-9085.png", "MEISTER Trauringe CLASSICS Platin mit Diamanten 112.9085", "Platin mit Diamantreihe", "Das edelste Material für den Bund fürs Leben.", "112.9085", 4455, 8630),
    ("trauringe-rotgold-weissgold-8866.png", "MEISTER Trauringe CLASSICS Rotgold und Weissgold 112.8866", "Bicolor Rotgold & Weissgold", "Zwei Farben, ein Versprechen.", "112.8866", 3930, 5840),
]
tr_cards = "".join(card("", f"/images/meister/{f}", alt, t, txt, "MEISTER", price=lo, ref=ref, from_=True) for f, alt, t, txt, ref, lo, hi in TR)
tr_products = [product_schema(f"MEISTER Trauringe {t}", "MEISTER", f"/images/meister/{f}", lo, sku=ref, high=hi) for f, alt, t, txt, ref, lo, hi in TR]

page("/schmuck/trauringe/", "Trauringe & Eheringe Zürich-Oerlikon – MEISTER | Fiechter",
     "Trauringe und Eheringe in Zürich-Oerlikon: MEISTER Trauringe in Gold, Platin & Bicolor, einzeln gefertigt und gravierbar. Beratung beim MEISTER Premium-Partner.",
     f"""
<div class="page-hero"><div class="wrap">
  <div>
    {crumbs_html([('Schmuck', '/schmuck/'), ('Trauringe', '/schmuck/trauringe/')])}
    <span class="eyebrow">MEISTER Premium-Partner</span>
    <h1>Trauringe und Eheringe in Zürich-Oerlikon</h1>
    <p class="lead">Unvergleichliche Botschafter grosser Gefühle: In der MEISTER Manufaktur entstehen Trauringe, die einzeln für Sie gefertigt werden. Als Premium-Partner zeigen wir Ihnen die vollständige Kollektion.</p>
    <a class="btn" href="/kontakt/#termin">Trauring-Beratung vereinbaren</a>
  </div>
  <div class="media"><img src="/images/meister/trauringe-mood.webp" alt="Brautpaar mit MEISTER Trauringen" fetchpriority="high" style="object-position:center 30%"></div>
</div></div>
<section><div class="wrap">
  <div class="section-head"><div><span class="eyebrow">Auswahl</span><h2>MEISTER Trauringe</h2></div></div>
  <div class="grid c4 keep2">{tr_cards}</div>
  <p class="note-src">Paarpreise inkl. Gravur. {MEISTER_NOTE} Bilder: © MEISTER.</p>
</div></section>
<section class="ivory"><div class="wrap split">
  <div>
    <span class="eyebrow">Individuell</span>
    <h2>Ihr Ring, Ihre Gravur</h2>
    <p>Wählen Sie Material, Breite, Oberfläche und Steinbesatz – und machen Sie Ihre Ringe mit einer persönlichen Gravur unverwechselbar. Unsere Ringexperten begleiten Sie Schritt für Schritt.</p>
    <a class="btn" href="/kontakt/#termin">Termin vereinbaren</a>
  </div>
  <div class="media"><img src="/images/meister/gravur.webp" alt="Gravur in einem MEISTER Ring" loading="lazy" style="aspect-ratio:4/3"></div>
</div></section>
<section id="memoire"><div class="wrap split rev">
  <div>
    <span class="eyebrow">Memoireringe</span>
    <h2>Für Jahrestage und besondere Momente</h2>
    <p>Ein Memoirering mit rundum gefassten Diamanten ist das perfekte Geschenk zur Geburt, zum Hochzeitstag oder einfach aus Liebe. Entdecken Sie die MEISTER Memoireringe bei uns.</p>
  </div>
  <div class="media"><img src="/images/meister/memoireringe-mood.webp" alt="MEISTER Memoirering" loading="lazy"></div>
</div></section>
<section class="ivory"><div class="wrap" style="max-width:860px">
  <span class="eyebrow">Häufige Fragen</span>
  <h2>Trauringe kaufen in Zürich</h2>
  {faq_tr}
  <p style="margin-top:28px">Noch auf der Suche nach dem Antrag? Zu unseren <a href="/schmuck/verlobungsringe/">Verlobungsringen</a>.</p>
</div></section>
{cta_band('Finden Sie Ihre Trauringe')}
""", crumbs=[("Schmuck", "/schmuck/"), ("Trauringe", "/schmuck/trauringe/")], extra_schema=[faq_tr_schema] + tr_products,
     og_image="/images/meister/trauringe-mood.webp")

# ---------------------------------------------------------------- Service
page("/service/", "Uhrenservice & Goldschmied Zürich-Oerlikon | Fiechter",
     "Batteriewechsel, Lederbänder, Uhrenreparatur, Goldschmiedearbeiten und Altgold-Ankauf in Zürich-Oerlikon. Schnell und fachgerecht im eigenen Atelier.",
     f"""
<div class="page-hero"><div class="wrap">
  <div>
    {crumbs_html([('Service', '/service/')])}
    <span class="eyebrow">Dienstleistungen</span>
    <h1>Uhrenservice und Goldschmied in Zürich-Oerlikon</h1>
    <p class="lead">Ihre Lieblingsstücke sind bei uns in guten Händen – vom schnellen Batteriewechsel bis zur Goldschmiedearbeit.</p>
    <a class="btn" href="tel:{PHONE_LINK}">Anrufen: {PHONE}</a>
  </div>
  <div class="media"><img src="/images/meister/handarbeit.webp" alt="Goldschmied bei der Arbeit" fetchpriority="high"></div>
</div></div>
<section><div class="wrap">
  <div class="grid c2">
    <div class="card svc">{icon('clock', 40)}<div class="body"><span class="meta">Uhren</span><h3>Batteriewechsel und neue Lederbänder</h3><p>Ihre Uhr benötigt eine neue Batterie oder ein neues Lederband? Wir wechseln die Batterie in kurzer Zeit und führen eine grosse Auswahl an Lederbändern.</p></div></div>
    <div class="card svc">{icon('wrench', 40)}<div class="body"><span class="meta">Uhren</span><h3>Uhrenreparatur und Revision</h3><p>Unser Atelier übernimmt Reparaturen und Revisionen – für die Marken unseres Sortiments wickeln wir auch Garantiefälle mit dem Hersteller ab.</p></div></div>
    <div class="card svc">{icon('pen', 40)}<div class="body"><span class="meta">Schmuck</span><h3>Goldschmiedearbeiten</h3><p>Kette gerissen, Ring zu klein oder ein Stein verloren? Unser Goldschmied kümmert sich um Ihr Lieblingsstück. Auch Perlenketten knüpfen wir neu.</p></div></div>
    <div class="card svc">{icon('award', 40)}<div class="body"><span class="meta">Ankauf</span><h3>Ankauf von Altgold</h3><p>Wir kaufen Ihr Altgold zu fairen Preisen zum Tageskurs. Wir sind Inhaber einer amtlichen Ankäuferlizenz. Bitte bringen Sie einen Ausweis mit.</p></div></div>
    <div class="card svc">{icon('gift', 40)}<div class="body"><span class="meta">Geschenk</span><h3>Gutscheine</h3><p>Lassen Sie die beschenkte Person selbst aussuchen: Unsere Gutscheinkarte laden wir mit einem individuellen Betrag und überreichen sie in attraktiver Verpackung mit persönlicher Widmung.</p></div></div>
    <div class="card svc">{icon('diamond', 40)}<div class="body"><span class="meta">Ringe</span><h3>Ringgrösse anpassen</h3><p>Ihr Ring sitzt nicht mehr perfekt? Wir passen viele Modelle in der Grösse an – fragen Sie uns.</p></div></div>
  </div>
</div></section>
{cta_band('Fragen zu Ihrer Uhr oder Ihrem Schmuck?', 'Kommen Sie während der Öffnungszeiten vorbei oder rufen Sie uns an – wir beraten Sie gerne.')}
""", crumbs=[("Service", "/service/")])

# ---------------------------------------------------------------- Über uns
page("/ueber-uns/", "Über uns – Fiechter Uhren & Bijouterie seit 1960 in Zürich",
     "Seit 1960 Uhren und Schmuck in Zürich: die Geschichte der Familie Fiechter – von Schwamendingen nach Oerlikon, heute in zweiter Generation an der Edisonstrasse.",
     f"""
<div class="page-hero"><div class="wrap">
  <div>
    {crumbs_html([('Über uns', '/ueber-uns/')])}
    <span class="eyebrow">Geschichte</span>
    <h1>Seit 1960 in Zürich-Nord zu Hause</h1>
    <p class="lead">Markenartikel bester Qualität, ein umfassender Nachverkaufsdienst und fundierte Beratung – und im Zentrum unsere Kundschaft als Massstab für alles, was wir tun.</p>
  </div>
  <div class="media contain"><img src="/images/logos/fiechter-logo.svg" alt="Fiechter Uhren Bijouterie Est. 1960" fetchpriority="high"></div>
</div></div>
<section><div class="wrap" style="max-width:900px">
  <div class="timeline">
    <div class="item"><span class="year">Bis 1959</span><p>Kurt Fiechter sen., geboren 1927, wächst als eines von 16 Kindern in Tecknau (BL) auf. Über die Uhrenfabrik BASIS-Watch findet er früh den Weg in die Uhrenbranche und gründet Anfang der 50er-Jahre mit vier Brüdern die Firma «Gebrüder Fiechter» – Montage von Armbanduhren, Laden und Reparatur-Atelier.</p></div>
    <div class="item"><span class="year">1960</span><p>Am 1. April eröffnet Kurt Fiechter sen. mit seinem Bruder Max den ersten Laden mit Atelier an der Saatlenstrasse 14 in Zürich-Schwamendingen. 1966 folgt der Umzug in ein grösseres Ladenlokal an der Saatlenstrasse 17.</p></div>
    <div class="item"><span class="year">1970er</span><p>Kurt Fiechter übernimmt die Firma als alleiniger Eigentümer, gründet den Schmuck-Grosshandel ORO GmbH und eröffnet 1978 einen zweiten Laden an der Querstrasse 11 in Zürich-Oerlikon.</p></div>
    <div class="item"><span class="year">1980er & 90er</span><p>1983 tritt Sohn Kurt jun. ins Unternehmen ein und absolviert neben der kaufmännischen Ausbildung eine Zweitausbildung als Uhrmacher. Die Filiale in Oerlikon wird umgebaut und modernisiert.</p></div>
    <div class="item"><span class="year">2000er</span><p>Mit Kurt Fiechter jun. übernimmt die zweite Generation. Das Geschäft konzentriert sich auf Oerlikon und bezieht nach nur sechs Monaten Planungs- und Bauzeit das komplett neue Ladenlokal an der Edisonstrasse 14.</p></div>
    <div class="item"><span class="year">Heute</span><p>Offizieller Fachhändler für Longines, Rado, Tissot, Certina und QLOCKTWO, MEISTER Premium-Partner – mit eigenem Atelier und Goldschmied.</p></div>
  </div>
</div></section>
{cta_band('Besuchen Sie uns in Oerlikon')}
""", crumbs=[("Über uns", "/ueber-uns/")])

# ---------------------------------------------------------------- Kontakt
page("/kontakt/", "Kontakt & Öffnungszeiten | Fiechter Zürich-Oerlikon",
     "Fiechter Uhren & Bijouterie, Edisonstrasse 14, 8050 Zürich-Oerlikon. Di–Fr 09:00–18:30, Sa 09:00–16:00. Tel. +41 44 312 19 49. Jetzt Beratungstermin anfragen.",
     f"""
<div class="page-hero"><div class="wrap">
  <div>
    {crumbs_html([('Kontakt', '/kontakt/')])}
    <span class="eyebrow">Kontakt</span>
    <h1>Besuchen Sie uns in Zürich-Oerlikon</h1>
    <p class="lead">Wenige Gehminuten vom Bahnhof Zürich Oerlikon. Wir freuen uns auf Ihren Besuch – mit oder ohne Termin.</p>
    <a class="btn" href="{MAPS}" target="_blank" rel="noopener">Route planen</a>
  </div>
  <div class="map-placeholder">
    <div>{icon('location', 48)}
      <p style="font-family:var(--serif);font-size:1.5rem;color:var(--ink);margin-bottom:6px">Edisonstrasse 14<br>8050 Zürich-Oerlikon</p>
      <p>Karte (Google Maps oder OpenStreetMap) hier einbetten – erst nach Einwilligung laden.</p>
    </div>
  </div>
</div></div>
<section><div class="wrap info">
  <div>{icon('location', 36)}<h3>Adresse</h3><p>Fiechter Uhren &amp; Bijouterie<br>Edisonstrasse 14<br>8050 Zürich-Oerlikon</p></div>
  <div>{icon('clock', 36)}<h3>Öffnungszeiten</h3><dl class="hours"><dt>Montag</dt><dd>geschlossen</dd><dt>Di–Fr</dt><dd>09:00–18:30</dd><dt>Samstag</dt><dd>09:00–16:00</dd><dt>Sonntag</dt><dd>geschlossen</dd></dl></div>
  <div>{icon('call', 36)}<h3>Telefon &amp; E-Mail</h3><p><a href="tel:{PHONE_LINK}">{PHONE}</a><br>Fax +41 44 312 19 14<br><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
</div></section>
<section class="ivory" id="termin"><div class="wrap" style="max-width:860px">
  <span class="eyebrow">Termin vereinbaren</span>
  <h2>Beratungstermin anfragen</h2>
  <p class="lead">Teilen Sie uns mit, was Sie interessiert – wir bestätigen Ihren Termin per Telefon oder E-Mail.</p>
  <form class="booking" id="booking">
    <label>Name<input name="name" required autocomplete="name"></label>
    <label>Telefon<input name="phone" type="tel" autocomplete="tel"></label>
    <label class="full">E-Mail<input name="email" type="email" required autocomplete="email"></label>
    <label>Thema
      <select name="topic">
        <option>Verlobungsringe</option><option>Trauringe</option><option>Uhren</option>
        <option>Uhrenservice / Reparatur</option><option>Goldschmied</option><option>Anderes</option>
      </select>
    </label>
    <label>Wunschdatum<input name="date" type="date"></label>
    <label class="full">Nachricht<textarea name="message" placeholder="z. B. Marke, Modell, Budget, Ringgrösse …"></textarea></label>
    <div class="full"><button class="btn" type="submit">Anfrage senden</button></div>
    <p class="form-note full">Ihre Angaben verwenden wir nur zur Bearbeitung Ihrer Anfrage. Mehr in der <a href="/datenschutz/">Datenschutzerklärung</a>.</p>
  </form>
</div></section>
""", crumbs=[("Kontakt", "/kontakt/")])

# ---------------------------------------------------------------- Legal placeholders
for slug, name, old in [("impressum", "Impressum", "https://fiechter.ch/impressum/"),
                        ("datenschutz", "Datenschutzerklärung", "https://fiechter.ch/datenschutzerklarung/")]:
    page(f"/{slug}/", f"{name} – Fiechter Uhren & Bijouterie", f"{name} der Fiechter Uhren & Bijouterie, Zürich-Oerlikon.",
         f"""<section><div class="wrap prose" style="max-width:860px">
{crumbs_html([(name, f'/{slug}/')])}
<h1>{name}</h1>
<p><strong>Platzhalter im Mockup:</strong> Den rechtsgültigen Text von <a href="{old}">{old}</a> übernehmen und nach Schweizer DSG prüfen lassen.</p>
</div></section>""", crumbs=[(name, f"/{slug}/")])

# Redirects from the old WordPress URLs (Apache .htaccess; for WordPress use the Redirection plugin instead)
REDIRECTS = {
    "/uhren-longines/": "/uhren/longines/", "/uhren-rado/": "/uhren/rado/", "/tissot/": "/uhren/tissot/",
    "/certina/": "/uhren/certina/", "/qlocktwo/": "/uhren/qlocktwo/", "/verlobungsringe/": "/schmuck/verlobungsringe/",
    "/trauringe/": "/schmuck/trauringe/", "/dienstleistungen/": "/service/", "/geschichte/": "/ueber-uns/",
    "/datenschutzerklarung/": "/datenschutz/", "/qlocktwo-umbra/": "/uhren/qlocktwo/",
}
with open(os.path.join(ROOT, ".htaccess"), "w") as f:
    f.write("# 301 redirects: old fiechter.ch URLs -> new structure\n")
    for old, new in REDIRECTS.items():
        f.write(f"Redirect 301 {old} {SITE}{new}\n")

# Vercel ignores .htaccess: write the same redirects to vercel.json at the repo root,
# which also tells Vercel to serve this folder as a static site.
with open(os.path.join(ROOT, "..", "vercel.json"), "w") as f:
    json.dump({
        "$schema": "https://openapi.vercel.sh/vercel.json",
        "framework": None,
        "buildCommand": "",
        "installCommand": "",
        "outputDirectory": "website",
        "trailingSlash": True,
        "redirects": [{"source": old.rstrip("/") + "{/}?", "destination": new, "permanent": True} for old, new in REDIRECTS.items()],
    }, f, indent=2, ensure_ascii=False)

# ---------------------------------------------------------------- robots, sitemap, favicon
with open(os.path.join(ROOT, "robots.txt"), "w") as f:
    f.write(f"User-agent: *\nAllow: /\nDisallow: /wp-admin/\nAllow: /wp-admin/admin-ajax.php\n\nSitemap: {SITE}/sitemap.xml\n")

with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for p in PAGES:
        prio = "1.0" if p == "/" else ("0.9" if p.count("/") <= 3 else "0.7")
        f.write(f"  <url><loc>{SITE}{p}</loc><priority>{prio}</priority></url>\n")
    f.write("</urlset>\n")

with open(os.path.join(ROOT, "images/logos/favicon.svg"), "w") as f:
    f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#184f90"/>'
            '<text x="32" y="46" font-family="Arial Black,Arial,sans-serif" font-weight="900" font-size="40" fill="#fff" text-anchor="middle">f</text></svg>')

print("Built", len(PAGES), "pages:", ", ".join(PAGES))
