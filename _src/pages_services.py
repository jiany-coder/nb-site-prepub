from partials import *
from reviews import TOTAL
from pages_other import crumbs, bc_ld, ld, ORG
import pages_city

CITIES = pages_city.CITIES

def wrap(path, title, desc, eyebrow, h1, lead, inner, faq=None, cta=("Parlons de votre projet.", "15 minutes au téléphone : on regarde votre fiche Google, votre site et vos concurrents, et on vous dit par où commencer."), crumb=None):
    crumb = crumb or title.split("|")[0].strip()
    graph = [{"@type": "WebPage", "@id": SITE + path + "#webpage", "url": SITE + path, "name": title, "description": desc, "inLanguage": "fr-FR", "about": ORG, "dateModified": "2026-12-04"},
             bc_ld([(crumb, path)])]
    faq_html = ""
    if faq:
        graph.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
        faq_html = '<section class="sec panel"><div class="wrap"><p class="eyebrow">Questions fréquentes</p><h2>Ce qu\'on nous demande.</h2><div class="faq">' + "".join(f'<details><summary>{q}</summary><div class="a"><p>{a}</p></div></details>' for q, a in faq) + '</div></div></section>'
    body = f'''<main id="main">
<section class="phero"><div class="wrap">
{crumbs([(crumb, path)])}
<p class="eyebrow">{eyebrow}</p>
<h1>{h1}</h1>
<p class="sec__lead" style="color:var(--soft)">{lead}</p>
<div class="hero__cta"><a class="btn btn--xl" href="#diagnostic">Diagnostic gratuit {I["arr"]}</a><a class="btn btn--ghost btn--xl" href="{TEL_HREF}">{I["tel"]}{TEL}</a></div>
<div class="trust"><a class="gbadge" href="{GMB}" target="_blank" rel="noopener">{I["google"]}<span><b>5,0</b> <span class="st" aria-hidden="true">★★★★★</span><small>{TOTAL} avis sur notre fiche Google</small></span></a></div>
</div></section>
{inner}
{faq_html}
{contact_block(*cta)}
</main>
'''
    return head(title, desc, path, ld(graph)) + header() + body + footer()

def sec(eyebrow, h2, content, panel=False):
    return f'<section class="sec{" panel" if panel else ""}"><div class="wrap"><p class="eyebrow">{eyebrow}</p><h2>{h2}</h2>{content}</div></section>'

def prose(*ps):
    return '<div class="prose">' + "".join(f"<p>{p}</p>" for p in ps) + "</div>"

def steps(items):
    return '<div class="steps">' + "".join(f'<div class="step rv"><h3>{t}</h3><p>{p}</p></div>' for t, p in items) + "</div>"

def links(items):
    return '<div class="links"><div><ul>' + "".join(f'<li><a href="{u}">{t}</a></li>' for t, u in items) + "</ul></div></div>"

OFFER = '<p class="note rv" style="margin-top:28px"><strong>Prix :</strong> 500 € le site (facultatif, 30 pages et 30 mots-clés), 200 € par mois sur 12 mois pour l\'accompagnement. TVA non applicable. Diagnostic gratuit. <a class="link" style="color:var(--blue)" href="/#offre">Détail de l\'offre</a></p>'

def zones():
    path = "/zones"
    byd = {"Seine-Maritime": [], "Eure": []}
    eure = {"evreux", "louviers", "val-de-reuil", "vernon", "le-neubourg"}
    for c in CITIES:
        byd["Eure" if c["slug"] in eure else "Seine-Maritime"].append(c)
    def lst(cs):
        return "".join(f'<li><a href="/agence-web-{c["slug"]}">Agence web à {c["name"]}</a></li>' for c in cs)
    inner = sec("Siège à Rouen", "Où on intervient.", prose("Next Business est installée à Rouen, rive gauche. On travaille pour des artisans et entreprises de <strong>Seine-Maritime et de l'Eure</strong>. Chaque page ci-dessous est écrite pour sa ville : le contexte local, les recherches qui comptent et ce qu'on y a déjà fait, pas un texte copié d'une commune à l'autre.") +
        f'<div class="links" style="margin-top:28px"><div><h3>Rouen et métropole</h3><ul><li><a href="/agence-web-rouen"><strong>Agence web à Rouen</strong></a></li><li><a href="/agence-web-elbeuf">Agence web à Elbeuf</a></li><li><a href="/agence-web-barentin">Agence web à Barentin</a></li></ul></div><div><h3>Seine-Maritime</h3><ul>{lst([c for c in byd["Seine-Maritime"] if c["slug"] not in ("elbeuf","barentin")])}</ul></div><div><h3>Eure</h3><ul>{lst(byd["Eure"])}</ul></div></div>' +
        '<p class="disclaim">Votre commune n\'est pas dans la liste ? On intervient aussi autour : <a class="link" href="#diagnostic">demandez votre diagnostic</a>.</p>')
    return wrap(path, "Zones d'intervention : Seine-Maritime et Eure | Next Business",
        "Next Business intervient à Rouen, au Havre, à Dieppe, Évreux, Louviers, Elbeuf et dans toute la Seine-Maritime et l'Eure. Une page par ville.",
        "Seine-Maritime et Eure", "Nos zones d'intervention : Seine-Maritime et Eure.",
        "Rouen est notre siège. Nos clients sont dans toute la Seine-Maritime et l'Eure : choisissez votre ville pour voir ce qu'on y fait.", inner, crumb="Zones")

def services():
    inner = sec("Ce qu'on fait", "Trois services, un seul objectif : vous faire trouver.",
        steps([("Site internet","Création ou refonte à 500 €, 30 pages et 30 mots-clés, pages par service et par commune. Facultatif si votre site est adapté.")]) +
        links([("Création de site internet","/creation-site-internet-rouen"),("Refonte de site internet","/refonte-site-internet-rouen"),("Référencement naturel","/referencement-naturel-rouen"),("Fiche Google Business Profile","/fiche-google-business-profile-rouen"),("Visibilité dans ChatGPT et l'IA","/visibilite-chatgpt-geo"),("Diagnostic et audit","/audit-seo-geo"),("Accompagnement mensuel","/accompagnement-seo-geo"),("Métiers accompagnés","/metiers"),("Questions fréquentes","/faq")]) + OFFER)
    return wrap("/services", "Services : site, Google, IA | Next Business",
        "Création de site, refonte, référencement naturel, fiche Google et visibilité dans ChatGPT pour artisans et entreprises locales. Site 500 €, suivi 200 €/mois.",
        "Nos services", "Nos services : site internet, fiche Google et visibilité IA.",
        "Tout ce dont une entreprise locale a besoin pour apparaître sur Google, sur la carte et dans les réponses des assistants IA.", inner, crumb="Services")

def metiers():
    ms = [("Couvreurs","Pages par type de toiture, chantiers datés et localisés, fiche Google avec zone précise. Cas : Bogey Rénovation, de 141 à 490 impressions par jour en neuf semaines."),
          ("Électriciens","Dépannage, chauffage électrique, mises aux normes. Cas : AMJ Elec, 1er sur « électricien rouen », de 221 à 748 impressions par jour."),
          ("Plaquistes, peintres, isolation","Rénovation intérieure, avant après localisés. Cas : Mat'Innov, 1er sur « plaquiste rouen » et « plaquiste dieppe »."),
          ("Plombiers, chauffagistes","Recherche d'urgence : téléphone cliquable, horaires exacts, zone précise, prix affichés quand la loi l'impose."),
          ("Élagueurs, paysagistes, jardiniers","Travaux saisonniers : pages par commune, photos de chantiers, publications avant chaque saison."),
          ("Restaurants et commerces locaux","Fiche Google, photos, avis, informations à jour, cohérence du nom, de l'adresse et du téléphone partout.")]
    inner = sec("Des métiers, pas des modèles", "Chaque métier se cherche à sa façon.",
        prose("Un couvreur et un restaurateur n'ont pas les mêmes clients ni les mêmes recherches. On part de ce que vos clients tapent vraiement, pas d'un modèle.") +
        '<div class="steps">' + "".join(f'<div class="step rv"><h3>{t}</h3><p>{p}</p></div>' for t, p in ms) + '</div>' + OFFER)
    inner = inner.replace("vraiement", "vraiment")
    return wrap("/metiers", "Métiers accompagnés : artisans et commerces | Next Business",
        "Couvreurs, électriciens, plaquistes, plombiers, élagueurs, restaurants : comment on rend chaque métier visible sur Google, avec des cas réels.",
        "Nos métiers", "Les métiers qu'on accompagne.", "Artisans du bâtiment, métiers du jardin, commerces et restaurants : chacun a ses recherches, ses concurrents et ses règles.", inner, crumb="Métiers")

def faq():
    qs = [("Combien coûte votre accompagnement ?","Le site coûte 500 € (création ou refonte, 30 pages et 30 mots-clés). L'accompagnement coûte 200 € par mois avec un engagement de 12 mois. TVA non applicable. Le diagnostic est gratuit."),
          ("Le site à 500 € est-il obligatoire ?","Non. Si votre site actuel est adapté, on travaille directement sur votre fiche Google et vos pages. Le site sert surtout à ajouter des pages par service et par commune."),
          ("Qu'est-ce que l'accompagnement à 200 € par mois comprend ?","Audit, référencement naturel, fiche Google (GBP), cohérence du nom, de l'adresse et du téléphone, des articles de blog chaque mois, visibilité dans les assistants IA (GEO) et suivi des chiffres."),
          ("Garantissez-vous la première place ?","Non, personne ne peut la garantir. On vous montre vos positions de départ, ce qu'on change et les chiffres chaque mois. Nos cas réels figurent sur la page Réalisations."),
          ("Combien de temps avant de voir des résultats ?","Sur la fiche Google, comptez trois à six mois pour être bien placé, selon le métier et les concurrents. Les premières hausses d'impressions peuvent arriver en quelques semaines."),
          ("Intervenez-vous hors de Rouen ?","Oui, en Seine-Maritime et dans l'Eure. Le travail se fait à distance, et on se déplace pour le diagnostic si vous le souhaitez."),
          ("Comment démarrer ?","Par le diagnostic gratuit de 15 minutes, au téléphone ou rue d'Elbeuf à Rouen.")]
    inner = ""
    return wrap("/faq", "Questions fréquentes : prix, délais, offre | Next Business",
        "Prix, contenu de l'accompagnement, délais, zone d'intervention : les réponses aux questions les plus fréquentes sur Next Business.",
        "FAQ", "Questions fréquentes.", "Prix, délais, contenu de l'offre : les réponses claires, sans jargon.", inner, faq=qs, crumb="FAQ")

def simple(path, title, desc, eyebrow, h1, lead, blocks, faq, crumb, cta=None):
    inner = "".join(sec(e, h, c, i % 2 == 1) for i, (e, h, c) in enumerate(blocks))
    return wrap(path, title, desc, eyebrow, h1, lead, inner, faq=faq, crumb=crumb) if cta is None else wrap(path, title, desc, eyebrow, h1, lead, inner, faq=faq, crumb=crumb, cta=cta)

def creation():
    return simple("/creation-site-internet-rouen", "Création de site internet à Rouen, 500 € | Next Business",
     "Création de site internet à Rouen pour artisans et entreprises : 30 pages, 30 mots-clés, pages par service et par commune. 500 € TTC, TVA non applicable.",
     "Création de site", "Création de site internet à Rouen : 30 pages et 30 mots-clés pour 500 €.",
     "Un site conçu pour être trouvé sur Google, pas seulement pour être joli : une page par service et par commune où vous intervenez.",
     [("Ce que contient le site","Un site fait pour des clients locaux.", prose("Le site à 500 € comprend <strong>30 pages et 30 mots-clés</strong> de référencement naturel. Chaque page répond à une recherche réelle : « votre métier + votre ville », un service précis, une commune servie.","On écrit les pages à partir de vos chantiers et de vos avis, jamais en recopiant un texte d'une ville à l'autre : Google n'indexe plus ce genre de pages.") + OFFER),
      ("Comment ça se passe","Du diagnostic à la mise en ligne.", steps([("Diagnostic","On regarde votre fiche, votre site actuel et vos concurrents."),("Plan des pages","On liste vos services et vos communes, et les mots-clés visés."),("Rédaction et mise en ligne","Pages, photos, mentions légales, formulaire, mesure."),("Suivi","Avec l'accompagnement, chiffres et corrections chaque mois.")]))],
     [("Faut-il l'accompagnement avec ?","Non, mais sans suivi un site reste statique : l'accompagnement lui fait gagner des places."),("Quel délai ?","Il dépend de vos contenus et de vos photos : on le fixe ensemble après le diagnostic.")], "Création de site")

def refonte():
    return simple("/refonte-site-internet-rouen", "Refonte de site internet à Rouen | Next Business",
     "Refonte de site internet à Rouen : on garde ce qui est bien positionné et on corrige le reste, sans perdre votre référencement. 500 € TTC.",
     "Refonte de site", "Refonte de site internet à Rouen sans perdre votre référencement.",
     "Un nouveau design ne doit pas effacer les pages qui marchent. On garde ce qui est positionné et on corrige ce qui bloque.",
     [("Ce qu'on vérifie avant de toucher","On part de vos données Google.", prose("Avant de refaire quoi que ce soit, on regarde dans Search Console quelles pages reçoivent déjà des impressions et sur quelles recherches. Ces pages gardent leur adresse ou sont redirigées en 301, pour ne pas perdre les positions acquises.","Les pages vides, dupliquées ou copiées d'une ville à l'autre sont fusionnées ou réécrites.") + OFFER),
      ("Comment ça se passe","Une refonte en quatre temps.", steps([("Audit de l'existant","Pages, adresses, redirections, vitesse, mentions légales."),("Plan de migration","Quelles pages restent, lesquelles fusionnent, lesquelles disparaissent."),("Nouveau site","30 pages et 30 mots-clés, avec vos vrais chantiers."),("Contrôle après mise en ligne","Redirections, indexation et sitemap vérifiés dans Search Console.")]))],
     [("Vais-je perdre mon référencement ?","On l'évite en gardant les adresses qui marchent et en redirigeant les autres. On contrôle ensuite l'indexation."),("Quel prix ?","500 € TTC, TVA non applicable.")], "Refonte de site")

def seo():
    return simple("/referencement-naturel-rouen", "Référencement naturel à Rouen : SEO local | Next Business",
     "Référencement naturel à Rouen pour artisans et entreprises locales : pages par service et commune, fiche Google, blog. Suivi 200 €/mois.",
     "Référencement naturel", "Référencement naturel à Rouen : être trouvé sur les recherches de vos clients.",
     "Le SEO local, c'est choisir les bonnes recherches, écrire les bonnes pages et le prouver avec des chiffres.",
     [("Notre méthode","Peu de mots-clés, mais les bons.", prose("On choisit des recherches que vos clients tapent vraiment (métier + ville, service + commune), une par page. Pas de bourrage de mots-clés ni de pages recopiées.","Chaque mois, des articles de blog sur des sujets locaux réels et un suivi des positions dans Search Console.") + OFFER),
      ("Ce qu'on suit","Des chiffres, pas des promesses.", prose("Nos cas réels figurent sur la page Réalisations : AMJ Elec de 221 à 748 impressions Google par jour, Bogey Rénovation de 141 à 490, Mat'Innov de 224 à 580. <a class=\"link\" href=\"/realisations\">Voir les cas</a>"))],
     [("Combien de temps pour être premier ?","Comptez trois à six mois sur la carte Google, parfois plus sur le site, selon le métier et les concurrents."),("Le SEO suffit-il sans fiche Google ?","Non : pour un artisan local, la fiche Google compte autant que le site."),("Que se passe-t-il si rien ne bouge ?","On analyse pourquoi avec vous et on corrige.")], "Référencement naturel")

def gbp():
    return simple("/fiche-google-business-profile-rouen", "Fiche Google Business Profile à Rouen | Next Business",
     "Optimisation de fiche Google Business Profile à Rouen : catégories, services, photos, avis, cohérence NAP. Cas réel : AMJ Elec 1er sur « électricien rouen ».",
     "Fiche Google", "Fiche Google Business Profile à Rouen : la carte qui vous apporte des appels.",
     "Sur téléphone, la carte Google passe avant votre site. C'est là que se jouent la plupart des appels.",
     [("Ce qu'on travaille","Une fiche complète, service par service.", prose("Catégories précises, services un par un, zone d'intervention, horaires, vraies photos de chantiers, publications régulières, réponses personnalisées à chaque avis, et cohérence du nom, de l'adresse et du téléphone sur tous les annuaires.","Cas réel : AMJ Elec est 1er sur « électricien rouen » (5,0, 215 avis).") + OFFER),
      ("Ce qu'on évite","Les erreurs qui font suspendre une fiche.", prose("Mots-clés dans le nom de l'entreprise, adresse de domiciliation, faux avis : ces pratiques exposent à la suspension. Nos articles détaillent chaque risque. <a class=\"link\" href=\"/blog\">Voir le blog</a>"))],
     [("Faut-il des avis ?","Oui, et on vous donne un lien direct à envoyer à vos clients.")], "Fiche Google")

def geo():
    return simple("/visibilite-chatgpt-geo", "Visibilité dans ChatGPT et l'IA (GEO) | Next Business",
     "Être cité par ChatGPT, Google AI et Perplexity quand on cherche un artisan : GEO, pages claires, sources, cohérence des informations. Suivi 200 €/mois.",
     "GEO · visibilité IA", "Visibilité dans ChatGPT : être cité quand on cherche un artisan.",
     "De plus en plus de clients demandent à un assistant IA « un électricien à Rouen ». Les réponses s'appuient sur des sources claires et cohérentes.",
     [("Comment ça marche","Les assistants citent ce qu'ils comprennent.", prose("Les assistants IA s'appuient sur des pages qui répondent directement à la question, sur des informations cohérentes entre votre site, votre fiche Google et les annuaires, et sur des sources fiables.","On structure vos pages (réponse en tête, questions et réponses, informations vérifiables) et on harmonise vos coordonnées partout.") + OFFER),
      ("Ce qu'on ne promet pas","Pas de garantie d'être cité.", prose("Personne ne contrôle les réponses d'un assistant. On améliore ce qui dépend de vous et on mesure dans le temps. <a class=\"link\" href=\"/blog/chatgpt-search-bing-artisan-visible\">Lire l'article</a>"))],
     [("Le GEO remplace-t-il le SEO ?","Non, il le complète : les mêmes pages claires servent aux deux."),("Est-ce inclus dans l'accompagnement ?","Oui, le GEO fait partie des 200 € par mois."),("Comment le mesurez-vous ?","Par des questions posées régulièrement aux assistants et par le suivi des visites venant de ces sources.")], "Visibilité IA")

def audit():
    return simple("/audit-seo-geo", "Diagnostic et audit SEO et GEO gratuit | Next Business",
     "Diagnostic gratuit de 15 minutes : fiche Google, site, concurrents et visibilité IA. On vous dit où vous apparaissez et par où commencer.",
     "Diagnostic gratuit", "Diagnostic SEO et GEO gratuit : où apparaissez-vous vraiment ?",
     "15 minutes pour voir votre position sur la carte, dans les résultats et dans les réponses IA, face à vos vrais concurrents.",
     [("Ce qu'on regarde","Vos recherches, pas un score générique.", prose("On teste vos recherches clés (métier + ville, service + commune) sur la carte, dans les résultats et dans un assistant IA, puis on analyse votre fiche, votre site, vos avis et la cohérence de vos coordonnées.","Vous repartez avec ce qui bloque et par où commencer, sans engagement.")),
      ("Ce que vous obtenez","Un point clair, pas un discours commercial.", prose("Des constats chiffrés, des priorités et, si vous le souhaitez, une proposition. Le diagnostic est gratuit. <a class=\"link\" href=\"#diagnostic\">Demander le mien</a>"))],
     [("Est-ce vraiment gratuit ?","Oui, 15 minutes, sans engagement."),("Faut-il préparer quelque chose ?","Seulement le nom de votre fiche Google et l'adresse de votre site."),("Et après ?","Si vous voulez continuer, on vous présente l'offre à 500 € et 200 € par mois.")], "Audit SEO et GEO")

def accomp():
    return simple("/accompagnement-seo-geo", "Accompagnement SEO et GEO : 200 € par mois | Next Business",
     "Accompagnement mensuel à 200 € : audit, SEO, fiche Google, cohérence NAP, articles de blog chaque mois, GEO et suivi. Engagement 12 mois.",
     "Accompagnement mensuel", "Accompagnement SEO et GEO : 200 € par mois pour rester devant.",
     "Être bien placé se travaille chaque mois : fiche, pages, blog, avis, et des chiffres pour voir ce qui avance.",
     [("Ce qui est inclus","Tout ce qui fait monter une entreprise locale.", prose("Audit, référencement naturel, fiche Google (GBP), cohérence du nom, de l'adresse et du téléphone (NAP), <strong>des articles de blog chaque mois</strong>, visibilité dans les assistants IA (GEO) et suivi des chiffres.","Engagement de 12 mois, 200 € par mois, TVA non applicable.") + OFFER),
      ("Ce que vous voyez","Des chiffres chaque mois.", prose("Chaque mois, des articles de blog et des corrections sur la fiche et le site, puis les chiffres : impressions, appels, itinéraires et positions."))],
     [("Que voit-on chaque mois ?","Impressions, appels, itinéraires et positions.")], "Accompagnement")

def build():
    return {"zones.html": zones(), "services.html": services(), "metiers.html": metiers(), "faq.html": faq(),
            "creation-site-internet-rouen.html": creation(), "refonte-site-internet-rouen.html": refonte(),
            "referencement-naturel-rouen.html": seo(), "fiche-google-business-profile-rouen.html": gbp(),
            "visibilite-chatgpt-geo.html": geo(), "audit-seo-geo.html": audit(), "accompagnement-seo-geo.html": accomp()}
