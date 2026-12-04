import html
from partials import *
from reviews import shown, card, TOTAL
from pages_other import crumbs, bc_ld, ld, ORG
import cities_a, cities_b, cities_c

CITIES = cities_a.C + cities_b.C + cities_c.C
BY = {c["slug"]: c for c in CITIES}

def link_of(slug):
    n = BY[slug]["name"] if slug in BY else None
    return n

def page(c):
    path = "/agence-web-" + c["slug"]
    n = c["name"]
    title = c["title"]
    desc = c["desc"]
    byn = {r[0]: r for r in shown()}
    rev_html = "".join(card(byn[x], GMB) for x in c["reviews"] if x in byn)
    voice = c.get("voice", "").replace("@@MIC@@", I["mic"])
    faq = c["faq"]
    faq_html = "".join(f'<details><summary>{q}</summary><div class="a"><p>{a}</p></div></details>' for q, a in faq)
    ctx = "".join(f"<p>{p}</p>" for p in c["ctx"])
    rows = "".join(f"<tr><td><strong>{q}</strong></td><td>{w}</td></tr>" for q, w in c["searches"])
    steps = "".join(f'<div class="step rv"><h3>{t}</h3><p>{p}</p></div>' for t, p in c["steps"])
    near = "".join(f'<li><a href="/agence-web-{s}">Agence web à {nm}</a></li>' for nm, s in c["near"])
    graph = [
        {"@type": "WebPage", "@id": SITE + path + "#webpage", "url": SITE + path, "name": title, "description": desc, "inLanguage": "fr-FR", "about": ORG, "dateModified": "2026-12-04"},
        {"@type": "Service", "name": f"Agence web à {n} : création de site et référencement Google", "provider": ORG,
         "areaServed": {"@type": "City", "name": n}, "url": SITE + path},
        bc_ld([(f"Agence web à {n}", path)]),
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
    ]
    proof = c["proof"]
    body = f'''<main id="main">
<section class="phero"><div class="wrap">
{crumbs([(f"Agence web à {n}", path)])}
<p class="eyebrow">{c["eyebrow"]}</p>
<h1>{c["h1"]}</h1>
<p class="sec__lead" style="color:var(--soft)">{c["lead"]}</p>
<div class="hero__cta"><a class="btn btn--xl" href="#diagnostic">Diagnostic gratuit {I["arr"]}</a><a class="btn btn--ghost btn--xl" href="{TEL_HREF}">{I["tel"]}{TEL}</a></div>
<div class="trust"><a class="gbadge" href="{GMB}" target="_blank" rel="noopener">{I["google"]}<span><b>5,0</b> <span class="st" aria-hidden="true">★★★★★</span><small>{TOTAL} avis sur notre fiche Google</small></span></a><span class="trust__item">{I["pin"]}{c["trust"]}</span></div>
</div></section>

<section class="sec panel"><div class="wrap">
<p class="eyebrow">{c["h2a_eyebrow"]}</p>
<h2>{c["h2a"]}</h2>
<div class="prose">{ctx}</div>
<p class="src">{c["pop"]}</p>
</div></section>

<section class="sec"><div class="wrap">
<p class="eyebrow">Les recherches qui comptent à {n}</p>
<h2>{c["h2b"]}</h2>
<div class="tbl"><table><thead><tr><th>Ce que vos clients tapent</th><th>Ce qu'il faut regarder à {n}</th></tr></thead><tbody>{rows}</tbody></table></div>
</div></section>

<section class="sec panel"><div class="wrap">
<p class="eyebrow">{c["proof_eyebrow"]}</p>
<h2>{c["proof_h2"]}</h2>
{proof}
</div></section>

<section class="sec"><div class="wrap">
<p class="eyebrow">Ce qu'on ferait pour vous à {n}</p>
<h2>{c["h2c"]}</h2>
<div class="steps">{steps}</div>
<p class="note rv" style="margin-top:28px"><strong>Même prix partout :</strong> 500 € le site (facultatif, 30 pages et 30 mots-clés), 200 € par mois sur 12 mois pour l'accompagnement. Diagnostic gratuit. <a class="link" style="color:var(--blue)" href="/#offre">Détail de l'offre</a></p>
</div></section>

<section class="sec panel"><div class="wrap">
<p class="eyebrow">Avis de nos clients</p>
<h2>Ce que nos clients écrivent sur Google.</h2>
{voice}
<div class="reviews">{rev_html}</div>
<p class="disclaim">Avis recopiés tels quels depuis notre <a class="link" href="{GMB}" target="_blank" rel="noopener">fiche Google</a>. Google indique que les avis ne sont pas vérifiés. <a class="link" href="/avis-clients">Tous les avis</a></p>
</div></section>

<section class="sec"><div class="wrap">
<p class="eyebrow">Questions de chefs d'entreprise</p>
<h2>{c["faq_h2"]}</h2>
<div class="faq">{faq_html}</div>
</div></section>

{contact_block(c["cta_h2"], c["cta_lead"])}

<section class="sec sec--tight"><div class="wrap">
<h2 style="font-size:1.6rem">Autour de {n}</h2>
<div class="links">
<div><h3>Communes voisines</h3><ul>{near}</ul></div>
<div><h3>Services</h3><ul><li><a href="/creation-site-internet-rouen">Création de site internet</a></li><li><a href="/referencement-local-rouen">Référencement local</a></li><li><a href="/fiche-google-business-profile-rouen">Fiche Google Business Profile</a></li><li><a href="/visibilite-chatgpt-geo">Visibilité dans ChatGPT</a></li></ul></div>
<div><h3>À lire</h3><ul><li><a href="/realisations">Nos réalisations</a></li><li><a href="/blog/{c["blog"][0]}">{c["blog"][1]}</a></li><li><a href="/agence-web-rouen">Agence web à Rouen, notre siège</a></li></ul></div>
</div>
<p class="src">{c["sources"]} Page mise à jour le 4 décembre 2026.</p>
</div></section>
</main>
'''
    return head(title, desc, path, ld(graph)) + header() + body + footer()

def build():
    return {f"agence-web-{c['slug']}.html": page(c) for c in CITIES}
