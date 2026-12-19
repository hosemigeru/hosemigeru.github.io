---
layout: default
title: Research
permalink: /research/
---

<picture>
  <source srcset="{{ '/assets/img/research_banner_dark.png' | relative_url }}" media="(prefers-color-scheme: dark)">
  <img class="banner" src="{{ '/assets/img/research_banner_light.png' | relative_url }}"
       alt="Word cloud of the topics of my papers: Lie algebras, supersymmetry, cohomology, Killing spinors, Carroll and more">
</picture>

My work centres on the mathematical structures underlying theoretical physics: Lie algebras
and their deformations, homogeneous spaces and their invariant geometry, supersymmetry and
cohomology. Below are the main themes, roughly from current to earliest. Each links to the
corresponding papers.

<dl class="topics">
{% for tag in site.data.tags %}
  {% assign n = 0 %}{% for p in site.data.papers %}{% if p.tags contains tag.slug %}{% assign n = n | plus: 1 %}{% endif %}{% endfor %}
  <dt><a href="{{ '/papers/' | relative_url }}#{{ tag.slug }}">{{ tag.name }}</a> <span class="count">({{ n }})</span></dt>
  <dd>{{ tag.blurb }}</dd>
{% endfor %}
</dl>

## Talks and lecture notes

Slides of recent talks are on the [Talks](/talks/) page; lecture notes are under
[Teaching](/teaching/).
