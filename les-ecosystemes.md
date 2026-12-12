---
title: "Les écosystèmes"
permalink: "/les-ecosystemes/"
layout: "theme"
---

L’écologie étudie les relations entre les organismes vivants et leur environnement, ainsi que l’organisation et le fonctionnement des écosystèmes.

Dans ce module, les élèves explorent la diversité du vivant, les interactions entre espèces et les facteurs physiques et biologiques qui structurent les milieux. Ils abordent notamment les notions de biodiversité, d’évolution, d’adaptation, de dynamique des populations et de fonctionnement des écosystèmes.

Les activités proposées permettent de découvrir ces concepts à différentes échelles, de l’organisme à l’écosystème, en s’appuyant sur des études de cas, des observations de terrain et des rencontres avec des acteurs de l’environnement.

Une attention particulière est portée aux écosystèmes locaux et aux interactions entre les activités humaines et les dynamiques écologiques.

<nav aria-label="Sommaire de la page">
<ul class="pills pills-liens">
  <li><a href="#essais">Essais</a></li>
  <li><a href="#posters">Posters</a></li>
  <li><a href="#forets-tropicales">Forêts tropicales</a></li>
</ul>
</nav>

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

## Les forêts tropicales
{: #forets-tropicales}

Les forêts tropicales humides recouvrent environ **11% de la totalité des surfaces continentales**. Elles sont présentes en **Amérique du Sud** (dans le bassin de l’Amazone et sur le plateau des Guyanes), en **Amérique centrale** (sur la côte du Golfe de Guinée), en **Afrique équatoriale**, sur la **côte Est de Madagascar** et dans le **Sud-Est asiatique**.

Ce sont des forêts très denses. Leurs feuilles et leurs branches se chevauchent créant un épais couvert forestier. Ce couvert empêche une grande partie de la lumière de pénétrer le sous-bois. Seuls 2 % parviennent au sol. Les plantes se sont adaptées à ces conditions de vie. Certaines viennent chercher la lumière en poussant en hauteur ou en recouvrant d’autres plantes.

Les forêts tropicales figurent parmi les tous premiers réservoirs de biodiversité. Graines et fruits sont quasiment toujours disponibles dans la forêt tropicale et constituent une ressource alimentaire de choix pour les nombreuses espèces d’oiseaux, de mammifères…

### Une évolution inquiétante

*“ Les forêts sont à bout de souffle. Ces remparts indispensables à la lutte contre le réchauffement climatique et au maintien de la biodiversité pourraient bientôt arriver à un point de bascule. La multiplication des incendies dans le monde et la demande croissante en produits et services forestiers épuisent ces écosystèmes. Même l’Amazonie, le poumon de la planète, semble avoir atteint un point de rupture. Selon une étude publiée en avril 2021 dans la revue Nature Climate Change, elle émet désormais plus de carbone dans l’atmosphère qu’elle n’en absorbe.”*  – source : ID4D

### Le projet

Pour ce projet, nous avons travaillé par groupe de 2 ou 3 sur l’évolution des forêts tropicales et les enjeux de leur conservation.

La première partie du travail consistait à définir un axe thématique et à effectuer des recherches (à la bibliothèque ou en ligne) pour trouver des informations pertinentes (explications des processus, cas d’étude…). La seconde partie consistait à présenter le travail sous différentes manières : à l’écrit d’abord, à l’oral et enfin, sous une forme plus créative (poster ou vidéo).

Dans le cadre de ce projet, nous avons aussi eu la chance de recevoir Sylvain Lefebvre, photographe et réalisateur du film documentaire Selva, la forêt sous les Tropiques. Une occasion pour les élèves de se familiariser avec l’écosystème des forêts tropicales et de poser de nombreuses questions.

### Les vidéos des élèves (SYA 22)

Chaque groupe a présenté son travail sous une forme créative : voici les vidéos réalisées par les élèves.

<div class="videos">
{% include youtube.html id="C2Uxhqduyfw" titre="Les extraits médicinaux" auteurs="Izzy et Gaby" %}
{% include youtube.html id="HSfW5xW1ClI" titre="L’érosion des sols" auteurs="James et Zed" %}
{% include youtube.html id="dSaodweFjLA" titre="La protection des forêts tropicales" auteurs="Raina et Hannah" %}
{% include youtube.html id="QCVzebLmos4" titre="L’érosion des sols à Madagascar" auteurs="Adriana, Katarina et Jack" %}
{% include youtube.html id="UTJMNVjkn9g" titre="Les éléphants des forêts tropicales" auteurs="Kay, Mollie et Ariadna" %}
</div>

Également présenté : *La forêt amazonienne*, par Michaela et Julia.
