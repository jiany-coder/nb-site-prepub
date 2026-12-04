import os, json, sys
sys.path.insert(0, os.path.dirname(__file__))
from partials import *
import page_home, pages_other

OUT = os.path.join(os.path.dirname(__file__), "..")
OLD_DEPLOY = "https://49838d1b.nb-agence-prepub.pages.dev"  # ancien site (dépôt direct du 17 nov. 2026), sert les pages pas encore refaites

OLD_URLS = open(os.path.join(os.path.dirname(__file__), "old_urls.txt")).read().split()

def w(rel, content):
    p = os.path.join(OUT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(content)

pages = {
 "index.html": page_home.build(),
 "agence-web-rouen.html": pages_other.rouen(),
 "realisations.html": pages_other.realisations(),
 "avis-clients.html": pages_other.avis(),
 "mentions-legales.html": pages_other.mentions(),
}
import pages_city
pages.update(pages_city.build())
import pages_services
pages.update(pages_services.build())
for k, v in pages.items(): w(k, v)

import blog_render
BLOG_URLS = blog_render.build(OUT)

# 404 (nécessaire : sans 404.html, Cloudflare Pages renverrait l'accueil avec un code 200)
w("404.html", head("Page introuvable | Next Business","Cette page n'existe pas ou a été déplacée.","/404",robots="noindex") + header() +
  f'''<main id="main"><section class="phero"><div class="wrap"><h1>Cette page n'existe pas.</h1><p class="sec__lead">Elle a peut-être été déplacée. Revenez à l'accueil ou demandez votre diagnostic gratuit.</p><div class="hero__cta"><a class="btn" href="/">Accueil</a><a class="btn btn--ghost" href="/#diagnostic">Diagnostic gratuit</a></div></div></section></main>''' + footer())

# redirections 301 : site-internet-[ville] -> agence-web-[ville] (doublons), site-internet-rouen -> creation-site-internet-rouen
olds = set(OLD_URLS)
REDIR = {"/site-internet-rouen": "/creation-site-internet-rouen"}
for u in OLD_URLS:
    if u.startswith("/site-internet-"):
        city = u[len("/site-internet-"):]
        if "/agence-web-" + city in olds:
            REDIR[u] = "/agence-web-" + city
w("_redirects", "".join(f"{a} {b} 301\n" for a, b in sorted(REDIR.items())))

w("_headers", """/*
  X-Content-Type-Options: nosniff
  X-Frame-Options: SAMEORIGIN
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=()
/assets/*
  Cache-Control: public, max-age=2592000
""")

w("_routes.json", json.dumps({"version": 1, "include": ["/*"], "exclude": ["/assets/*"]}))

w("functions/[[path]].js", f"""// Next Business : sert les nouvelles pages du dépôt, applique les redirections,
// et renvoie vers l'ancien déploiement les pages qui n'ont pas encore été refaites.
const OLD = "{OLD_DEPLOY}";
const SITE = "https://nxtbusiness.cloud";
const REDIR = {json.dumps(REDIR, ensure_ascii=False)};

export async function onRequest(ctx) {{
  const req = ctx.request;
  const url = new URL(req.url);
  if (url.hostname === "www.nxtbusiness.cloud") {{
    return Response.redirect(SITE + url.pathname + url.search, 301);
  }}
  const p = url.pathname.length > 1 ? url.pathname.replace(/\\/+$/, "") : "/";
  if (REDIR[p]) return Response.redirect(SITE + REDIR[p], 301);
  if (p.startsWith("/_src")) return new Response("Not found", {{ status: 404 }});

  const a = await ctx.env.ASSETS.fetch(req);
  if (a.status !== 404) return a;

  // page /blog : on ajoute la liste des nouveaux articles en haut de l'ancienne page
  if (p === "/blog") {{
    const old = await fetch(OLD + "/blog", {{ headers: {{ "user-agent": req.headers.get("user-agent") || "" }} }});
    const block = await (await ctx.env.ASSETS.fetch(new Request(url.origin + "/assets/blog-new.html"))).text();
    const h = new Headers(old.headers); h.delete("x-robots-tag");
    return new HTMLRewriter().on("main", {{ element(el) {{ el.prepend(block, {{ html: true }}); }} }})
      .transform(new Response(old.body, {{ status: old.status, headers: h }}));
  }}

  // page pas encore refaite : on la sert depuis l'ancien déploiement
  const r = await fetch(OLD + url.pathname + url.search, {{
    method: req.method,
    redirect: "manual",
    headers: {{ "user-agent": req.headers.get("user-agent") || "", "accept": req.headers.get("accept") || "*/*" }},
  }});
  if (r.status === 404) return a; // vraie 404 : notre page 404
  const h = new Headers(r.headers);
  h.delete("x-robots-tag");
  const loc = h.get("location");
  if (loc) h.set("location", loc.replace(OLD, SITE));
  return new Response(r.body, {{ status: r.status, headers: h }});
}}
""")

# sitemap : anciennes URL sans les doublons redirigés + nouvelles pages
today = "2026-12-04"
urls = [u for u in OLD_URLS if u not in REDIR]
for extra in ["/avis-clients", "/mentions-legales"] + BLOG_URLS:
    if extra not in urls: urls.append(extra)
fresh = {"/", "/agence-web-rouen", *("/agence-web-"+c["slug"] for c in pages_city.CITIES), "/zones","/services","/metiers","/faq","/creation-site-internet-rouen","/refonte-site-internet-rouen","/referencement-naturel-rouen","/fiche-google-business-profile-rouen","/visibilite-chatgpt-geo","/audit-seo-geo","/accompagnement-seo-geo", "/realisations", "/avis-clients", "/mentions-legales", "/blog"} | set(BLOG_URLS)
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u in urls:
    sm += f"<url><loc>{SITE}{u}</loc>" + (f"<lastmod>{today}</lastmod>" if u in fresh else "") + "</url>\n"
w("sitemap.xml", sm + "</urlset>\n")

w("robots.txt", """User-agent: *
Allow: /

User-agent: GPTBot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: Claude-SearchBot
Allow: /

User-agent: Claude-User
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Perplexity-User
Allow: /

User-agent: Google-Extended
Allow: /

User-agent: Bingbot
Allow: /

Sitemap: https://nxtbusiness.cloud/sitemap.xml
""")

w("llms.txt", f"""# Next Business

> Agence web pour artisans et PME, basée à Rouen (104 bis rue d'Elbeuf, 76100 Rouen) : création de site internet, référencement Google, fiche Google Business Profile et visibilité dans les assistants IA (GEO). Clients en France, Belgique, Suisse et Luxembourg.

Contact : 06 45 73 13 40 · diagnostic gratuit de 15 minutes. Note Google : 5,0 sur 58 avis (décembre 2026).

## Offre
- Création ou refonte de site internet : 500 € (TVA non applicable, art. 293 B du CGI) : site de 30 pages, 30 mots-clés travaillés en référencement naturel. Facultatif si le site existant est adapté.
- Accompagnement visibilité Google et IA : 200 € par mois, engagement 12 mois. Comprend audit initial, SEO, fiche Google Business Profile, cohérence NAP, des articles de blog chaque mois, GEO, optimisations et suivi.

## Résultats clients (captures Google et Search Console, décembre 2026)
- AMJ Elec, électricien à Rouen : 1er sur Google Maps pour « électricien rouen » ; impressions Google ×3,4 en 13 semaines.
- Mat'Innov, plaquiste à Rouen et Dieppe : 1er sur « plaquiste rouen » et « plaquiste dieppe » ; impressions ×2,6 en 5 semaines.
- Bogey Rénovation, couvreur en Seine-Maritime : impressions ×3,5 en 9 semaines.
- MB Rénovation, Calvados : impressions ×3,4 en 5 semaines.
- H&V Toiture, couvreur à Liège : 1er sur Google Maps pour « couvreur liège ».

## Pages principales
- [Accueil, offre et tarifs]({SITE}/)
- [Agence web à Rouen]({SITE}/agence-web-rouen)
- [Réalisations]({SITE}/realisations)
- [Avis clients]({SITE}/avis-clients)
- [Accompagnement SEO et GEO]({SITE}/accompagnement-seo-geo)
- [Audit SEO et GEO]({SITE}/audit-seo-geo)
- [Fiche Google Business Profile]({SITE}/fiche-google-business-profile-rouen)
- [Visibilité sur ChatGPT]({SITE}/visibilite-chatgpt-geo)
- [Toutes les zones]({SITE}/zones)
- [Blog]({SITE}/blog)
""")
print("pages:", len(pages)+1, "redirects:", len(REDIR), "sitemap urls:", len(urls))
