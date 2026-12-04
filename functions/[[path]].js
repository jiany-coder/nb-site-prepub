// Next Business : sert les nouvelles pages du dépôt, applique les redirections,
// et renvoie vers l'ancien déploiement les pages qui n'ont pas encore été refaites.
const OLD = "https://49838d1b.nb-agence-prepub.pages.dev";
const SITE = "https://nxtbusiness.cloud";
const REDIR = {"/site-internet-rouen": "/agence-web-rouen", "/site-internet-sotteville-les-rouen": "/agence-web-sotteville-les-rouen", "/site-internet-le-grand-quevilly": "/agence-web-le-grand-quevilly", "/site-internet-le-petit-quevilly": "/agence-web-le-petit-quevilly", "/site-internet-mont-saint-aignan": "/agence-web-mont-saint-aignan", "/site-internet-bois-guillaume": "/agence-web-bois-guillaume", "/site-internet-bihorel": "/agence-web-bihorel", "/site-internet-darnetal": "/agence-web-darnetal", "/site-internet-le-mesnil-esnard": "/agence-web-le-mesnil-esnard", "/site-internet-franqueville-saint-pierre": "/agence-web-franqueville-saint-pierre", "/site-internet-deville-les-rouen": "/agence-web-deville-les-rouen", "/site-internet-maromme": "/agence-web-maromme", "/site-internet-notre-dame-de-bondeville": "/agence-web-notre-dame-de-bondeville", "/site-internet-malaunay": "/agence-web-malaunay", "/site-internet-canteleu": "/agence-web-canteleu", "/site-internet-saint-etienne-du-rouvray": "/agence-web-saint-etienne-du-rouvray", "/site-internet-oissel": "/agence-web-oissel", "/site-internet-petit-couronne": "/agence-web-petit-couronne", "/site-internet-grand-couronne": "/agence-web-grand-couronne", "/site-internet-elbeuf": "/agence-web-elbeuf", "/site-internet-caudebec-les-elbeuf": "/agence-web-caudebec-les-elbeuf", "/site-internet-saint-aubin-les-elbeuf": "/agence-web-saint-aubin-les-elbeuf", "/site-internet-cleon": "/agence-web-cleon", "/site-internet-duclair": "/agence-web-duclair", "/site-internet-barentin": "/agence-web-barentin", "/site-internet-pavilly": "/agence-web-pavilly", "/site-internet-yvetot": "/agence-web-yvetot", "/site-internet-bolbec": "/agence-web-bolbec", "/site-internet-lillebonne": "/agence-web-lillebonne", "/site-internet-saint-romain-de-colbosc": "/agence-web-saint-romain-de-colbosc", "/site-internet-montivilliers": "/agence-web-montivilliers", "/site-internet-harfleur": "/agence-web-harfleur", "/site-internet-gonfreville-l-orcher": "/agence-web-gonfreville-l-orcher", "/site-internet-sainte-adresse": "/agence-web-sainte-adresse", "/site-internet-fecamp": "/agence-web-fecamp", "/site-internet-eu": "/agence-web-eu", "/site-internet-le-treport": "/agence-web-le-treport", "/site-internet-neufchatel-en-bray": "/agence-web-neufchatel-en-bray", "/site-internet-forges-les-eaux": "/agence-web-forges-les-eaux", "/site-internet-gournay-en-bray": "/agence-web-gournay-en-bray", "/site-internet-vernon": "/agence-web-vernon", "/site-internet-gisors": "/agence-web-gisors", "/site-internet-les-andelys": "/agence-web-les-andelys", "/site-internet-gaillon": "/agence-web-gaillon", "/site-internet-pont-audemer": "/agence-web-pont-audemer", "/site-internet-bernay": "/agence-web-bernay", "/site-internet-verneuil-d-avre-et-d-iton": "/agence-web-verneuil-d-avre-et-d-iton", "/site-internet-pacy-sur-eure": "/agence-web-pacy-sur-eure", "/site-internet-le-neubourg": "/agence-web-le-neubourg", "/site-internet-pont-de-l-arche": "/agence-web-pont-de-l-arche", "/site-internet-le-havre": "/agence-web-le-havre", "/site-internet-dieppe": "/agence-web-dieppe", "/site-internet-evreux": "/agence-web-evreux", "/site-internet-louviers": "/agence-web-louviers", "/site-internet-val-de-reuil": "/agence-web-val-de-reuil"};

export async function onRequest(ctx) {
  const req = ctx.request;
  const url = new URL(req.url);
  if (url.hostname === "www.nxtbusiness.cloud") {
    return Response.redirect(SITE + url.pathname + url.search, 301);
  }
  const p = url.pathname.length > 1 ? url.pathname.replace(/\/+$/, "") : "/";
  if (REDIR[p]) return Response.redirect(SITE + REDIR[p], 301);
  if (p.startsWith("/_src")) return new Response("Not found", { status: 404 });

  const a = await ctx.env.ASSETS.fetch(req);
  if (a.status !== 404) return a;

  // page /blog : on ajoute la liste des nouveaux articles en haut de l'ancienne page
  if (p === "/blog") {
    const old = await fetch(OLD + "/blog", { headers: { "user-agent": req.headers.get("user-agent") || "" } });
    const block = await (await ctx.env.ASSETS.fetch(new Request(url.origin + "/assets/blog-new.html"))).text();
    const h = new Headers(old.headers); h.delete("x-robots-tag");
    return new HTMLRewriter().on("main", { element(el) { el.prepend(block, { html: true }); } })
      .transform(new Response(old.body, { status: old.status, headers: h }));
  }

  // page pas encore refaite : on la sert depuis l'ancien déploiement
  const r = await fetch(OLD + url.pathname + url.search, {
    method: req.method,
    redirect: "manual",
    headers: { "user-agent": req.headers.get("user-agent") || "", "accept": req.headers.get("accept") || "*/*" },
  });
  if (r.status === 404) return a; // vraie 404 : notre page 404
  const h = new Headers(r.headers);
  h.delete("x-robots-tag");
  const loc = h.get("location");
  if (loc) h.set("location", loc.replace(OLD, SITE));
  return new Response(r.body, { status: r.status, headers: h });
}
