import json
from partials import *
from reviews import shown, card, TOTAL

HOME_REV = ["steven","Leane LD","lebret enzo","fouad azizi","Romy Legrand","lily rsl","Mathieu Quémar","THIBAULT DELU","Margot Nowak"]

FAQ = [
("Que comprend la création ou la refonte de site à 500 € ?",
 "<p>Un site de 30 pages pensé pour faire appeler, avec 30 mots-clés travaillés en référencement naturel : pages de vos services et des villes où vous intervenez, page contact, numéro et bouton de devis visibles sur mobile, textes écrits pour Google et pour les assistants IA, mise en ligne et déclaration à Google Search Console. Si vous avez déjà un site, on peut le refaire en gardant ce qui fonctionne. Avec l'accompagnement mensuel, de nouveaux articles de blog s'ajoutent chaque mois.</p>"),
("Que comprend l'accompagnement à 200 € par mois ?",
 "<p>Un audit de départ et une stratégie, le référencement naturel de votre site, l'optimisation de votre fiche Google Business Profile, la cohérence de vos coordonnées sur les annuaires (NAP), des articles de blog chaque mois, le travail de visibilité sur ChatGPT et les autres assistants IA (GEO), puis des optimisations et un suivi réguliers.</p>"),
("Dois-je obligatoirement acheter un site ?",
 "<p>Non. Si votre site actuel est adapté, vous pouvez prendre uniquement l'accompagnement à 200 € par mois. On vous dit franchement pendant le diagnostic si votre site peut progresser tel quel ou s'il vous freine.</p>"),
("Pourquoi un engagement de 12 mois ?",
 "<p>Parce que le référencement se construit dans la durée : une fiche Google et un site prennent leur place au fil des mois, avec des avis, des articles et des corrections régulières. Douze mois laissent le temps de mettre en place, de mesurer et d'ajuster.</p>"),
("Quels sont les délais ?",
 "<p>Ils dépendent du nombre de pages et de ce que vous nous fournissez (photos, informations sur vos services). On vous donne une date de mise en ligne précise à la fin du diagnostic, avant de commencer.</p>"),
("Quand peut-on constater une progression ?",
 "<p>En général, il faut compter de 6 à 12 semaines pour les premiers effets sur le site, et de 3 à 6 mois pour une fiche Google bien placée. Les courbes de nos clients plus haut sur cette page montrent des progressions mesurées entre 5 et 13 semaines. On ne garantit ni une position, ni un nombre d'appels : on vous montre les chiffres chaque mois.</p>"),
("Est-ce adapté à mon métier ?",
 "<p>Nous travaillons surtout pour les artisans et les entreprises de service locales : électricien, couvreur, plaquiste, paysagiste, élagueur, rénovation, déménagement… Si vos clients vous cherchent sur Google dans une zone précise, l'accompagnement est fait pour vous. Le diagnostic sert justement à le vérifier.</p>"),
("Comment se déroule l'accompagnement ?",
 "<p>Un diagnostic gratuit de 15 minutes, puis un audit de votre présence en ligne. Ensuite on crée ou on refait le site si besoin, on travaille la fiche Google et le référencement, et on publie des articles de blog chaque mois. Vous avez un seul interlocuteur, joignable par téléphone ou WhatsApp, et un point régulier avec les chiffres.</p>"),
]

FEAT = [
("audit","Audit initial et stratégie","On mesure où vous êtes sur Google, dans la carte et sur ChatGPT, face à vos vrais concurrents.","Vous savez quoi faire en premier, au lieu de tout faire à moitié."),
("seo","Référencement naturel (SEO)","Pages par service et par ville, titres, maillage, vitesse : ce que Google lit pour vous classer.","Vous apparaissez quand un client tape votre métier et votre ville."),
("map","Fiche Google Business Profile","Catégories, services, photos, publications, réponses aux avis.","La carte Google est souvent le premier endroit où un client choisit son artisan."),
("nap","Cohérence NAP","Même nom, même adresse, même téléphone sur Google, PagesJaunes, annuaires et réseaux.","Google fait davantage confiance à une entreprise dont les informations concordent partout."),
("blog","Des articles de blog chaque mois","Des articles qui répondent aux vraies questions de vos clients, sur votre métier et votre zone.","Votre site se renforce chaque mois et répond aux questions que l'on pose aux IA."),
("ai","Visibilité sur les IA (GEO)","On teste ce que ChatGPT, Perplexity ou Gemini répondent sur votre métier et on travaille vos contenus.","De plus en plus de clients demandent « un bon couvreur à côté de chez moi » à une IA."),
("loop","Optimisations et suivi","On regarde les chiffres Search Console et fiche Google, on corrige, on vous montre l'évolution.","Rien n'est laissé en l'état : ce qui ne marche pas est changé."),
]

RESULTS = [
("google-electricien-rouen-amj-elec","électricien rouen","AMJ Elec","Électricien · Rouen","5,0 ★ · 215 avis Google","1er sur Google Maps","https://www.amj-electricien-rouen.fr/"),
("google-couvreur-liege-hv-toiture","couvreur liège","H&amp;V Toiture","Couvreur · Liège (Belgique)","4,8 ★ · 152 avis Google","1er sur Google Maps","https://hv-toiture-facade-liege.be/"),
("google-plaquiste-rouen-matinnov","plaquiste rouen · plaquiste dieppe","Mat'Innov","Plaquiste · Rouen et Dieppe","4,9 ★ · 40 avis Google","1er sur 2 villes","https://matinnov.com/"),
("google-elagage-blois-abe","elagage blois","ABE Élagage","Élagueur · Blois","5,0 ★ · 84 avis Google","Dans le top 2 sur Google Maps",None),
]
CURVES = [
("courbe-amj-elec","AMJ Elec, électricien à Rouen : impressions Google par jour passées de 221 à 748 en 13 semaines (×3,4), 23 093 impressions et 310 clics depuis Google."),
("courbe-bogey-renovation","Bogey Rénovation, couvreur en Seine-Maritime : de 141 à 490 impressions par jour en 9 semaines (×3,5), 19 518 impressions et 219 clics."),
("courbe-mb-renovation","MB Rénovation, rénovation dans le Calvados : de 58 à 197 impressions par jour en 5 semaines (×3,4), 5 173 impressions et 97 clics."),
("courbe-matinnov","Matinnov, rénovation à Rouen et Dieppe : de 224 à 580 impressions par jour en 5 semaines (×2,6), 12 486 impressions et 79 clics."),
]

def build():
    title = "Next Business | Agence web pour artisans : site internet et visibilité Google"
    desc = "Site de 30 pages à 500 € et accompagnement Google et IA à 200 €/mois pour artisans et PME. 5,0 sur Google (58 avis), clients 1ers sur Google Maps. Diagnostic gratuit."
    ld = {"@context":"https://schema.org","@graph":[
      {"@type":["ProfessionalService","Organization"],"@id":SITE+"/#organization","name":"Next Business","url":SITE+"/","telephone":"+33645731340",
       "slogan":"Développer votre business est notre métier",
       "description":"Agence web pour artisans et PME : création de site internet, référencement sur Google et sur les assistants IA, fiche Google Business Profile. Basée à Rouen, clients en France, Belgique, Suisse et Luxembourg.",
       "address":{"@type":"PostalAddress","streetAddress":"104 bis rue d'Elbeuf","postalCode":"76100","addressLocality":"Rouen","addressRegion":"Normandie","addressCountry":"FR"},
       "geo":{"@type":"GeoCoordinates","latitude":49.4317,"longitude":1.0827},"hasMap":GMB,
       "areaServed":[{"@type":"Country","name":"France"},{"@type":"Country","name":"Belgique"},{"@type":"Country","name":"Suisse"},{"@type":"Country","name":"Luxembourg"}],
       "logo":{"@type":"ImageObject","url":SITE+"/logo.png","width":440,"height":119},"image":SITE+"/og.png",
       "identifier":{"@type":"PropertyValue","propertyID":"SIREN","value":"105732366"},
       "sameAs":["https://www.instagram.com/nextbusiness__/","https://www.facebook.com/profile.php?id=61595964788874","https://www.tiktok.com/@nextbusiness__",GMB],
       "makesOffer":[
         {"@type":"Offer","name":"Création ou refonte de site internet","price":"500","priceCurrency":"EUR","url":SITE+"/#offre"},
         {"@type":"Offer","name":"Accompagnement visibilité Google et IA","url":SITE+"/#offre","priceSpecification":{"@type":"UnitPriceSpecification","price":"200","priceCurrency":"EUR","unitText":"mois","billingDuration":"P12M"}}]},
      {"@type":"WebSite","@id":SITE+"/#website","url":SITE+"/","name":"Next Business","inLanguage":"fr-FR","publisher":{"@id":SITE+"/#organization"}},
      {"@type":"WebPage","@id":SITE+"/#webpage","url":SITE+"/","name":title,"description":desc,"inLanguage":"fr-FR","isPartOf":{"@id":SITE+"/#website"},"about":{"@id":SITE+"/#organization"},"dateModified":"2026-12-04"},
      {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a.replace("<p>","").replace("</p>","")}} for q,a in FAQ]}]}
    jsonld = '<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>'
    preload = '<link rel="preload" as="image" href="/assets/preuves/google-electricien-rouen-amj-elec.webp">'

    revs = {r[0]:r for r in shown()}
    rev_html = "".join(card(revs[n], GMB) for n in HOME_REV)
    res_html = ""
    for img,q,name,job,stars,rank,url in RESULTS:
        tag_open = f'<a class="res rv" href="{url}" target="_blank" rel="noopener">' if url else '<div class="res rv">'
        tag_close = '</a>' if url else '</div>'
        res_html += f'''{tag_open}<div class="res__img"><img src="/assets/preuves/{img}.webp" alt="Résultat Google pour « {q} » : {name} en tête" width="760" height="300" loading="lazy"></div><div class="res__b"><span class="res__q">{I["search"]}{q}</span><span class="res__n">{name}</span><span class="res__m">{job}</span><span class="res__s"><b>{rank}</b> · {stars}</span></div>{tag_close}'''
    curve_html = "".join(f'<figure class="curve rv"><img src="/assets/preuves/{f}.webp" alt="{a}" width="900" height="871" loading="lazy"><figcaption>{a}</figcaption></figure>' for f,a in CURVES)
    feat_html = "".join(f'<div class="card rv"><span class="ibox">{I[ic]}</span><h3>{t}</h3><p>{d}<span class="why">→ {w}</span></p></div>' for ic,t,d,w in FEAT)
    faq_html = "".join(f'<details><summary>{q}</summary><div class="a">{a}</div></details>' for q,a in FAQ)
    clients = ["AMJ Elec <small>électricien, Rouen</small>","Mat'Innov <small>plaquiste, Rouen et Dieppe</small>","Bogey Rénovation <small>couvreur, Seine-Maritime</small>","H&amp;V Toiture <small>couvreur, Liège</small>","ABE Élagage <small>élagueur, Blois</small>","MB Rénovation <small>rénovation, Calvados</small>","Les Jardiniers Normands <small>paysagiste, Caen</small>","Multi Taille Services <small>élagage, Lisieux</small>","CS Couverture <small>couvreur, Caen</small>","Déménagements Postel <small>déménageur, Seine-Maritime</small>"]
    marq = "".join(f"<span>{c}</span>" for c in clients)*2

    body = f'''<main id="main">
<section class="hero" aria-labelledby="h1">
<div class="wrap hero__grid">
<div>
<span class="kicker"><i></i>Artisans et PME · France, Belgique, Suisse, Lux.</span>
<h1 id="h1">Next Business, l'agence web qui vous met <span class="grad">premier sur Google</span> dans votre ville.</h1>
<p class="lead">Site internet, fiche Google, référencement sur Google et sur ChatGPT : on travaille pour que ce soit vous que l'on trouve, et vous que l'on appelle, quand un client cherche votre métier près de chez lui. <strong>Électriciens, couvreurs, plaquistes, élagueurs : nos clients sont déjà en tête de Google Maps.</strong></p>
<div class="hero__cta"><a class="btn btn--xl" href="#diagnostic">Diagnostic gratuit {I["arr"]}</a><a class="btn btn--ghost btn--xl" href="#offre">Voir l'offre et les tarifs</a></div>
<p class="hero__note">15 minutes, offert, sans engagement · ou appelez le <a class="link" href="{TEL_HREF}">{TEL}</a></p>
<div class="trust">
<a class="gbadge" href="{GMB}" target="_blank" rel="noopener">{I["google"]}<span><b>5,0</b> <span class="st" aria-hidden="true">★★★★★</span><small>{TOTAL} avis sur notre fiche Google</small></span></a>
<span class="trust__item">{I["check"]}Site à 500 €</span><span class="trust__item">{I["check"]}Accompagnement 200 €/mois</span>
</div>
</div>
<div class="proof" aria-label="Exemple de résultat client">
<div class="proof__phone"><img src="/assets/preuves/google-electricien-rouen-amj-elec.webp" alt="Recherche Google « électricien rouen » : AMJ Elec, client Next Business, en premier" width="760" height="309"><div class="proof__cap"><span><b>AMJ Elec</b> · électricien à Rouen</span><span class="rank">N°1</span></div></div>
<div class="proof__tag"><b>×3,4</b><span>de visibilité Google en 13 semaines pour AMJ Elec</span></div>
<figure class="proof__curve"><img src="/assets/preuves/courbe-bogey-renovation.webp" alt="Courbe Search Console de Bogey Rénovation : impressions ×3,5 en 9 semaines" width="900" height="871"></figure>
</div>
</div></section>


<section class="sec panel" id="offre" aria-labelledby="offre-h"><div class="wrap">
<p class="eyebrow">Offre et tarifs</p>
<h2 id="offre-h">Deux briques claires. Pas de devis à rallonge.</h2>
<p class="sec__lead">Le site est votre outil commercial. L'accompagnement le fait connaître sur Google et sur les IA, mois après mois. Vous pouvez prendre les deux, ou seulement l'accompagnement si votre site est déjà adapté.</p>
<div class="offer">
<div class="plan plan--main rv"><span class="plan__badge">Le plus choisi</span>
<h3>Accompagnement visibilité Google et IA</h3>
<p>Pour recevoir plus de demandes, chaque mois.</p>
<div class="plan__price"><b>200 €</b><span>/ mois</span></div>
<p class="plan__terms">Engagement 12 mois · TVA non applicable</p>
<ul><li>Audit initial et stratégie</li><li>Référencement naturel (SEO)</li><li>Optimisation de votre fiche Google Business Profile</li><li>Cohérence de vos coordonnées partout (NAP)</li><li>Des articles de blog chaque mois</li><li>Visibilité sur ChatGPT et les IA (GEO)</li><li>Optimisations et suivi réguliers</li></ul>
<a class="btn btn--xl" href="#diagnostic">Diagnostic gratuit {I["arr"]}</a>
</div>
<div class="plan rv">
<h3>Création ou refonte de site</h3>
<p>Un site rapide, clair sur mobile, pensé pour faire appeler.</p>
<div class="plan__price"><b>500 €</b><span>une fois</span></div>
<p class="plan__terms">TVA non applicable</p>
<ul><li><strong>30 pages</strong> : vos services, vos villes, contact</li><li><strong>30 mots-clés</strong> travaillés en référencement naturel</li><li>Téléphone et demande de devis visibles partout</li><li>Rapide sur mobile</li><li>Mise en ligne et Google Search Console</li><li>Refonte possible de votre site actuel</li></ul>
<a class="btn btn--ghost" style="color:#0B0F1A;border-color:rgba(11,15,26,.25)" href="#diagnostic">Parler de mon site</a>
</div>
</div>
<p class="note rv"><strong>Le site n'est pas obligatoire.</strong> Vous avez déjà un site adapté ? Prenez seulement l'accompagnement à 200 € par mois : on travaille votre site actuel.</p>
<p class="legal-small">Next Business est une entreprise individuelle en micro-entreprise : TVA non applicable, article 293 B du CGI. Les prix affichés sont les prix payés.</p>
</div></section>

<section class="sec" aria-labelledby="feat-h"><div class="wrap">
<p class="eyebrow">Ce que contient l'accompagnement</p>
<h2 id="feat-h">Sept actions concrètes. Chacune a une raison d'être.</h2>
<p class="sec__lead">Un client qui cherche un artisan regarde la carte Google, quelques avis, puis un site. Parfois, il demande directement à ChatGPT. On travaille chacun de ces moments.</p>
<div class="feat">{feat_html}</div>
<p class="disclaim">Personne ne peut garantir une position sur Google, un nombre d'appels ou un chiffre d'affaires. Nous, on garantit le travail, la méthode et des chiffres que vous pouvez vérifier.</p>
<div class="hero__cta"><a class="btn" href="#diagnostic">Faire le point sur ma visibilité {I["arr"]}</a></div>
</div></section>

<section class="sec panel" id="resultats" aria-labelledby="res-h"><div class="wrap">
<p class="eyebrow">Réalisations</p>
<h2 id="res-h">Nos clients sont premiers sur Google.</h2>
<p class="sec__lead">Quand un client cherche leur métier dans leur ville, ils apparaissent en tête. Captures réelles de Google, constatées en décembre 2026.</p>
<div class="results">{res_html}</div>
<h3 style="margin-top:56px;font-size:1.5rem">Et leur visibilité Google, mesurée dans Search Console</h3>
<p>Impressions par jour (moyenne sur 7 jours) depuis le début de notre travail. Une impression, c'est une fois où l'entreprise apparaît dans les résultats de Google.</p>
<div class="curves">{curve_html}</div>
<p class="src">Source : Google Search Console des clients, données d'octobre à décembre 2026. Chaque cas est détaillé sur la page <a class="link" href="/realisations" style="color:var(--blue)">Réalisations</a>.</p>
<div class="hero__cta"><a class="btn" href="#diagnostic">Je veux les mêmes résultats {I["arr"]}</a><a class="btn btn--ghost" style="color:#0B0F1A;border-color:rgba(11,15,26,.25)" href="/realisations">Voir toutes les réalisations</a></div>
</div></section>

<section class="sec" id="avis" aria-labelledby="avis-h"><div class="wrap">
<p class="eyebrow">Avis clients</p>
<h2 id="avis-h">5,0 sur Google. {TOTAL} avis. Lisez-les.</h2>
<div class="rating"><a class="rating__big" href="{GMB}" target="_blank" rel="noopener">{I["google"]}<span><b>5,0</b> <span class="st" aria-hidden="true">★★★★★</span><small>{TOTAL} avis sur Google · voir la fiche</small></span></a><a class="link" href="/avis-clients">Lire tous les avis →</a></div>
<div class="voices">
<div class="voice rv"><div class="voice__h"><span class="ibox">{I["mic"]}</span><span><b>Mat'Innov</b><span>Plaquiste à Rouen et Dieppe · message vocal</span></span></div><audio controls preload="none" src="/assets/audio/avis-matinnov.mp3"></audio></div>
<div class="voice rv"><div class="voice__h"><span class="ibox">{I["mic"]}</span><span><b>AMJ Elec</b><span>Électricien à Rouen · message vocal</span></span></div><audio controls preload="none" src="/assets/audio/avis-amj-elec.mp3"></audio></div>
<div class="voice rv"><div class="voice__h"><span class="ibox">{I["mic"]}</span><span><b>YM Rénov</b><span>Rénovation · message vocal</span></span></div><audio controls preload="none" src="/assets/audio/avis-ym-renov.mp3"></audio></div>
<div class="voice rv"><div class="voice__h"><span class="ibox">{I["mic"]}</span><span><b>Bogey Rénovation</b><span>Couvreur à Tourville-la-Rivière · message vocal</span></span></div><audio controls preload="none" src="/assets/audio/avis-bogey-renovation.mp3"></audio></div>
</div>
<div class="reviews">{rev_html}</div>
<p class="disclaim">Avis recopiés tels quels depuis notre fiche Google, sans modification. Google indique que les avis ne sont pas vérifiés.</p>
<div class="hero__cta"><a class="btn" href="#diagnostic">Demander mon diagnostic gratuit {I["arr"]}</a></div>
</div></section>

<section class="sec panel" aria-labelledby="why-h"><div class="wrap">
<p class="eyebrow">Pourquoi Next Business</p>
<h2 id="why-h">Une seule personne à appeler pour le site, la fiche Google et la visibilité.</h2>
<div class="why2">
<div class="card rv"><span class="k">01</span><h3>Un interlocuteur, pas un standard</h3><p>Vous parlez à celui qui fait le travail, par téléphone ou WhatsApp. Pas de ticket, pas de chef de projet qui change tous les trois mois.</p></div>
<div class="card rv"><span class="k">02</span><h3>Site et visibilité au même endroit</h3><p>Le site, la fiche Google et les articles sont pensés ensemble. Personne ne se renvoie la balle quand quelque chose ne marche pas.</p></div>
<div class="card rv"><span class="k">03</span><h3>Votre métier, votre zone</h3><p>Une page « couvreur à Elbeuf » n'est pas une page « électricien à Rouen ». On part des recherches réelles de vos clients et de vos concurrents sur la carte.</p></div>
<div class="card rv"><span class="k">04</span><h3>Des chiffres, pas des promesses</h3><p>Search Console, statistiques de la fiche Google, appels : on vous montre l'avant et l'après. Les courbes de cette page en sont la preuve.</p></div>
<div class="card rv"><span class="k">05</span><h3>Pensé pour le téléphone</h3><p>Numéro visible, bouton d'appel sur mobile, demande de devis en deux clics. Un site joli qui ne fait pas appeler ne sert à rien.</p></div>
<div class="card rv"><span class="k">06</span><h3>Déjà prêts pour les IA</h3><p>On teste ce que ChatGPT et les autres assistants répondent sur votre métier, et on travaille vos contenus pour être cité.</p></div>
</div></div></section>

<section class="sec" aria-labelledby="met-h"><div class="wrap">
<p class="eyebrow">Notre méthode</p>
<h2 id="met-h">Quatre étapes, dans cet ordre.</h2>
<div class="steps">
<div class="step rv"><h3>Diagnostic</h3><p>15 minutes, gratuit : votre fiche Google, votre site, vos concurrents sur la carte et sur ChatGPT.</p></div>
<div class="step rv"><h3>Site, si nécessaire</h3><p>On crée ou on refait le site seulement s'il vous freine. Sinon, on garde le vôtre.</p></div>
<div class="step rv"><h3>Déploiement</h3><p>Fiche Google, pages par service et par ville, coordonnées alignées, premiers articles de blog.</p></div>
<div class="step rv"><h3>Suivi</h3><p>Chaque mois : des articles de blog, des optimisations et les chiffres, pour corriger ce qui ne marche pas.</p></div>
</div>
<div class="hero__cta"><a class="btn" href="#diagnostic">Commencer par le diagnostic {I["arr"]}</a></div>
</div></section>

<section class="sec panel" id="faq" aria-labelledby="faq-h"><div class="wrap">
<p class="eyebrow">Questions fréquentes</p>
<h2 id="faq-h">Ce qu'on nous demande avant de signer.</h2>
<div class="faq faq--light">{faq_html}</div>
<p style="margin-top:24px">D'autres questions ? <a class="link" style="color:var(--blue)" href="/faq">Toutes les questions</a> ou appelez le <a class="link" style="color:var(--blue)" href="{TEL_HREF}">{TEL}</a>.</p>
</div></section>

{contact_block("Votre entreprise mérite d'être plus visible. Parlons de votre projet.")}

<section class="sec sec--tight" aria-labelledby="liens-h"><div class="wrap">
<h2 id="liens-h" style="font-size:1.6rem">Nos services et nos zones</h2>
<div class="links">
<div><h3>Expertise</h3><ul><li><a href="/creation-site-internet-rouen">Création de site internet</a></li><li><a href="/refonte-site-internet-rouen">Refonte de site</a></li><li><a href="/referencement-naturel-rouen">Référencement naturel</a></li><li><a href="/fiche-google-business-profile-rouen">Fiche Google Business Profile</a></li><li><a href="/visibilite-chatgpt-geo">Visibilité sur ChatGPT</a></li><li><a href="/audit-seo-geo">Audit SEO et GEO</a></li></ul></div>
<div><h3>Zones</h3><ul><li class="hl"><a href="/agence-web-rouen">Agence web à Rouen</a></li><li><a href="/agence-web-le-havre">Agence web au Havre</a></li><li><a href="/agence-web-dieppe">Agence web à Dieppe</a></li><li><a href="/agence-web-evreux">Agence web à Évreux</a></li><li><a href="/agence-web-louviers">Agence web à Louviers</a></li><li><a href="/agence-web-elbeuf">Agence web à Elbeuf</a></li><li><a href="/zones">Toutes nos zones</a></li></ul></div>
<div><h3>Ressources</h3><ul><li><a href="/realisations">Réalisations</a></li><li><a href="/avis-clients">Avis clients</a></li><li><a href="/metiers">Métiers accompagnés</a></li><li><a href="/blog">Blog</a></li><li><a href="/faq">Questions fréquentes</a></li></ul></div>
</div></div></section>
</main>
'''
    return head(title, desc, "/", jsonld, preload) + header() + body + footer()
