---
title: "Les écosystèmes"
permalink: "/les-ecosystemes/"
layout: "theme"
---

L’écologie étudie les relations entre les organismes vivants et leur environnement, ainsi que l’organisation et le fonctionnement des écosystèmes.

Dans ce module, les élèves explorent la diversité du vivant, les interactions entre espèces et les facteurs physiques et biologiques qui structurent les milieux. Ils abordent notamment les notions de biodiversité, d’évolution, d’adaptation, de dynamique des populations et de fonctionnement des écosystèmes.

Les activités proposées permettent de découvrir ces concepts à différentes échelles, de l’organisme à l’écosystème, en s’appuyant sur des études de cas, des observations de terrain et des rencontres avec des acteurs de l’environnement.

Une attention particulière est portée aux écosystèmes locaux et aux interactions entre les activités humaines et les dynamiques écologiques.

<ul class="pills pills-liens">
  <li><a href="{{ '/travaux-de-classe/ecologie/les-forets-tropicales/' | relative_url }}">Les forêts tropicales (SYA 22)</a></li>
</ul>

### Les essais des élèves
{: #essais}

{% assign essais = site.posts | where_exp: "p", "p.tags contains 'essai-ecologie'" | sort: "ordre" %}
<div class="cards">
{%- for p in essais %}{% include card.html post=p %}{% endfor %}
</div>

### Les posters des élèves
{: #posters}

#### Parcs et espaces naturels

{% include posters.html theme="parcs" %}

#### L’eau

{% include posters.html theme="eau" %}

## Acoustique environnementale
{: #acoustique}

L’environnement possède aussi une dimension sonore. Les sons produits par les organismes vivants, les phénomènes naturels et les activités humaines composent des paysages acoustiques qui caractérisent les milieux et renseignent sur leur fonctionnement.

L’acoustique environnementale permet d’étudier ces paysages sonores, leur diversité et leurs transformations. Elle s’intéresse notamment à l’écologie acoustique, à la communication sonore des espèces et aux effets de la pollution sonore sur les organismes vivants et les sociétés humaines.

Dans ce module, les élèves apprennent à écouter, identifier et caractériser les sons qui composent leur environnement. Des enregistrements et des mesures acoustiques leur permettent d’explorer les propriétés des paysages sonores et d’interroger les relations entre activités humaines, biodiversité et qualité des milieux.

L’écoute devient également un support d’expression et de création : à travers la réalisation de cartes postales sonores, les élèves sont invités à décrire, interpréter et raconter les environnements qu’ils traversent.

<ul class="pills pills-liens">
  <li><a href="{{ '/travaux-de-classe/pollution-sonore-et-ecologie/' | relative_url }}">Impacts écologiques de la pollution sonore (SYA 22)</a></li>
  <li><a href="{{ '/raconter-lenvironnement-en-cartes-postales-sonores/' | relative_url }}">Cartes postales sonores (SYA 23)</a></li>
</ul>
