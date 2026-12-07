"""Construit le contenu du site Jekyll Enviro'SYA à partir des captures archivées.
usage: python build_sya.py <archives_anciens_sites> <site_dir> <blog_root>
"""
import os, re, sys, json, shutil, html
from bs4 import BeautifulSoup
from markdownify import markdownify

ARCH, SITE, ROOT = sys.argv[1:4]
CLUB = os.path.join(ARCH, "3_EnviroSYA_2022-2023")
TK = os.path.join(ARCH, "2_TerraKlima_2021-2024", "v5_2023-06")
SAVED = os.path.join(CLUB, "sauvegardes_navigateur", "Enviro'Club de l'Ecole américaine de Rennes - Bienvenue_files")

# ---------- index des images disponibles en local ----------
IDX = {}
for root in [SAVED, os.path.join(ROOT, "site_geosons/assets"), os.path.join(ROOT, "Geosons_archive_site"),
             os.path.join(ARCH, "2_TerraKlima_2021-2024/sauvegardes_navigateur")]:
    for dp, dn, fn in os.walk(root):
        if "/_site" in dp:
            continue
        for f in fn:
            IDX.setdefault(f.lower(), os.path.join(dp, f))

missing = []   # (chemin dans le site, url d'origine, page)


def base_name(url):
    b = os.path.basename(url.split("?")[0])
    stem, ext = os.path.splitext(b)
    stem = re.sub(r"-\d+x\d+$", "", stem)
    stem = re.sub(r"-scaled$", "", stem)
    stem = re.sub(r"-e\d{9,}$", "", stem)
    return stem, ext.lower(), b


def find_local(url):
    stem, ext, _ = base_name(url)
    for cand in (stem + ext, stem + "-scaled" + ext, stem + "-1" + ext):
        if cand.lower() in IDX:
            return IDX[cand.lower()]
    return None


def clean_url(u):
    return re.sub(r"https?://web\.archive\.org/web/\d+(im_|id_|js_|cs_|if_)?/", "", u or "")


def place_image(url, slug, page):
    """Renvoie le chemin public de l'image (copiée si disponible, sinon notée manquante)."""
    url = clean_url(url)
    stem, ext, b = base_name(url)
    rel = f"/assets/img/posts/{slug}/{stem}{ext}"
    dest = os.path.join(SITE, rel.lstrip("/"))
    if os.path.exists(dest):
        return rel
    src = find_local(url)
    if src:
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        shutil.copyfile(src, dest)
    else:
        full = re.sub(r"-\d+x\d+(\.\w+)$", r"\1", url)
        missing.append((rel, full, page))
    return rel


def width_hint(url):
    m = re.search(r"-(\d+)x(\d+)\.\w+$", clean_url(url))
    return int(m.group(1)) if m else None


def to_markdown(el, slug, page, site_links):
    for t in el.select("script,style,noscript,form,.elementor-post__badge,.elementor-post__meta-data"):
        t.decompose()
    # images : chemin local + largeur d'origine
    for img in el.find_all("img"):
        src = img.get("data-src") or img.get("src") or ""
        if not src or "gravatar" in src or src.startswith("data:"):
            img.decompose()
            continue
        w = width_hint(src)
        alt = img.get("alt", "")
        new = place_image(src, slug, page)
        tag = BeautifulSoup("", "html.parser").new_tag("img", src="IMGBASE" + new + (f"#w{w}" if w and w < 700 else ""), alt=alt)
        parent_a = img.find_parent("a")
        if parent_a and re.search(r"\.(jpe?g|png|webp|gif)$", clean_url(parent_a.get("href", "")), re.I):
            parent_a.replace_with(tag)
        else:
            img.replace_with(tag)
    for a in el.find_all("a"):
        href = clean_url(a.get("href", ""))
        if href in ("#", ""):
            a.unwrap()
            continue
        new = None
        for pat, target in site_links:
            if re.search(pat, href):
                new = target
                break
        a["href"] = new or href
    md = markdownify(str(el), heading_style="ATX", bullets="-", escape_underscores=False, escape_misc=False)
    # images markdown -> avec relative_url et largeur (IAL kramdown)
    def img_md(m):
        ial = f'{{: style="width: {m.group(3)}px"}}' if m.group(3) else ""
        return f"![{m.group(1)}]({{{{ '{m.group(2)}' | relative_url }}}}){ial}"
    md = re.sub(r"!\[([^\]]*)\]\(IMGBASE([^)\s#]+)(?:#w(\d+))?\)", img_md, md)
    md = md.replace("IMGBASE", "")
    md = re.sub(r"\(LOCAL(/[^)]*)\)", lambda m: "({{ '" + m.group(1) + "' | relative_url }})", md)
    md = re.sub(r"[ \t]+\n", lambda m: "  \n" if m.group(0).startswith("  ") else "\n", md)
    md = re.sub(r"\n{3,}", "\n\n", md).strip() + "\n"
    return md


def add_widths(html_src, md):
    """markdownify perd l'attribut style : on rajoute {: style} après chaque image qui en avait un."""
    return md


GEOSONS = "https://www.marieleapouliquen.com/geosons"
# anciens liens -> nouvelles adresses
SITE_LINKS = [
    (r"club-environnement-sya-france\.fr/a-propos", "LOCAL/a-propos/"),
    (r"club-environnement-sya-france\.fr/travaux-de-classe/au-fil-des-sons", GEOSONS + "/categorie/sya23/"),
    (r"club-environnement-sya-france\.fr/travaux-de-classe/pollution-sonore-et-ecologie", "LOCAL/travaux-de-classe/pollution-sonore-et-ecologie/"),
    (r"club-environnement-sya-france\.fr/travaux-de-classe/bulletins-meteo|/bulletins-meteo", "LOCAL/travaux-de-classe/bulletins-meteo/"),
    (r"club-environnement-sya-france\.fr/travaux-de-classe/ecologie/les-forets-tropicales", "LOCAL/travaux-de-classe/ecologie/les-forets-tropicales/"),
    (r"club-environnement-sya-france\.fr/travaux-de-classe/geologie-et-paysages/paysages-de-france", "LOCAL/travaux-de-classe/geologie-et-paysages/paysages-de-france/"),
    (r"club-environnement-sya-france\.fr/travaux-de-classe/([a-z-]+)/?$", None),
    (r"terraklima\.fr/bulles-de-sciences/a-lecoute-de-ma-ville", GEOSONS + "/ecoacoustique/a-l-ecoute-de-ma-ville/"),
]


def resolve_links(lst):
    out = []
    for pat, t in lst:
        out.append((pat, t))
    return out


def front(d):
    lines = ["---"]
    for k, v in d.items():
        if v is None:
            continue
        if isinstance(v, (list, dict)):
            lines.append(f"{k}: {json.dumps(v, ensure_ascii=False)}")
        elif isinstance(v, (int, float)):
            lines.append(f"{k}: {v}")
        else:
            lines.append(f"{k}: {json.dumps(str(v), ensure_ascii=False)}")
    lines.append("---")
    return "\n".join(lines) + "\n\n"


def soup(path):
    return BeautifulSoup(open(path, encoding="utf-8", errors="replace"), "html.parser")


def meta(s, prop):
    m = s.find("meta", attrs={"property": prop})
    return m["content"] if m and m.get("content") else None


def write(rel, fm, body):
    p = os.path.join(SITE, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(front(fm) + body)


def cut(md, *markers):
    for mk in markers:
        i = md.find(mk)
        if i >= 0:
            md = md[:i]
    return md.strip() + "\n"


def club(name):
    return os.path.join(CLUB, name)


links = resolve_links(SITE_LINKS)

# ---------- 1. articles d'élèves (club, novembre 2022) ----------
STUDENT = [
    ("20230321_club-environnement-sya-france.fr_bruit-anthropique-et-communication-des-chauve-souris.html", "bruit-anthropique-et-communication-des-chauve-souris"),
    ("20230321_club-environnement-sya-france.fr_comment-reduire-les-effets-de-la-pollution-sonore-sur-les-chauves-souris.html", "comment-reduire-les-effets-de-la-pollution-sonore-sur-les-chauves-souris"),
    ("20230321_club-environnement-sya-france.fr_etude-du-stress-engendre-par-les-nuisances-sonores-sur-les-merlebleus.html", "etude-du-stress-engendre-par-les-nuisances-sonores-sur-les-merlebleus"),
    ("20230321_club-environnement-sya-france.fr_evaluer-la-sensibilite-des-chenilles-au-bruit-autoroutier.html", "evaluer-la-sensibilite-des-chenilles-au-bruit-autoroutier"),
    ("20230321_club-environnement-sya-france.fr_le-bruit-des-autoroutes-perturbe-les-papillons-monarques.html", "le-bruit-des-autoroutes-perturbe-les-papillons-monarques"),
    ("20230322_club-environnement-sya-france.fr_comment-les-grenouilles-sont-elles-impactees-par-le-bruit-anthropique.html", "comment-les-grenouilles-sont-elles-impactees-par-le-bruit-anthropique"),
    ("20230322_club-environnement-sya-france.fr_les-festivals-de-musique.html", "les-festivals-de-musique"),
    ("20230322_club-environnement-sya-france.fr_quelles-solutions-pour-lutter-contre-la-pollution-sonore-dans-le-secteur-de-la-construc.html", "quelles-solutions-pour-lutter-contre-la-pollution-sonore-dans-le-secteur-de-la-construction"),
]
# vignettes de la page « Pollution sonore et écologie »
THUMBS = {}
s = soup(club("20230321_club-environnement-sya-france.fr_travaux-de-classe_pollution-sonore-et-ecologie.html"))
for art in s.select("article"):
    a = art.find("a", href=True)
    img = art.find("img")
    if a and img:
        slug = clean_url(a["href"]).rstrip("/").split("/")[-1]
        THUMBS[slug] = img.get("src")

for fname, slug in STUDENT:
    s = soup(club(fname))
    title = html.unescape(re.sub(r"\s*-\s*Enviro'SYA\s*$", "", s.title.get_text(strip=True)))
    date = meta(s, "article:published_time")
    el = s.select_one("[data-elementor-type=wp-post]")
    md = to_markdown(el, slug, slug, links)
    auteurs = None
    m = re.search(r"^\**par ([^\n*]+?)\**\s*$", md, re.M)
    if m:
        auteurs = m.group(1).strip()
        md = md[:m.start()] + md[m.end():]
    image = None
    if slug in THUMBS:
        image = place_image(THUMBS[slug], slug, slug)
    md = re.sub(r"\n{3,}", "\n\n", md).strip() + "\n"
    write(f"_posts/{date[:10]}-{slug}.md",
          {"title": title, "date": date.replace("T", " ")[:19], "categories": ["travaux"], "tags": ["acoustique", "sya22"],
           "auteurs": auteurs, "image": image, "source": "club-environnement-sya-france.fr/" + slug + "/"}, md)

# ---------- 2. billets Enviro'SYA repris sur terraklima.fr (juin 2023) ----------
TKPOSTS = [
    # fichier, slug (adresse de l'ancien blog du club quand elle est connue), catégorie, thème, titre
    ("sortie-terrain-sur-le-sentier-du-menez-hom", "sur-le-sentier-du-menez-hom", "sorties", "geologie", "Sur le sentier du Menez Hom"),
    ("atelier-fresque-du-climat", "la-fresque-du-climat", "evenements", "climat", "La Fresque du Climat"),
    ("rencontre-avec-des-chercheurs-en-climatologie-urbaine", "ilots-de-chaleur-urbain-et-rechauffement-global", "evenements", "climat", "Îlots de chaleur urbains et réchauffement global"),
    ("exposition-la-nature-comme-modele-a-lecomusee-de-rennes", "visite-de-leco-musee-de-la-bintinais", "sorties", "ecologie", "La nature comme modèle"),
    ("projection-de-selva-la-foret-sous-les-tropiques", "selva-la-foret-sous-les-tropiques", "evenements", "ecologie", "Selva, la forêt sous les Tropiques"),
    ("sortie-terrain-le-parc-national-des-calanques", "a-la-decouverte-des-calanques", "sorties", "geologie", "À la découverte des Calanques"),
    ("evenement-world-clean-up-day-2022", "participation-au-world-clean-up-day", "evenements", "ecologie", "Participation au World Clean Up Day"),
    ("sortie-terrain-les-salins-de-gruissan", "les-salins-de-gruissan", "sorties", "geologie", "Les salins de Gruissan"),
    ("la-station-meteo", "la-station-meteo", "evenements", "climat", "La station météo"),
    ("projet-raconter-lenvironnement-en-cartes-postales-sonores", "raconter-lenvironnement-en-cartes-postales-sonores", "travaux", "acoustique", "Raconter l’environnement en cartes postales sonores"),
    ("sortie-terrain-decouvrir-les-fonctions-systemiques-aux-gayeulles", "classe-dehors-les-services-ecosystemiques", "sorties", "ecologie", "Classe dehors : « Les services écosystémiques »"),
    ("visite-le-kohler-environmental-center-connecticut", "visite-le-kohler-environmental-center-connecticut", "sorties", "ecologie", "Le Kohler Environmental Center, Connecticut"),
    ("experience-fabriquer-des-capteurs-de-qualite-de-lair", "fabriquer-des-capteurs-de-qualite-de-lair", "evenements", "climat", "Fabriquer des capteurs de qualité de l’air"),
]
DATES = {"la-station-meteo": "2022-12-20T10:00:00"}
# vignettes et dates de la page Blog de terraklima
s = soup(os.path.join(TK, "20230610_terraklima.fr_blog.html"))
TKTHUMB = {}
for art in s.select("article"):
    a = art.find("a", href=True)
    img = art.find("img", src=re.compile("uploads"))
    if a and img:
        TKTHUMB[clean_url(a["href"]).rstrip("/").split("/")[-1]] = img.get("src")

for src, slug, cat, theme, title in TKPOSTS:
    s = soup(os.path.join(TK, f"20230610_terraklima.fr_{src}.html"))
    date = meta(s, "article:published_time") or DATES.get(slug, "")
    auteur = None
    m = s.find("meta", attrs={"name": "author"})
    el = s.select_one("[data-elementor-type=wp-post]") or s.select_one(".entry-content") or s.find("article")
    md = to_markdown(el, slug, "terraklima.fr/" + src, links)
    # les galeries Elementor dupliquent souvent les images : on dédoublonne les lignes images identiques
    seen, out = set(), []
    for line in md.split("\n"):
        if line.startswith("![") and line in seen:
            continue
        seen.add(line)
        out.append(line)
    md = re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip() + "\n"
    image = place_image(TKTHUMB[src], slug, slug) if src in TKTHUMB else None
    if not image:
        first = re.search(r"\{\{ '(/assets/img/posts/[^']+)'", md)
        image = first.group(1) if first else None
    write(f"_posts/{date[:10]}-{slug}.md",
          {"title": title, "date": date.replace("T", " ")[:19], "categories": [cat], "tags": [theme],
           "image": image, "source": "terraklima.fr/" + src + "/"}, md)

# ---------- 3. pages du site du club ----------
def club_page(fname, slug, stop=("## Activités et sorties pédagogiques", "## Ressources", "Voir + d'articles", "## Nos travaux de classe")):
    s = soup(club(fname))
    el = s.select_one("[data-elementor-type]")
    md = to_markdown(el, slug, slug, links)
    return cut(md, *stop)

pages = {}
pages["a-propos"] = club_page("20221210_club-environnement-sya-france.fr_a-propos.html", "a-propos", stop=())
pages["geologie"] = club_page("20230322_club-environnement-sya-france.fr_travaux-de-classe_geologie-et-paysages.html", "geologie-et-paysages")
pages["paysages"] = club_page("20230322_club-environnement-sya-france.fr_travaux-de-classe_geologie-et-paysages_paysages-de-france.html", "paysages-de-france", stop=())
pages["meteo"] = club_page("20230321_club-environnement-sya-france.fr_travaux-de-classe_meteo-et-climat.html", "meteo-et-climat")
pages["bulletins"] = club_page("20230322_club-environnement-sya-france.fr_travaux-de-classe_bulletins-meteo.html", "bulletins-meteo", stop=())
pages["ecologie"] = club_page("20230322_club-environnement-sya-france.fr_travaux-de-classe_ecologie.html", "ecologie")
pages["forets"] = club_page("20230321_club-environnement-sya-france.fr_travaux-de-classe_ecologie_les-forets-tropicales.html", "les-forets-tropicales", stop=())
pages["acoustique"] = club_page("20230322_club-environnement-sya-france.fr_travaux-de-classe_acoustique-environnementale.html", "acoustique-environnementale")
pages["pollution"] = club_page("20230321_club-environnement-sya-france.fr_travaux-de-classe_pollution-sonore-et-ecologie.html", "pollution-sonore-et-ecologie", stop=("### Les travaux des élèves",))
# Introduction : la page « Enviro'SYA » de terraklima (programme du cours)
s = soup(os.path.join(TK, "20230610_terraklima.fr_envirosya.html"))
el = s.select_one("[data-elementor-type=wp-page]")
for g in el.select(".elementor-image-gallery, .gallery"):
    g.decompose()
pages["intro"] = to_markdown(el, "introduction", "terraklima.fr/envirosya", links)

json.dump(pages, open(os.path.join(os.path.dirname(__file__), "..", "sya_pages.json"), "w"), ensure_ascii=False, indent=1)

# ---------- 4. liste des images manquantes ----------
os.makedirs(os.path.join(SITE, "tools"), exist_ok=True)
seen = set()
with open(os.path.join(SITE, "tools/images-manquantes.tsv"), "w", encoding="utf-8") as f:
    f.write("chemin_dans_le_site\turl_d_origine\tpage\n")
    for rel, url, page in missing:
        if rel in seen:
            continue
        seen.add(rel)
        f.write(f"{rel}\t{url}\t{page}\n")
print("images manquantes :", len(seen))
print("images copiées :", sum(len(fn) for _, _, fn in os.walk(os.path.join(SITE, "assets/img/posts"))))
