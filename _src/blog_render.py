import json, re, html, os
from partials import *
import blog_a, blog_b, blog_c, blog_d

ARTICLES = blog_a.ARTICLES + blog_b.ARTICLES + blog_c.ARTICLES + blog_d.ARTICLES
from blog_extra import EXTRA
for _a in ARTICLES:
    _a["sections"] = list(_a["sections"]) + EXTRA.get(_a["slug"], [])
DATE = "2026-12-04"
DATE_FR = "4 décembre 2026"

def words(a):
    txt = " ".join([a["short"], a["intro"], a["conclusion"]] + [h + " " + b for h, b in a["sections"]] + [q + " " + r for q, r in a["faq"]])
    return len(re.sub(r"<[^>]+>", " ", txt).split())

def slugify(t):
    import unicodedata
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")[:60]

def cover(a, out_dir):
    from PIL import Image, ImageDraw, ImageFont
    W, H = 1200, 630
    im = Image.new("RGB", (W, H), "#0B0F1A")
    d = ImageDraw.Draw(im)
    for i in range(H):  # léger dégradé bleu en haut à droite
        pass
    d.ellipse((700, -300, 1500, 400), fill="#132a5e")
    d.ellipse((820, -200, 1400, 300), fill="#1d3f8f")
    fb = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    fr = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    for c in ["/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]:
        if os.path.exists(c): fb = c
    ft = ImageFont.truetype(fb, 58); fs = ImageFont.truetype(fr, 28); fk = ImageFont.truetype(fb, 26)
    d.rounded_rectangle((70, 70, 70 + d.textlength(a["cat"].upper(), font=fk) + 40, 120), 25, fill="#2563EB")
    d.text((90, 80), a["cat"].upper(), font=fk, fill="#F8FAFC")
    words_ = a["h1"].split(); lines = []; cur = ""
    for w_ in words_:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=ft) > 1040: lines.append(cur); cur = w_
        else: cur = t
    lines.append(cur)
    y = 170
    for ln in lines[:5]:
        d.text((70, y), ln, font=ft, fill="#F8FAFC"); y += 72
    d.text((70, 560), "Next Business  ·  nxtbusiness.cloud", font=fs, fill="#60A5FA")
    p = os.path.join(out_dir, a["slug"] + ".webp")
    im.save(p, "WEBP", quality=78, method=6)
    return p

def page(a, related):
    path = "/blog/" + a["slug"]
    url = SITE + path
    toc = "".join(f'<li><a href="#{slugify(h)}">{h}</a></li>' for h, _ in a["sections"])
    secs = "".join(f'<section class="post__s" id="{slugify(h)}"><h2>{h}</h2>{b}</section>' for h, b in a["sections"])
    faq = "".join(f'<details><summary>{q}</summary><div class="a"><p>{r}</p></div></details>' for q, r in a["faq"])
    srcs = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{html.escape(t)}</a></li>' for t, u in a["sources"])
    rel = "".join(f'<a class="card" href="/blog/{r["slug"]}"><span class="tag">{r["cat"]}</span><h3>{r["h1"]}</h3><span class="more">Lire l\'article →</span></a>' for r in related)
    mins = max(3, round(words(a) / 200))
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "BlogPosting", "@id": url + "#article", "headline": a["h1"], "description": a["meta"], "image": f"{SITE}/assets/blog/{a['slug']}.webp",
         "datePublished": DATE, "dateModified": DATE, "inLanguage": "fr-FR", "mainEntityOfPage": url,
         "author": {"@type": "Organization", "name": "Next Business", "url": SITE + "/"}, "publisher": {"@id": SITE + "/#organization"},
         "about": a["kw"], "citation": [u for _, u in a["sources"]]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Accueil", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
            {"@type": "ListItem", "position": 3, "name": a["h1"], "item": url}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in a["faq"]]}]}
    jsonld = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>"
    body = f'''<main id="main">
<section class="phero phero--post"><div class="wrap post__wrap">
<nav class="crumbs" aria-label="Fil d'Ariane"><a href="/">Accueil</a> / <a href="/blog">Blog</a> / <span>{a["cat"]}</span></nav>
<span class="tag">{a["cat"]}</span>
<h1>{a["h1"]}</h1>
<p class="post__meta">Par l'équipe Next Business, agence web à Rouen · {mins} min de lecture · Publié le {DATE_FR}</p>
</div></section>
<article class="post"><div class="wrap post__wrap">
<img class="post__cover" src="/assets/blog/{a["slug"]}.webp" alt="{html.escape(a["h1"])}" width="1200" height="630">
<p class="post__short"><strong>En bref :</strong> {a["short"]}</p>
<nav class="toc" aria-label="Sommaire"><strong>Sommaire</strong><ol>{toc}</ol></nav>
{a["intro"]}
{secs}
<section class="post__s" id="conclusion"><h2>Conclusion</h2>{a["conclusion"]}</section>
<div class="post__cta"><p><strong>Diagnostic gratuit de 15 minutes.</strong> On regarde votre fiche Google, votre site et vos concurrents, et on vous dit par où commencer.</p><div class="hero__cta" style="margin-top:12px"><a class="btn" href="/#diagnostic">Mon diagnostic gratuit {I["arr"]}</a><a class="btn btn--ghost" href="{TEL_HREF}">{TEL}</a></div></div>
<section class="post__s" id="faq"><h2>Questions fréquentes</h2><div class="faq">{faq}</div></section>
<section class="post__s post__src" id="sources"><h2>Sources</h2><ul>{srcs}</ul></section>
</div></article>
<section class="sec sec--tight"><div class="wrap"><h2 style="font-size:1.6rem">À lire aussi</h2><div class="grid g3" style="margin-top:24px">{rel}</div></div></section>
{contact_block()}
</main>
'''
    return head(a["title"] + " | Next Business", a["meta"], path, jsonld) + header() + body + footer()

def listing_html():
    cards = "".join(f'<a class="card" href="/blog/{a["slug"]}"><span class="tag">{a["cat"]}</span><h3>{a["h1"]}</h3><p>{a["meta"]}</p><span class="more">Lire →</span></a>' for a in ARTICLES)
    return f'<section class="sec" style="padding-top:40px" id="nouveaux-articles"><div class="wrap"><p class="eyebrow">Nouveaux articles · décembre 2026</p><h2 style="font-size:1.8rem">Sites internet, fiches Google et risques de suspension</h2><div class="grid g3" style="margin-top:28px">{cards}</div></div></section>'

def build(out_root):
    os.makedirs(os.path.join(out_root, "blog"), exist_ok=True)
    os.makedirs(os.path.join(out_root, "assets/blog"), exist_ok=True)
    n = len(ARTICLES)
    for i, a in enumerate(ARTICLES):
        cover(a, os.path.join(out_root, "assets/blog"))
        same = [x for x in ARTICLES if x is not a and x["cat"] == a["cat"]][:2]
        other = [ARTICLES[(i + 7) % n]]
        rel = (same + other)[:3]
        open(os.path.join(out_root, "blog", a["slug"] + ".html"), "w").write(page(a, rel))
    open(os.path.join(out_root, "assets", "blog-new.html"), "w").write(listing_html())
    return [("/blog/" + a["slug"]) for a in ARTICLES]
