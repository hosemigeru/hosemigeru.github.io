---
layout: default
title: Home
---

<div class="intro">
  <img src="{{ '/assets/img/photo.jpeg' | relative_url }}" alt="José Miguel Figueroa-O'Farrill" onerror="this.remove()">
  <div>
    <h1>{{ site.author.name }}</h1>
    <p class="position">{{ site.author.position }}<br>
    {{ site.author.department }}, <a href="https://www.ed.ac.uk">{{ site.author.institution }}</a></p>
  </div>
</div>

I work in mathematical physics, at the interface between geometry, Lie theory and
theoretical physics. My research started with BRST cohomology, W-algebras and conformal
field theory, moved through string theory and supergravity (branes, supersymmetric
backgrounds, Killing superalgebras, 3-algebras) and for the last few years has centred
on **kinematical Lie algebras** and the **non-lorentzian** geometries they describe:
carrollian and galilean spacetimes, their particles and their strings, and BMS-like
symmetries. See [Research](/research/) for an overview and [Papers](/papers/) for
everything, sortable by topic.

I am a founding member of the [Edinburgh Mathematical Physics Group](https://empg.maths.ed.ac.uk/)
and a member of the [Maxwell Institute](https://www.maxwell.ac.uk), the
[Tait Institute](https://www.tait.ac.uk) and the [Higgs Centre](https://higgs.ph.ed.ac.uk).

## Recent papers

<ul class="entries">
{% for p in site.data.papers limit: 5 %}{% include paper.html paper=p notags=true %}{% endfor %}
</ul>

[All papers →](/papers/)

## Prospective PhD students

I am sorry that I can no longer answer every enquiry about doing a PhD with me.
Please read about [PhD opportunities in our group](https://maths.ed.ac.uk/research/structure-symmetry/mathematical-physics/phd-opportunities)
and have a look at my [recent papers](/papers/). For an application in mathematics the
research proposal is largely a formality: a line or two about what interests you is enough.
