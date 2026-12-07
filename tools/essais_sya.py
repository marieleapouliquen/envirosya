"""Construit les 16 études « Impacts écologiques de la pollution sonore » (SYA 22) d'Enviro'SYA
à partir du document Word « SYA22 5. Essais.docx ».
usage: python essais_sya.py <docx> <site_dir>"""
import os, re, sys, json, zipfile, io
import mammoth
from bs4 import BeautifulSoup, NavigableString
from markdownify import markdownify
from PIL import Image

DOCX, SITE = sys.argv[1:3]

# largeurs d'affichage des images d'après le document Word (wp:extent, dans l'ordre du document)
xml = zipfile.ZipFile(DOCX).read("word/document.xml").decode("utf-8")
widths = []
for m in re.finditer(r"<w:drawing>.*?</w:drawing>", xml, re.S):
    d = m.group(0)
    if "a:blip" not in d:
        continue
    e = re.search(r'<wp:extent cx="(\d+)"', d)
    widths.append(round(int(e.group(1)) / 914400 * 96 * 1.3) if e else None)

images = []
def keep(image):
    with image.open() as f:
        images.append((image.content_type, f.read()))
    return {"src": f"IMG{len(images) - 1:03d}"}

html = mammoth.convert_to_html(open(DOCX, "rb"), convert_image=mammoth.images.img_element(keep)).value
assert len(images) == len(widths), (len(images), len(widths))
soup = BeautifulSoup(html, "html.parser")

SLUGS = [
    # partie 1 : milieu océanique
    "la-pollution-sonore-sous-marine",
    "les-impacts-de-la-pollution-sonore-generee-par-le-trafic-maritime",
    "les-baleines-des-grandes-dames-menacees",
    "comment-la-pollution-sonore-affecte-t-elle-les-orques",
    "les-impacts-de-la-pollution-sonore-sur-les-dauphins",
    "les-impacts-de-la-pollution-sonore-sur-les-homards",
    "les-effets-de-la-pollution-sonore-sur-les-pieuvres",
    # partie 2 : milieu continental (adresses de l'ancien blog du club quand l'étude y était publiée)
    "la-pollution-sonore-dans-le-parc-national-de-zion",
    "consequences-generales-de-la-pollution-sonore-sur-les-oiseaux",
    "comment-le-trafic-routier-affecte-t-il-les-passereaux",
    "etude-du-stress-engendre-par-les-nuisances-sonores-sur-les-merlebleus",
    "les-festivals-de-musique",
    "le-bruit-des-autoroutes-perturbe-les-papillons-monarques",
    "bruit-anthropique-et-communication-des-chauve-souris",
    "comment-les-grenouilles-sont-elles-impactees-par-le-bruit-anthropique",
    "quelles-solutions-pour-lutter-contre-la-pollution-sonore-dans-le-secteur-de-la-construction",
]

# découpage par étude
essays, cur = [], None
for el in list(soup.children):
    if getattr(el, "name", None) == "h2" and re.match(r"(Etude|Essai)", el.get_text(strip=True)):
        cur = {"title": el.get_text(" ", strip=True), "els": [str(i) for i in el.find_all("img")]}
        essays.append(cur)
        continue
    if getattr(el, "name", None) in ("h1",) or (getattr(el, "name", None) == "h2" and not el.get_text(strip=True)):
        cur = None if el.name == "h1" else cur
        continue
    if cur is not None:
        cur["els"].append(el)
assert len(essays) == 16, len(essays)

out_posts = os.path.join(SITE, "_posts")
for i, (es, slug) in enumerate(zip(essays, SLUGS)):
    title = re.sub(r"^(Etude|Essai) n°\s*\d+\s*:\s*", "", es["title"]).replace("demusique", "de musique")
    title = title.replace("Etude", "Étude")
    frag = BeautifulSoup("".join(str(e) for e in es["els"]), "html.parser")
    # auteurs
    auteurs = None
    first = frag.find("p")
    if first:
        t = first.get_text(" ", strip=True)
        m = re.match(r"^(par|Une étude de)\s+(.+)$", t)
        if m:
            auteurs = m.group(2).strip()
            # l'image éventuelle du paragraphe d'auteurs est conservée
            for img in first.find_all("img"):
                first.insert_before(img)
            first.decompose()
    # sources bibliographiques : tableau -> titre + liste
    sources_md = ""
    for t in frag.find_all("table"):
        txt = t.get_text(" ", strip=True)
        if txt.startswith("Source"):
            items = []
            for p in t.find_all("p"):
                s = p.get_text(" ", strip=True)
                if not s or re.match(r"^Sources? bibliographiques?$", s):
                    continue
                if items and (s[:1].islower() or s.startswith("http")):
                    items[-1] += " " + s
                else:
                    items.append(s)
            items = ["- " + re.sub(r"(https?://\S+)", r"<\1>", s) for s in items]
            sources_md = "\n### Sources bibliographiques\n\n" + "\n".join(items) + "\n"
            t.decompose()
        elif len(t.find_all("tr")) <= 1:
            # tableau de mise en page (texte et image côte à côte) -> paragraphes
            cells = [c for c in t.find_all(["td", "th"])]
            new = BeautifulSoup("".join("".join(str(x) for x in c.contents) for c in cells), "html.parser")
            t.replace_with(new)
    # images -> fichiers du site
    imgdir = os.path.join(SITE, "assets/img/posts", slug)
    os.makedirs(imgdir, exist_ok=True)
    n = 0
    first_img = None
    for img in frag.find_all("img"):
        k = int(img["src"][3:])
        ctype, data = images[k]
        n += 1
        im = Image.open(io.BytesIO(data))
        has_alpha = im.mode in ("RGBA", "LA", "P")
        ext = "png" if (ctype == "image/png" and has_alpha) or ctype == "image/gif" else ("png" if ctype == "image/png" and len(data) < 300_000 else "jpg")
        name = f"{slug[:40].rstrip('-')}-{n:02d}.{ext}"
        if max(im.size) > 1400:
            im.thumbnail((1400, 1400))
        path = os.path.join(imgdir, name)
        if ext == "jpg":
            im.convert("RGB").save(path, quality=82, optimize=True, progressive=True)
        else:
            im.save(path, optimize=True)
        rel = f"/assets/img/posts/{slug}/{name}"
        first_img = first_img or rel
        w = widths[k]
        w = min(w, im.size[0]) if w else None
        img["src"] = "IMGBASE" + rel + (f"#w{w}" if w and w < 700 else "")
        img["alt"] = ""
    md = markdownify(str(frag), heading_style="ATX", bullets="-", escape_underscores=False, escape_misc=False)
    md = re.sub(r"!\[([^\]]*)\]\(IMGBASE([^)\s#]+)(?:#w(\d+))?\)",
                lambda m: f"![{m.group(1)}]({{{{ '{m.group(2)}' | relative_url }}}})" + (f'{{: style="width: {m.group(3)}px"}}' if m.group(3) else ""), md)
    # une image par paragraphe
    md = re.sub(r"(!\[[^\]]*\]\([^)]*\)(?:\{:[^}]*\})?)[ \t]*(?=[^\s{])", r"\1\n\n", md)
    md = re.sub(r"(\S)[ \t]*(!\[[^\]]*\]\()", r"\1\n\n\2", md)
    # intertitres en gras seul sur une ligne -> titres
    md = re.sub(r"^\*\*([^*\n]{3,90})\*\*\s*$", r"### \1", md, flags=re.M)
    md = re.sub(r"[ \t]+\n", "\n", md)
    md = re.sub(r"(\S) {2,}(\S)", r"\1 \2", md)
    md = re.sub(r"\n{3,}", "\n\n", md).strip() + "\n" + sources_md
    partie = 1 if i < 7 else 2
    fm = {"title": title, "date": "2022-11-30 12:00:00", "categories": ["travaux"], "tags": ["acoustique", "sya22"],
          "auteurs": auteurs, "partie": partie, "ordre": i + 1, "image": first_img,
          "source": "SYA22 5. Essais.docx (Impacts écologiques de la pollution sonore, SYA France 2021-22)"}
    lines = ["---"] + [f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in fm.items() if v is not None] + ["---", ""]
    open(os.path.join(out_posts, f"2022-11-30-{slug}.md"), "w", encoding="utf-8").write("\n".join(lines) + md)
    print(f"{i+1:2d} {slug[:60]:60s} {n} img, {len(md.split())} mots, {auteurs}")
