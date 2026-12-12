---
title: "Essais et posters d’écologie (SYA 24)"
permalink: "/travaux-de-classe/ecologie/travaux-sya24/"
---

Cette page rassemble les travaux d’écologie réalisés par les élèves de SYA 24 en 2023-24 : cinq essais et huit posters.

## Les essais

{% assign essais = site.posts | where_exp: "p", "p.tags contains 'essai-ecologie'" | sort: "ordre" %}
<div class="cards">
{%- for p in essais %}{% include card.html post=p %}{% endfor %}
</div>

## Les posters

Cliquez sur un poster pour l’ouvrir en grand.

### Parcs et espaces naturels

{% include posters.html liste=site.data.posters.parcs %}

### L’eau

{% include posters.html liste=site.data.posters.eau %}
