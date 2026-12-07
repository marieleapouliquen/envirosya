"""Ajoute les photos des dossiers SYA22/SYA23/SYA24 aux articles correspondants (galerie « En images »)."""
import os, sys, subprocess, tempfile, re
from PIL import Image, ImageOps
BLOG, SITE = sys.argv[1], sys.argv[2]
SEL = {
  "la-fresque-du-climat": ("2021-11-25", "SYA22", ["2021-12-02_003", "2021-12-02_005", "2021-12-02_006", "2021-12-02_007"],
      "Atelier Fresque du Climat avec les élèves de SYA 22, décembre 2021."),
  "fabriquer-des-capteurs-de-qualite-de-lair": ("2023-03-07", "SYA23", ["2023-03-03_008", "2023-03-03_010", "2023-03-03_013", "2023-03-03_015", "2023-03-03_016", "2023-03-03_021"],
      "Atelier de fabrication des capteurs avec les élèves de SYA 23, mars 2023."),
  "a-la-decouverte-du-jardin-partage-des-gaec-saint-martin": ("2023-10-09", "SYA24", ["2023-10-05_005", "2023-10-05_008", "2023-10-05_011", "2023-10-05_013", "2023-10-05_026", "2023-10-05_031", "2023-10-05_033", "2023-10-05_016", "2023-10-05_020"],
      "Sortie au jardin partagé avec les élèves de SYA 24, octobre 2023."),
}
for slug, (date, d, ids, caption) in SEL.items():
    out = os.path.join(SITE, "assets/img/posts", slug); os.makedirs(out, exist_ok=True)
    rels = []
    for i, ident in enumerate(ids, 1):
        src = next(os.path.join(BLOG, d, f) for f in os.listdir(os.path.join(BLOG, d)) if f.startswith(f"{d}_{ident}."))
        tmp = tempfile.mktemp(suffix=".jpg")
        subprocess.run(["sips", "-s", "format", "jpeg", src, "--out", tmp], capture_output=True, check=True)
        im = ImageOps.exif_transpose(Image.open(tmp)).convert("RGB")
        im.thumbnail((1400, 1400))
        name = f"photo-{i:02d}.jpg"
        im.save(os.path.join(out, name), quality=80, optimize=True, progressive=True)
        os.remove(tmp)
        rels.append(f"/assets/img/posts/{slug}/{name}")
    post = os.path.join(SITE, "_posts", f"{date}-{slug}.md")
    body = open(post, encoding="utf-8").read()
    body = re.sub(r"\n### En images\n.*", "", body, flags=re.S).rstrip() + "\n"
    imgs = "\n".join(f'  <a href="{{{{ \'{r}\' | relative_url }}}}"><img src="{{{{ \'{r}\' | relative_url }}}}" alt="" loading="lazy"></a>' for r in rels)
    body += f'\n### En images\n\n<div class="gallery">\n{imgs}\n</div>\n\n*{caption}*\n'
    open(post, "w", encoding="utf-8").write(body)
    print(slug, len(rels))
