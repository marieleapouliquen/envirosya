# Enviro'SYA

Reconstitution du blog **club-environnement-sya-france.fr** (2021-2023), le blog de classe et de l'Enviro'Club de School Year Abroad France (École américaine de Rennes). L'ancien site tournait sous WordPress avec OceanWP et Elementor. Celui-ci est un site statique Jekyll, prévu pour être servi à l'adresse `https://www.marieleapouliquen.com/envirosya/`.

## D'où vient le contenu

- **Pages et travaux d'élèves** : les 22 captures de la Wayback Machine (octobre 2022 à mars 2023) du dossier `archives_anciens_sites/3_EnviroSYA_2022-2023`.
- **Sorties, évènements et projets** : les billets « EnviroSYA » repris sur terraklima.fr (captures de juin 2023), mis à l'adresse qu'ils avaient sur le blog du club quand elle est connue.
- **Page d'accueil** : la sauvegarde navigateur de janvier 2023 (textes, photo de groupe, vignettes, logo).
- **Introduction** : la page « Enviro'SYA » de terraklima.fr (programme, objectifs, bibliographie).

Les liens vers « Au fil des sons », « À l'écoute de ma ville » et la carte sonore renvoient vers le site Géosons.

## Images

Seules 18 images de contenu ont été retrouvées : sur la Wayback Machine ou dans le site Géosons. Les autres n'ont jamais été archivées. Elles restent référencées dans le Markdown et sont masquées tant que le fichier manque. Pour en remettre une, il suffit de déposer le fichier au chemin indiqué dans `tools/images-manquantes.tsv`, colonne `chemin_dans_le_site`.

Les articles sans image affichent une vignette de couleur dans les listes.

Les photos de classe des dossiers `SYA22`, `SYA23` et `SYA24` (à la racine du dossier Blog) illustrent trois articles par une galerie « En images » : la Fresque du Climat (2 décembre 2021), l'atelier capteurs de qualité de l'air (3 mars 2023) et la sortie au jardin partagé du GAEC Saint-Martin (5 octobre 2023). Elles sont redimensionnées à 1400 px par `tools/add_photos.py`, qui indique aussi quelles photos sont retenues.

## Structure

| Dossier / fichier | Contenu |
|---|---|
| `_posts/` | 16 études d'élèves (pollution sonore, SYA 22, tirées de « SYA22 5. Essais.docx » par `tools/essais_sya.py`) et 14 billets (sorties, évènements, projets) |
| `travaux-de-classe/` | pages des thèmes du cours (géologie, météo, écologie, acoustique) et leurs sous-pages |
| `a-propos.md`, `evenements.html`, `sorties-pedagogiques.html`, `nos-videos.md` | rubriques du menu |
| `_data/navigation.yml` | menu de la colonne de gauche |
| `_layouts/theme.html` | page de thème : texte, travaux de classe, activités liées (articles portant le même `tags`) |
| `assets/css/envirosya.css` | mise en page (couleurs et polices de l'ancien site) |

Pour ajouter un article, créez `_posts/AAAA-MM-JJ-titre.md` avec `title`, `categories` (`travaux`, `sorties` ou `evenements`), `tags` (`geologie`, `climat`, `ecologie` ou `acoustique`) et éventuellement `auteurs` et `image`.

## Aperçu local

```bash
JEKYLL_NO_BUNDLER_REQUIRE=true jekyll serve --source site_envirosya --port 4011
```

Puis ouvrir http://localhost:4011/envirosya/.

## Publication

Le workflow `.github/workflows/pages.yml` construit et publie le site sur GitHub Pages à chaque envoi sur `main`, comme pour Géosons.

## Visages floutés

Les visages des photos de personnes sont floutés : détection automatique avec le framework Vision de macOS (`tools/faces.swift`), boîtes ajoutées à la main pour les profils et les petits visages (`tools/manual.json`), flou appliqué par `tools/blur.py`. Toute nouvelle photo de classe doit passer par ce traitement avant publication.
