# Wagtail + Astro: Waarom (of Waarom Niet)?

**Eerlijke analyse: waarom Astro nog nodig is (of niet) als we Wagtail gebruiken.**

---

## De Vraag

**"Als we Wagtail doen, waarom dan nog Astro?"**

Goede vraag! Laat me beide opties eerlijk vergelijken.

---

## Optie 1: Wagtail Alleen (Django Templates) ⭐ **Aanbevolen**

**Wat:** Wagtail als CMS + frontend (Django templates)

**Architectuur:**
```
Wagtail (Django) → 1 Container
  ├── CMS (admin interface)
  └── Frontend (Django templates)
      - kindercafe-lemoise.nl → Server-rendered
      - bloemenzaak-de-roos.nl → Server-rendered
      - restaurant-het-plein.nl → Server-rendered
```

**Hoe het werkt:**
1. Maurice bewerkt content in Wagtail admin
2. Wagtail serveert sites via Django templates
3. Elke site = Django view met template
4. Multi-tenant via Django Sites framework

**Voordelen:**
- ✅ **Simpel** - 1 stack (Python/Django)
- ✅ **Geen REST API nodig** - Directe database queries
- ✅ **Je kent Django templates al** - Geen learning curve
- ✅ **Directe integratie** - Content direct beschikbaar
- ✅ **"Geen poespas"** - Simpelste oplossing

**Nadelen:**
- ⚠️ **Container nodig** - Server-rendered = container nodig
- ⚠️ **Hogere hostingkosten** - ~€10-20/maand per container
- ⚠️ **Langzamer** - Server processing vs. statisch
- ⚠️ **Minder schaalbaar** - Server moet alle requests verwerken

**Kosten:**
- Backend + Frontend: ~€10-20/maand (1 container)
- **Totaal: ~€10-20/maand**

---

## Optie 2: Wagtail + Astro (Huidige Plan)

**Wat:** Wagtail als CMS, Astro als frontend (statisch)

**Architectuur:**
```
Wagtail (Django) → 1 Container (CMS alleen)
  ↓ (REST API)
Astro Static Sites → Statische hosting (geen container!)
  - kindercafe-lemoise.nl → Static files
  - bloemenzaak-de-roos.nl → Static files
  - restaurant-het-plein.nl → Static files
```

**Hoe het werkt:**
1. Maurice bewerkt content in Wagtail admin
2. Astro haalt content op via REST API (build time)
3. Astro compileert statische sites
4. Statische sites naar CDN/hosting (gratis)

**Voordelen:**
- ✅ **Statische sites = gratis hosting** - Vercel/Netlify free tier
- ✅ **Sneller** - CDN delivery, geen server processing
- ✅ **Geen containers nodig** - Voor frontend
- ✅ **Lagere kosten** - Alleen backend container

**Nadelen:**
- ❌ **Complexer** - 2 stacks (Django + Astro)
- ❌ **REST API nodig** - Extra laag
- ❌ **Build proces** - Content updates = rebuild nodig
- ❌ **Meer code** - API client, build scripts, etc.

**Kosten:**
- Backend: ~€10-20/maand (1 container)
- Frontend: **Gratis** (statische hosting)
- **Totaal: ~€10-20/maand** (maar frontend is gratis)

---

## Vergelijking

| Feature | Wagtail Alleen | Wagtail + Astro |
|---------|---------------|-----------------|
| **Simpelheid** | ✅ Simpel (1 stack) | ❌ Complexer (2 stacks) |
| **Kosten** | ⚠️ ~€10-20/maand | ✅ ~€10-20/maand (maar frontend gratis) |
| **Snelheid** | ⚠️ Server-rendered | ✅ Statisch (sneller) |
| **Hosting** | ⚠️ Container nodig | ✅ Statisch (geen container) |
| **Learning curve** | ✅ Geen (Django bekend) | ⚠️ Astro leren |
| **"Geen poespas"** | ✅ Simpelste oplossing | ⚠️ Meer complexiteit |
| **Schaalbaarheid** | ⚠️ Server processing | ✅ CDN schaalt automatisch |

---

## Aanbeveling: **Wagtail Alleen** ⭐

**Waarom:**
1. ✅ **"Geen poespas maar wel resultaat"** - Simpelste oplossing
2. ✅ **Je kent Django al** - Geen learning curve
3. ✅ **1 stack** - Minder complexiteit
4. ✅ **Directe integratie** - Geen REST API nodig
5. ✅ **Werkt out-of-the-box** - Django Sites framework

**Wanneer Wagtail + Astro overwegen:**
- Als je later kosten wilt verlagen (statisch = gratis)
- Als snelheid cruciaal is (CDN delivery)
- Als je veel sites hebt (schaalbaarheid)

---

## Implementatie: Wagtail Alleen

**Hoe het werkt:**
1. Wagtail CMS setup (zoals gepland)
2. Django Sites framework voor multi-tenancy
3. Django templates voor frontend
4. Elke site = Django view met template
5. Multi-tenant via middleware (site detection)

**Voorbeeld:**
```python
# cms/views.py
from django.shortcuts import render
from wagtail.models import Page
from django.contrib.sites.models import Site

def page_view(request, slug):
    # Haal huidige site op
    site = Site.objects.get_current()
    
    # Haal page op voor deze site
    page = Page.objects.live().filter(site=site).get(slug=slug)
    
    # Render template
    return render(request, 'cms/page.html', {
        'page': page,
        'site': site,
    })
```

**Template:**
```django
<!-- cms/templates/cms/page.html -->
{% extends "base.html" %}

{% block content %}
<h1>{{ page.title }}</h1>
{{ page.content|richtext }}
{% endblock %}
```

**Multi-tenant:**
- Django Sites framework (ingebouwd)
- Middleware voor site detection (subdomain/domain)
- Elke site is geïsoleerd

---

## Conclusie

**Start met Wagtail Alleen (Django templates):**
- ✅ Simpelste oplossing
- ✅ Je kent Django al
- ✅ "Geen poespas maar wel resultaat"
- ✅ Werkt out-of-the-box

**Later upgraden naar Wagtail + Astro:**
- Als je kosten wilt verlagen (statisch = gratis)
- Als snelheid cruciaal is
- Als je veel sites hebt

**Filosofie:** "Geen poespas maar wel resultaat" = start simpel, upgrade later als nodig.

---

**Laatste update:** December 2024

