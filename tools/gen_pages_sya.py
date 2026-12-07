import json, os, re, sys
SITE = sys.argv[1]
P = json.load(open(os.path.join(os.path.dirname(__file__), "..", "sya_pages.json")))
GEO = "https://www.marieleapouliquen.com/geosons"

def drop_links(md):
    # retire les lignes « lien seul » vers les sous-pages (remplacées par les boutons du gabarit)
    out = [l for l in md.split("\n") if not re.fullmatch(r"\s*(\[[^\]]+\]\([^)]*\)|[^\n]{0,60}\((SYA|sya) ?2\d\))\s*", l)]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip() + "\n"

def page(rel, fm, body):
    p = os.path.join(SITE, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    lines = ["---"]
    for k, v in fm.items():
        lines.append(f"{k}: {json.dumps(v, ensure_ascii=False)}")
    lines.append("---\n")
    open(p, "w", encoding="utf-8").write("\n".join(lines) + "\n" + body)

page("a-propos.md", {"title": "À propos", "permalink": "/a-propos/"}, P["a-propos"])
page("travaux-de-classe/introduction.md", {"title": "Introduction", "permalink": "/travaux-de-classe/introduction/"}, P["intro"])
page("travaux-de-classe/geologie-et-paysages.md", {"title": "Géologie et paysages", "permalink": "/travaux-de-classe/geologie-et-paysages/", "layout": "theme", "tag": "geologie",
     "sous_pages": [{"titre": "Paysages de France (SYA 23)", "url": "/travaux-de-classe/geologie-et-paysages/paysages-de-france/"}]}, drop_links(P["geologie"]))
page("travaux-de-classe/geologie-et-paysages/paysages-de-france.md", {"title": "Paysages de France", "permalink": "/travaux-de-classe/geologie-et-paysages/paysages-de-france/"}, P["paysages"])
meteo_intro = ("Depuis l’été 2022, l’École héberge une petite station équipée de capteurs de température, pression, humidité atmosphériques, "
               "d’un pluviomètre et d’un anémomètre. Chaque mois, nous effectuons une analyse de nos données, que nous résumons sous la forme "
               "d’un bulletin météorologique. Les relevés sont également retransmis en temps réel sur la plateforme "
               "[Wunderground]({{ site.wunderground }}).\n")
page("travaux-de-classe/meteo-et-climat.md", {"title": "Météo et climat", "permalink": "/travaux-de-classe/meteo-et-climat/", "layout": "theme", "tag": "climat",
     "sous_pages": [{"titre": "Nos bulletins météo", "url": "/travaux-de-classe/bulletins-meteo/"}]}, meteo_intro)
page("travaux-de-classe/bulletins-meteo.md", {"title": "Bulletins météo", "permalink": "/travaux-de-classe/bulletins-meteo/"},
     "Les bulletins mensuels de la station météo de l’École (septembre et octobre 2022), établis à partir des relevés de la station "
     "[IRENNE21]({{ site.wunderground }}).\n\n" + P["bulletins"])
page("travaux-de-classe/ecologie.md", {"title": "Écologie", "permalink": "/travaux-de-classe/ecologie/", "layout": "theme", "tag": "ecologie",
     "sous_pages": [{"titre": "Les forêts tropicales (SYA 22)", "url": "/travaux-de-classe/ecologie/les-forets-tropicales/"}]}, drop_links(P["ecologie"]))
page("travaux-de-classe/ecologie/les-forets-tropicales.md", {"title": "Les forêts tropicales", "permalink": "/travaux-de-classe/ecologie/les-forets-tropicales/"}, P["forets"])
ac = P["acoustique"].replace("(voir : *A l’écoute de ma ville* et *Au fil des sons*)",
     f"(voir : [*À l’écoute de ma ville*]({GEO}/ecoacoustique/a-l-ecoute-de-ma-ville/) et [*Au fil des sons*]({GEO}/categorie/sya23/))")
page("travaux-de-classe/acoustique-environnementale.md", {"title": "Acoustique environnementale", "permalink": "/travaux-de-classe/acoustique-environnementale/", "layout": "theme", "tag": "acoustique",
     "sous_pages": [{"titre": "Impacts écologiques de la pollution sonore (SYA 22)", "url": "/travaux-de-classe/pollution-sonore-et-ecologie/"},
                    {"titre": "Au fil des sons (SYA 23), sur Géosons", "url": GEO + "/categorie/sya23/"},
                    {"titre": "Le module d’écoacoustique, sur Géosons", "url": GEO + "/ecoacoustique/"}]}, drop_links(ac))
pol = P["pollution"] + """
### Les travaux des élèves (SYA22)

<div class="cards">
{%- assign travaux = site.posts | where_exp: "p", "p.tags contains 'sya22'" %}
{%- for p in travaux %}{% include card.html post=p %}{% endfor %}
</div>
"""
page("travaux-de-classe/pollution-sonore-et-ecologie.md", {"title": "Pollution sonore et écologie", "permalink": "/travaux-de-classe/pollution-sonore-et-ecologie/"}, pol)
print("ok")
