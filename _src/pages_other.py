import json, html
from partials import *
from reviews import shown, card, TOTAL, NO_TEXT

def crumbs(items):
    h = '<nav class="crumbs" aria-label="Fil d\'Ariane"><a href="/">Accueil</a>'
    for i,(t,u) in enumerate(items):
        h += ' / ' + (f'<a href="{u}">{t}</a>' if u and i < len(items)-1 else f'<span>{t}</span>')
    return h + '</nav>'

def bc_ld(items):
    el = [{"@type":"ListItem","position":1,"name":"Accueil","item":SITE+"/"}]
    for i,(t,u) in enumerate(items):
        el.append({"@type":"ListItem","position":i+2,"name":t,"item":SITE+u})
    return {"@type":"BreadcrumbList","itemListElement":el}

def ld(graph):
    return '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@graph":graph},ensure_ascii=False)+'</script>'

ORG = {"@id":SITE+"/#organization"}

# ---------------- Agence web à Rouen ----------------
def rouen():
    path="/agence-web-rouen"
    title="Agence web à Rouen : site internet et référencement Google | Next Business"
    desc="Agence web à Rouen, rive gauche. Nos clients de la métropole sont 1ers sur « électricien Rouen » et « plaquiste Rouen ». Site 500 €, suivi Google 200 €/mois."
    revs=[r for r in shown() if "rouen" in r[3]]
    pick=["Pub Pub","lebret enzo","fouad azizi","lily rsl","Leane LD","Julien Dieul","Tony Boust","D C","Mathieu Quémar"]
    byn={r[0]:r for r in revs}
    rev_html="".join(card(byn[n],GMB) for n in pick if n in byn)
    faq=[
     ("Où est votre bureau à Rouen ?","Next Business est installée au 104 bis rue d'Elbeuf, sur la rive gauche, côté Jardin des Plantes. On se déplace chez vous dans toute la métropole, ou on fait le point par téléphone si vous préférez."),
     ("J'ai déjà payé une agence et mon téléphone ne sonne pas. Qu'est-ce qui change ?","On commence par vous montrer, chiffres à l'appui, où vous apparaissez aujourd'hui sur Google et sur la carte pour vos vraies recherches. Ensuite on travaille la fiche Google et des pages par service et par commune, et chaque mois vous voyez l'évolution dans Search Console. Si rien ne bouge, on change d'approche."),
     ("Je suis à Sotteville, Elbeuf ou Barentin : est-ce que je peux me positionner sur Rouen ?","Oui, mais pas en copiant une page « Rouen » de plus. Google classe la carte surtout selon la distance, la pertinence et la notoriété : on travaille donc d'abord votre commune, puis Rouen avec des contenus qui prouvent que vous y intervenez vraiment (chantiers, avis de clients rouennais). C'est ce qu'on a fait pour Bogey Rénovation, installé à Tourville-la-Rivière."),
     ("Combien de temps pour être en tête de la carte à Rouen ?","En général 3 à 6 mois pour une fiche Google bien placée, selon votre métier et vos concurrents. Sur le site, les premiers effets arrivent souvent entre 6 et 12 semaines : pour AMJ Elec, la visibilité a été multipliée par 3,4 en 13 semaines."),
     ("Combien ça coûte ?","500 € pour la création ou la refonte du site (pas obligatoire si votre site est adapté), et 200 € par mois sur 12 mois pour l'accompagnement Google et IA. TVA non applicable. Le diagnostic de départ est gratuit."),
    ]
    faq_html="".join(f'<details><summary>{q}</summary><div class="a"><p>{a}</p></div></details>' for q,a in faq)
    near=[("Sotteville-lès-Rouen","/agence-web-sotteville-les-rouen"),("Le Petit-Quevilly","/agence-web-le-petit-quevilly"),("Le Grand-Quevilly","/agence-web-le-grand-quevilly"),("Mont-Saint-Aignan","/agence-web-mont-saint-aignan"),("Bois-Guillaume","/agence-web-bois-guillaume"),("Bihorel","/agence-web-bihorel"),("Darnétal","/agence-web-darnetal"),("Canteleu","/agence-web-canteleu"),("Saint-Étienne-du-Rouvray","/agence-web-saint-etienne-du-rouvray"),("Elbeuf","/agence-web-elbeuf"),("Barentin","/agence-web-barentin"),("Louviers","/agence-web-louviers")]
    near_html="".join(f'<li><a href="{u}">Agence web à {n}</a></li>' for n,u in near)
    graph=[{"@type":"WebPage","@id":SITE+path+"#webpage","url":SITE+path,"name":title,"description":desc,"inLanguage":"fr-FR","about":ORG,"dateModified":"2026-12-04"},
      {"@type":"Service","name":"Agence web à Rouen : création de site et référencement Google","provider":ORG,"areaServed":{"@type":"City","name":"Rouen","containedInPlace":{"@type":"AdministrativeArea","name":"Métropole Rouen Normandie"}},"url":SITE+path},
      bc_ld([("Agence web à Rouen",path)]),
      {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}]
    body=f'''<main id="main">
<section class="phero"><div class="wrap">
{crumbs([("Agence web à Rouen",path)])}
<p class="eyebrow">Rouen · rive gauche · Métropole Rouen Normandie</p>
<h1>Agence web à Rouen : des artisans de la métropole en tête sur Google.</h1>
<p class="sec__lead" style="color:var(--soft)">Next Business est installée rue d'Elbeuf, à Rouen. Nos clients rouennais sont premiers sur Google pour leur métier : <strong style="color:#fff">AMJ Elec sur « électricien rouen », Mat'Innov sur « plaquiste rouen »</strong>. On vous montre comment, chiffres à l'appui.</p>
<div class="hero__cta"><a class="btn btn--xl" href="#diagnostic">Diagnostic gratuit {I["arr"]}</a><a class="btn btn--ghost btn--xl" href="{TEL_HREF}">{I["tel"]}{TEL}</a></div>
<div class="trust"><a class="gbadge" href="{GMB}" target="_blank" rel="noopener">{I["google"]}<span><b>5,0</b> <span class="st" aria-hidden="true">★★★★★</span><small>{TOTAL} avis sur notre fiche Google</small></span></a><span class="trust__item">{I["pin"]}104 bis rue d'Elbeuf, 76100 Rouen</span></div>
</div></section>

<section class="sec panel"><div class="wrap">
<p class="eyebrow">Ce qu'on voit sur Google à Rouen</p>
<h2>À Rouen, la carte Google décide avant votre site.</h2>
<div class="prose">
<p>Tapez « électricien rouen » sur un téléphone : avant le moindre site, Google affiche la carte et trois entreprises, avec leur note et leur nombre d'avis. C'est là que se joue la majorité des appels. Pour AMJ Elec, électricien RGE et IRVE à Rouen, nous avons travaillé la fiche Google service par service, les pages du site par commune et les avis : l'entreprise est aujourd'hui <strong>première sur Google Maps pour « électricien rouen », avec 215 avis à 5,0</strong>.</p>
<p>Rouen a une particularité : la ville n'est que le centre d'une métropole de <strong>71 communes et près de 500 000 habitants</strong> (494 299 au recensement 2019, 10ᵉ intercommunalité la plus peuplée de France selon l'Insee). Un client de Bois-Guillaume ou du Petit-Quevilly tape souvent « Rouen » dans sa recherche, mais Google lui montre d'abord les entreprises proches de lui. Une entreprise de la rive gauche, d'Elbeuf ou du plateau Est ne se positionne donc pas de la même façon qu'une entreprise du centre.</p>
<p>Les quatre points que l'on vérifie en premier chez une entreprise de la métropole : les catégories et les services de la fiche Google, les photos (vrais chantiers ou images de banque), les réponses aux avis, et la place de Rouen et des communes servies dans les pages du site, pas seulement dans le pied de page.</p>
</div>
<div class="results" style="grid-template-columns:repeat(2,1fr);max-width:900px">
<a class="res rv" href="https://www.amj-electricien-rouen.fr/" target="_blank" rel="noopener"><div class="res__img"><img src="/assets/preuves/google-electricien-rouen-amj-elec.webp" alt="Google « électricien rouen » : AMJ Elec en tête" width="760" height="309" loading="lazy"></div><div class="res__b"><span class="res__q">{I["search"]}électricien rouen</span><span class="res__n">AMJ Elec</span><span class="res__m">Électricien RGE et IRVE · Rouen</span><span class="res__s"><b>1er sur Google Maps</b> · 5,0 ★ · 215 avis</span></div></a>
<a class="res rv" href="https://matinnov.com/" target="_blank" rel="noopener"><div class="res__img"><img src="/assets/preuves/google-plaquiste-rouen-matinnov.webp" alt="Google « plaquiste rouen » : Mat'Innov en tête" width="760" height="302" loading="lazy"></div><div class="res__b"><span class="res__q">{I["search"]}plaquiste rouen</span><span class="res__n">Mat'Innov</span><span class="res__m">Plaquiste, peintre, isolation · Rouen et Dieppe</span><span class="res__s"><b>1er sur Rouen et Dieppe</b> · 4,9 ★ · 40 avis</span></div></a>
</div>
<p class="src">Captures Google réalisées en décembre 2026. Les positions sur la carte varient selon l'endroit où se trouve la personne qui cherche.</p>
</div></section>

<section class="sec"><div class="wrap">
<p class="eyebrow">Deux cas de la métropole, en chiffres</p>
<h2>Ce que ça donne dans Search Console.</h2>
<div class="tbl"><table>
<thead><tr><th>Client</th><th>Situation de départ</th><th>Ce qu'on a fait</th><th>Résultat mesuré</th></tr></thead>
<tbody>
<tr><td><strong>AMJ Elec</strong><br>électricien, Rouen</td><td>221 impressions Google par jour en septembre 2026</td><td>Site orienté dépannage et chauffage électrique, pages locales, page recrutement, fiche Google suivie chaque mois</td><td><strong>748 impressions par jour</strong> en décembre (×3,4 en 13 semaines), 23 093 impressions et 310 clics</td></tr>
<tr><td><strong>Bogey Rénovation</strong><br>couvreur, Tourville-la-Rivière</td><td>141 impressions par jour en octobre 2026</td><td>Audit SEO et GEO, site amélioré en gardant son identité, articles de blog, fiches Google pour Rouen et les plateaux</td><td><strong>490 impressions par jour</strong> en décembre (×3,5 en 9 semaines), 19 518 impressions et 219 clics</td></tr>
</tbody></table></div>
<div class="curves" style="grid-template-columns:repeat(2,1fr);max-width:820px">
<figure class="curve rv"><img src="/assets/preuves/courbe-amj-elec.webp" alt="Courbe Search Console AMJ Elec : 221 à 748 impressions par jour en 13 semaines" width="900" height="871" loading="lazy"></figure>
<figure class="curve rv"><img src="/assets/preuves/courbe-bogey-renovation.webp" alt="Courbe Search Console Bogey Rénovation : 141 à 490 impressions par jour en 9 semaines" width="900" height="871" loading="lazy"></figure>
</div>
<p class="disclaim">Source : Google Search Console des clients. Une impression correspond à une apparition dans les résultats de Google.</p>
</div></section>

<section class="sec panel"><div class="wrap">
<p class="eyebrow">Notre méthode à Rouen</p>
<h2>Ce qu'on ferait concrètement pour votre entreprise.</h2>
<div class="steps">
<div class="step rv"><h3>Mesurer sur votre zone</h3><p>Vos recherches clés (« votre métier + Rouen », « + votre commune ») sur la carte, dans les résultats et dans ChatGPT, face aux concurrents que vos clients voient vraiment.</p></div>
<div class="step rv"><h3>Corriger la fiche Google</h3><p>Catégories, services, zone d'intervention, vraies photos de chantiers, réponses personnalisées à chaque avis.</p></div>
<div class="step rv"><h3>Des pages qui prouvent</h3><p>Une page par service et par commune où vous travaillez vraiment, avec vos chantiers et vos avis de la commune, pas un texte copié d'une ville à l'autre.</p></div>
<div class="step rv"><h3>Suivre chaque mois</h3><p>Des articles de blog, des corrections et les chiffres Search Console et fiche Google, pour voir ce qui avance.</p></div>
</div>
<p class="note rv" style="margin-top:28px"><strong>Notre prix à Rouen est le même partout :</strong> 500 € le site (facultatif), 200 € par mois sur 12 mois pour l'accompagnement. Le diagnostic est gratuit. <a class="link" style="color:var(--blue)" href="/#offre">Détail de l'offre</a></p>
</div></section>

<section class="sec"><div class="wrap">
<p class="eyebrow">Avis de clients rouennais</p>
<h2>Ils travaillent avec nous à Rouen.</h2>
<div class="voices" style="grid-template-columns:1fr;max-width:560px"><div class="voice rv"><div class="voice__h"><span class="ibox">{I["mic"]}</span><span><b>AMJ Elec</b><span>Électricien à Rouen · message vocal</span></span></div><audio controls preload="none" src="/assets/audio/avis-amj-elec.mp3"></audio></div></div>
<div class="reviews">{rev_html}</div>
<p class="disclaim">Avis recopiés tels quels depuis notre <a class="link" href="{GMB}" target="_blank" rel="noopener">fiche Google</a>. Google indique que les avis ne sont pas vérifiés. <a class="link" href="/avis-clients">Tous les avis</a></p>
</div></section>

<section class="sec panel"><div class="wrap">
<p class="eyebrow">Questions de chefs d'entreprise rouennais</p>
<h2>Ce qu'on nous demande à Rouen.</h2>
<div class="faq">{faq_html}</div>
</div></section>

{contact_block("Vous êtes à Rouen ou dans la métropole ? Parlons-en.","15 minutes au téléphone ou rue d'Elbeuf : on regarde votre fiche Google, votre site et vos concurrents rouennais, et on vous dit par où commencer.")}

<section class="sec sec--tight"><div class="wrap">
<h2 style="font-size:1.6rem">Autour de Rouen</h2>
<div class="links">
<div><h3>Communes voisines</h3><ul>{near_html}</ul></div>
<div><h3>Services à Rouen</h3><ul><li><a href="/creation-site-internet-rouen">Création de site internet à Rouen</a></li><li><a href="/refonte-site-internet-rouen">Refonte de site à Rouen</a></li><li><a href="/referencement-naturel-rouen">Référencement naturel à Rouen</a></li><li><a href="/referencement-local-rouen">Référencement local à Rouen</a></li><li><a href="/fiche-google-business-profile-rouen">Fiche Google à Rouen</a></li><li><a href="/site-internet-electricien-rouen">Site internet pour électricien à Rouen</a></li><li><a href="/site-internet-couvreur-rouen">Site internet pour couvreur à Rouen</a></li></ul></div>
<div><h3>À lire</h3><ul><li><a href="/realisations">Nos réalisations</a></li><li><a href="/blog/seo-rouen-concurrence-locale-comment-se-demarquer">SEO à Rouen : se démarquer de la concurrence locale</a></li><li><a href="/blog/referencement-rouen-par-ou-commencer">Référencement à Rouen : par où commencer</a></li><li><a href="/blog/trouver-des-clients-electricien-rouen">Trouver des clients quand on est électricien à Rouen</a></li><li><a href="/zones">Toutes nos zones</a></li></ul></div>
</div>
<p class="src">Sources : Insee Flash Normandie n° 127 (janvier 2023), recensement 2019 ; Google Search Console de nos clients. Page mise à jour le 4 décembre 2026.</p>
</div></section>
</main>
'''
    return head(title,desc,path,ld(graph))+header()+body+footer()

# ---------------- Réalisations ----------------
def realisations():
    path="/realisations"
    title="Réalisations : nos clients premiers sur Google | Next Business"
    desc="Études de cas Next Business : AMJ Elec 1er sur « électricien rouen », Mat'Innov 1er à Rouen et Dieppe, visibilité Google ×3,5 pour Bogey Rénovation. Chiffres Search Console."
    cases=[
     ("AMJ Elec","Électricien RGE et IRVE · Rouen et agglomération","https://www.amj-electricien-rouen.fr/","amj-electricien-rouen.fr",
      "221 impressions Google par jour en septembre 2026.",
      "Site orienté dépannage et chauffage électrique, pages locales, page recrutement, fiche Google suivie chaque mois.",
      "1er sur Google Maps pour « électricien rouen » (5,0, 215 avis). Impressions Google de 221 à 748 par jour en 13 semaines (×3,4), 23 093 impressions et 310 clics.",
      ["google-electricien-rouen-amj-elec","courbe-amj-elec"],"avis-amj-elec"),
     ("Bogey Rénovation","Couvreur · Tourville-la-Rivière, Rouen, Elbeuf, Louviers","https://bogeyrenovation.fr/","bogeyrenovation.fr",
      "141 impressions Google par jour en octobre 2026, une entreprise installée à Tourville-la-Rivière.",
      "Audit SEO et GEO, site amélioré en gardant son identité, articles de blog, fiches Google optimisées pour Rouen et les plateaux.",
      "Impressions Google de 141 à 490 par jour en 9 semaines (×3,5), 19 518 impressions et 219 clics.",
      ["courbe-bogey-renovation"],"avis-bogey-renovation"),
     ("Mat'Innov","Plaquiste, peintre et isolation · Rouen et Dieppe","https://matinnov.com/","matinnov.com",
      "224 impressions Google par jour en novembre 2026, une activité sur Rouen et sur Dieppe.",
      "Fiche Google complète service par service, publications régulières, visibilité locale sur Rouen, Dieppe et Yvetot.",
      "1er sur « plaquiste rouen » et « plaquiste dieppe » (4,9, 40 avis). Impressions de 224 à 580 par jour en 5 semaines (×2,6), 12 486 impressions et 79 clics.",
      ["google-plaquiste-rouen-matinnov","google-plaquiste-dieppe-matinnov","courbe-matinnov"],"avis-matinnov"),
     ("MB Rénovation","Rénovation tous corps d'état · Deauville, Lisieux, Honfleur","https://mb-renovation14.fr/","mb-renovation14.fr",
      "58 impressions Google par jour en novembre 2026.",
      "Refonte complète du site, nouveau nom de domaine, fiche Google travaillée sur Deauville.",
      "Impressions Google de 58 à 197 par jour en 5 semaines (×3,4), 5 173 impressions et 97 clics.",
      ["courbe-mb-renovation"],None),
     ("H&amp;V Toiture","Couvreur · Liège (Belgique)","https://hv-toiture-facade-liege.be/","hv-toiture-facade-liege.be",
      None,None,"1er sur Google Maps pour « couvreur liège » (4,8, 152 avis).",["google-couvreur-liege-hv-toiture"],None),
     ("ABE Élagage","Élagueur · Blois",None,None,None,None,"Dans le top 2 sur Google Maps pour « elagage blois » (5,0, 84 avis).",["google-elagage-blois-abe"],None),
    ]
    out=""
    for n,meta,url,dom,pb,done,res,imgs,audio in cases:
        dl=""
        if pb: dl+=f"<dt>Au départ</dt><dd>{pb}</dd>"
        if done: dl+=f"<dt>Ce qu'on a fait</dt><dd>{done}</dd>"
        dl+=f"<dt>Résultat</dt><dd>{res}</dd>"
        imgs_html="".join(f'<img src="/assets/preuves/{i}.webp" alt="{n} : preuve de résultat Google" loading="lazy" width="760">' for i in imgs)
        a=f'<audio controls preload="none" src="/assets/audio/{audio}.mp3" style="width:100%;margin-top:14px"></audio>' if audio else ""
        link=f'<p style="margin-top:14px"><a class="link" style="color:var(--blue)" href="{url}" target="_blank" rel="noopener">Voir le site {dom} →</a></p>' if url else ""
        out+=f'<article class="case rv"><div><h3>{n}</h3><p class="meta">{meta}</p><dl>{dl}</dl>{link}{a}</div><div class="case__imgs">{imgs_html}</div></article>'
    others=[("Les Jardiniers Normands","Paysagiste et élagueur, Caen et Calvados : nouveau site avec une page par commune, fiche Google et Google Ads.","https://lesjardiniersnormands.com/"),
            ("CS Couverture Rénovation","Couvreur à Caen : site créé de zéro avec ses photos de chantier, pages par activité et par ville.","https://cscouverture14.fr/"),
            ("Multi Taille Services","Élagage et espaces verts autour de Lisieux : site sur son domaine, référencement local.","https://multi-taille-services.online/"),
            ("Lepecq Élagage","Élagage autour de Caen : site reconstruit hors de sa plateforme d'origine, pages locales.","https://lepecq-elagage.online/"),
            ("Entreprise Georges","Élagage et espaces verts autour de Vannes : site avec avis et photos de la fiche Google.","https://espacevert-delorme.online/"),
            ("Reprise Auto Express","Rachat de véhicules dans le Morbihan : une page par ville, référencement local.","https://repriseautoexpress.online/"),
            ("VB Couverture Rouen","Couvreur à Rouen : site de couverture avec pages par intervention.","https://vbcouverturerouen.fr/"),
            ("Mont-Saint-Aignan Toiture","Couvreur à Mont-Saint-Aignan : site centré sur les fuites et la réparation de toiture.","https://montsaintaignan-toiture.fr/"),
            ("BPB Couverture","Couverture et étanchéité à Yvetot, Seine-Maritime et Eure.","https://bp-etancheite.fr/"),
            ("VB Couverture Manche","Couvreur à Cherbourg-en-Cotentin : réparation, rénovation et zinguerie.","https://vbcouverture50.fr/"),
            ("VB Couverture Mayenne","Couvreur en Mayenne : réparation et rénovation de toiture.","https://vbcouverturemayenne.fr/"),
            ("H&amp;V Humidité","Traitement de l'humidité en Belgique.","https://hvhumidite.be/"),
            ("Velasco Couvreur","Site de couvreur.","https://velasco-couvreur.fr/"),
            ("PROBOGEY Rénovation 972","Couvreur en Martinique : pages par commune et blog.","https://probogey-renovation972.com/")]
    oth="".join(f'<a class="card rv" href="{u}" target="_blank" rel="noopener"><h3>{n}</h3><p>{d}</p><span class="more">Voir le site →</span></a>' for n,d,u in others)
    graph=[{"@type":"CollectionPage","url":SITE+path,"name":title,"description":desc,"about":ORG,"dateModified":"2026-12-04"},bc_ld([("Réalisations",path)])]
    body=f'''<main id="main">
<section class="phero"><div class="wrap">{crumbs([("Réalisations",path)])}
<p class="eyebrow">Études de cas</p><h1>Nos clients sont premiers sur Google. Voici comment.</h1>
<p class="sec__lead" style="color:var(--soft)">Pour chaque client : la situation de départ, ce qu'on a fait, et le résultat mesuré dans Google Search Console ou constaté sur Google. Aucun chiffre inventé.</p>
<div class="hero__cta"><a class="btn btn--xl" href="#diagnostic">Diagnostic gratuit {I["arr"]}</a></div></div></section>
<section class="sec panel"><div class="wrap">{out}
<p class="src">Sources : Google Search Console des clients (impressions par jour, moyenne sur 7 jours) et captures Google, décembre 2026.</p></div></section>
<section class="sec"><div class="wrap"><p class="eyebrow">Autres sites réalisés</p><h2>Ils nous ont aussi fait confiance.</h2><div class="grid g3" style="margin-top:34px">{oth}</div></div></section>
{contact_block("Votre entreprise pourrait être la prochaine.")}
</main>
'''
    return head(title,desc,path,ld(graph))+header()+body+footer()

# ---------------- Avis clients ----------------
def avis():
    path="/avis-clients"
    title=f"Avis clients Next Business : 5,0 sur Google ({TOTAL} avis)"
    desc=f"Tous les avis Google de Next Business, recopiés tels quels : 5,0 sur {TOTAL} avis. Création de site, référencement et fiche Google pour artisans."
    rs=shown()
    rev_html="".join(card(r,GMB) for r in rs)
    graph=[{"@type":"WebPage","url":SITE+path,"name":title,"description":desc,"about":ORG,"dateModified":"2026-12-04"},bc_ld([("Avis clients",path)])]
    body=f'''<main id="main">
<section class="phero"><div class="wrap">{crumbs([("Avis clients",path)])}
<p class="eyebrow">Avis Google</p><h1>5,0 sur Google, {TOTAL} avis. Les voici.</h1>
<div class="rating"><a class="rating__big" href="{GMB}" target="_blank" rel="noopener">{I["google"]}<span><b>5,0</b> <span class="st" aria-hidden="true">★★★★★</span><small>{TOTAL} avis · voir notre fiche Google</small></span></a><a class="btn" href="#diagnostic">Diagnostic gratuit {I["arr"]}</a></div>
</div></section>
<section class="sec" style="padding-top:20px"><div class="wrap">
<div class="voices">
<div class="voice rv"><div class="voice__h"><span class="ibox">{I["mic"]}</span><span><b>Mat'Innov</b><span>Plaquiste à Rouen et Dieppe · message vocal</span></span></div><audio controls preload="none" src="/assets/audio/avis-matinnov.mp3"></audio></div>
<div class="voice rv"><div class="voice__h"><span class="ibox">{I["mic"]}</span><span><b>AMJ Elec</b><span>Électricien à Rouen · message vocal</span></span></div><audio controls preload="none" src="/assets/audio/avis-amj-elec.mp3"></audio></div>
<div class="voice rv"><div class="voice__h"><span class="ibox">{I["mic"]}</span><span><b>YM Rénov</b><span>Rénovation · message vocal</span></span></div><audio controls preload="none" src="/assets/audio/avis-ym-renov.mp3"></audio></div>
<div class="voice rv"><div class="voice__h"><span class="ibox">{I["mic"]}</span><span><b>Bogey Rénovation</b><span>Couvreur à Tourville-la-Rivière · message vocal</span></span></div><audio controls preload="none" src="/assets/audio/avis-bogey-renovation.mp3"></audio></div>
</div>
<div class="reviews">{rev_html}</div>
<p class="disclaim">Avis recopiés tels quels depuis notre fiche Google le 4 décembre 2026, sans correction. {NO_TEXT} avis 5 étoiles ne contiennent qu'une note et ne sont pas reproduits ici. Les avis laissés par des proches du dirigeant ne sont pas affichés sur ce site. Google indique que les avis ne sont pas vérifiés.</p>
</div></section>
{contact_block()}
</main>
'''
    return head(title,desc,path,ld(graph))+header()+body+footer()

# ---------------- Mentions légales ----------------
def mentions():
    path="/mentions-legales"
    title="Mentions légales | Next Business"
    desc="Mentions légales du site nxtbusiness.cloud : éditeur, hébergeur, données personnelles."
    body=f'''<main id="main"><section class="phero"><div class="wrap">{crumbs([("Mentions légales",path)])}<h1>Mentions légales</h1></div></section>
<section class="sec" style="padding-top:10px"><div class="wrap prose">
<h2>Éditeur du site</h2>
<p>Next Business, entreprise individuelle (micro-entreprise) de Jiany Decoufled.<br>Adresse : 104 bis rue d'Elbeuf, 76100 Rouen, France.<br>Téléphone : {TEL}.<br>SIREN : 105 732 366.<br>TVA non applicable, article 293 B du CGI.<br>Directeur de la publication : Jiany Decoufled.</p>
<h2>Hébergement</h2>
<p>Cloudflare, Inc., 101 Townsend Street, San Francisco, CA 94107, États-Unis (service Cloudflare Pages).</p>
<h2>Données personnelles</h2>
<p>Le formulaire de diagnostic ne transmet aucune donnée à un serveur du site : il prépare un message que vous envoyez vous-même par WhatsApp. Les données que vous nous transmettez (nom, téléphone, e-mail, activité) servent uniquement à vous recontacter au sujet de votre demande. Vous pouvez demander leur consultation, leur rectification ou leur suppression en nous appelant au {TEL}.</p>
<p>Le site n'utilise pas de cookies publicitaires ni d'outil de mesure d'audience.</p>
<h2>Avis clients</h2>
<p>Les avis affichés sont recopiés depuis notre fiche Google, sans modification. Google ne vérifie pas ces avis. Les avis de proches du dirigeant ne sont pas affichés sur ce site.</p>
<h2>Propriété intellectuelle</h2>
<p>Les textes, le logo et les éléments graphiques de ce site appartiennent à Next Business.</p>
<p class="upd">Page mise à jour le 4 décembre 2026.</p>
</div></section></main>
'''
    return head(title,desc,path)+header()+body+footer()
