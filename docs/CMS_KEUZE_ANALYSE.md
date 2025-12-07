# CMS Keuze Analyse - Eerlijke Evaluatie (HERZIEN)

**Datum:** December 2024  
**Context:** Huidige Payload CMS implementatie heeft geen goede tenant isolatie in admin UI. Overweging: zelf bouwen vs. alternatief CMS.

**Belangrijk:** Developer heeft 15+ jaar Django ervaring (sinds 2009). Python/Django is comfort zone, niet Node.js/TypeScript.

> **Filosofie:** "Geen poespas maar wel resultaat" ⭐

---

## 🎯 Het Probleem

**Huidige situatie met Payload CMS:**
- ❌ Alle pagina's van alle tenants lopen door elkaar in admin UI
- ❌ Geen tenant field in Pages collection (niet geïmplementeerd)
- ❌ Geen site-selectie na inloggen
- ❌ Geen tenant-isolatie in admin interface
- ⚠️ Veel custom code nodig voor multi-tenancy

**Wat je WILT:**
- ✅ Inloggen → Site kiezen → Werken in geïsoleerde omgeving van die tenant
- ✅ Geen verwarring tussen verschillende tenants
- ✅ Duidelijke scheiding per site
- ✅ Simpel voor Maurice (copywriter, niet technisch)

---

## 🔍 Opties Evaluatie

### Optie 1: Zelf CMS Bouwen (FastAPI + PostgreSQL + React)

**Wat je moet bouwen:**
- ✅ Backend API (FastAPI) - **Je kent Python!**
- ✅ Database schema (PostgreSQL) - **Je kent SQL!**
- ✅ Admin UI (React + Tailwind) - Nieuw, maar simpel
- ✅ Authentication & Authorization - FastAPI heeft goede libraries
- ✅ Multi-tenant logica - **Je kent dit concept uit Django!**
- ✅ Rich text editor - Gebruik bestaande library (Tiptap, Quill)
- ✅ File uploads - FastAPI heeft ingebouwde support
- ✅ API voor Astro frontend - REST API, simpel
- ✅ Tenant isolatie in UI - Custom, maar precies wat je wilt
- ✅ Site-selectie na login - Custom, maar precies wat je wilt

**Tijd schatting (met Python ervaring):**
- Backend API: 1-2 weken (je kent Python!)
- Admin UI: 2-3 weken (React is nieuw, maar simpel)
- Multi-tenant logica: 3-5 dagen (je kent dit concept!)
- Testing & polish: 1 week
- **Totaal: 4-6 weken** (veel sneller met Python ervaring)

**Voordelen:**
- ✅ **Python stack** - Je comfort zone, 15 jaar ervaring
- ✅ **Volledige controle** - Precies wat je wilt
- ✅ **Geen vendor lock-in** - Je eigen code
- ✅ **FastAPI is modern** - Maar je kent Python al
- ✅ **Multi-tenant logica** - Je kent dit concept uit Django Sites framework
- ✅ **Astro frontend blijft** - Alleen backend verandert

**Nadelen:**
- ⚠️ **Admin UI bouwen** - React is nieuw voor je (maar simpel)
- ⚠️ **Onderhoud** - Je moet alles zelf onderhouden
- ⚠️ **Rich text editor** - Gebruik bestaande library (Tiptap, Quill)
- ⚠️ **Tijd** - 4-6 weken (maar met Python ervaring veel sneller)

**Eerlijke beoordeling (met Python ervaring):**
- ✅ **Interessant** - Met 15 jaar Python/Django ervaring is dit veel haalbaarder
- ✅ FastAPI is modern en snel, maar je kent Python al
- ✅ Multi-tenant logica ken je uit Django Sites framework
- ⚠️ Admin UI is nieuw (React), maar simpel met Tailwind
- ✅ Dit is "geen poespas" als je Python kent - je bouwt alleen wat je nodig hebt

---

### Optie 2: Wagtail (Python/Django CMS) ⭐⭐⭐

**Wat is Wagtail:**
- Python/Django-based CMS
- Zeer populair in Python wereld
- Goede multi-site support
- Mature en stabiel
- **Je kent Django al!**

**Multi-tenancy:**
- ✅ **Sites framework** - Django heeft ingebouwd "sites" concept
- ✅ Elke site is geïsoleerd
- ✅ Gebruikers kunnen toegang hebben tot meerdere sites
- ✅ **Site-selectie in admin UI (ingebouwd)** - Precies wat je wilt!
- ✅ Permissies per site (ingebouwd)

**Voordelen:**
- ✅ **Python/Django** - Je comfort zone, 15 jaar ervaring!
- ✅ **Sites framework** - Je kent dit al uit Django!
- ✅ **Echte multi-site support** - Ingebouwd, geen custom code
- ✅ **Site-selectie werkt out-of-the-box** - Precies wat je wilt
- ✅ Mature en stabiel
- ✅ Grote community
- ✅ Goede documentatie
- ✅ **Geen learning curve** - Je kent Django al
- ✅ REST API voor Astro frontend (Django REST framework)

**Nadelen:**
- ⚠️ **Django is zwaarder** - Maar je kent het al, dus geen probleem
- ⚠️ **Astro integratie** - Via REST API (maar dat kan prima)
- ⚠️ **Wagtail specifieke features** - Maar je gebruikt alleen wat je nodig hebt

**Eerlijke beoordeling (met Django ervaring):**
- ✅ **Zeer interessant** - Je kent Django al, geen learning curve
- ✅ Sites framework = precies wat je wilt (inloggen → site kiezen)
- ✅ Geen custom code nodig voor multi-tenant isolatie
- ✅ Past bij "geen poespas maar wel resultaat" - gebruik wat er is
- ✅ **Aanbevolen** - Met 15 jaar Django ervaring is dit de simpelste optie

---

### Optie 3: Directus (Switch van Payload)

**Wat is Directus:**
- Headless CMS (zoals Payload)
- Node.js/TypeScript stack
- **"Projects" = ingebouwde multi-tenant**

**Multi-tenancy:**
- ✅ **"Projects" concept** - echt ingebouwde multi-tenant
- ✅ Elke project is geïsoleerd
- ✅ Gebruikers kunnen lid zijn van meerdere projects
- ✅ **Project-selectie na login** (ingebouwd in UI)
- ✅ Permissies per project (ingebouwd)
- ✅ **Werkt out-of-the-box, geen custom code nodig**

**Voordelen:**
- ✅ **Echte ingebouwde multi-tenant** - geen custom code
- ✅ **Project-selectie in UI** - precies wat je wilt
- ✅ Self-hostable
- ✅ REST & GraphQL API
- ✅ Werkt met Astro (via API)
- ✅ Mature en stabiel
- ✅ Grote community

**Nadelen:**
- ❌ **Node.js/TypeScript stack** - Niet je comfort zone
- ⚠️ Meer features dan nodig (maar je gebruikt alleen wat je nodig hebt)
- ⚠️ "Projects" concept is iets anders dan echte multi-tenancy (maar werkt goed)

**Eerlijke beoordeling (met Python ervaring):**
- ⚠️ **Werkt wel** - Maar Node.js is niet je comfort zone
- ⚠️ "Projects" = precies wat je wilt, maar je moet Node.js leren
- ⚠️ Waarom Node.js als je Python kent?

---

### Optie 4: Payload CMS Fixen (Huidige Stack)

**Wat moet gebeuren:**
- ✅ Tenant field toevoegen aan Pages collection
- ✅ Custom admin UI component voor site-selectie
- ✅ Custom access control per tenant
- ✅ Custom filtering in admin UI
- ✅ Custom tenant context in admin

**Tijd schatting:**
- Tenant field toevoegen: 1 dag
- Site-selectie UI: 2-3 dagen
- Access control: 2-3 dagen
- Testing: 1-2 dagen
- **Totaal: 1-2 weken**

**Voordelen:**
- ✅ Blijf bij huidige stack (al opgezet)
- ✅ Minder werk dan zelf bouwen

**Nadelen:**
- ❌ **Node.js/TypeScript** - Niet je comfort zone
- ❌ **Veel custom code** - precies wat je nu al hebt
- ❌ **Geen ingebouwde oplossing** - je moet alles zelf bouwen
- ❌ **Onderhoud** - custom code moet je onderhouden
- ⚠️ Payload heeft geen ingebouwde site-selectie UI

**Eerlijke beoordeling (met Python ervaring):**
- ❌ **Niet aanbevolen** - Node.js is niet je comfort zone
- ❌ Dit is wat je nu al doet, en het werkt niet goed
- ❌ Waarom blijven in Node.js als je Python kent?

---

## 🎯 Aanbeveling: Wagtail (Python/Django) ⭐

**Waarom Wagtail (met 15 jaar Django ervaring):**
1. ✅ **Python/Django = je comfort zone**
   - Je kent Django al, geen learning curve
   - 15 jaar ervaring = snel werken

2. ✅ **Sites framework = precies wat je wilt**
   - Inloggen → Site kiezen → Werken in geïsoleerde omgeving
   - Dit is ingebouwd in Django, geen custom code

3. ✅ **Geen poespas maar wel resultaat**
   - Gebruik wat er is (Django Sites), bouw niet zelf
   - Werkt out-of-the-box

4. ✅ **Maurice-first**
   - Simpele UI: inloggen, site kiezen, werken
   - Geen verwarring tussen sites
   - Django admin is bekend en simpel

5. ✅ **Self-hostable**
   - Gratis, open source
   - Volledige controle
   - Docker setup (zoals je al hebt)

**Wat je moet doen:**
1. Wagtail opzetten (Docker, PostgreSQL)
2. Sites framework configureren (ingebouwd in Django)
3. Wagtail models aanmaken (Pages, Settings)
4. REST API setup (Django REST framework)
5. Astro frontend aanpassen (API calls naar Wagtail)

**Tijd schatting (met Django ervaring):**
- Wagtail setup: 1 dag (je kent Django al!)
- Sites framework: 1 dag (je kent dit al!)
- Models & admin: 2-3 dagen
- REST API: 1-2 dagen (Django REST framework)
- Astro integratie: 2-3 dagen
- Testing: 1 dag
- **Totaal: 1-2 weken** (veel sneller met Django ervaring)

---

## 📊 Vergelijking Tabel (HERZIEN - met Python/Django ervaring)

| Feature | Zelf Bouwen (FastAPI) | Wagtail | Directus | Payload Fix |
|---------|----------------------|---------|----------|-------------|
| **Multi-tenant isolatie** | ✅ Volledig custom | ✅ Ingebouwd (Sites) | ✅ Ingebouwd (Projects) | ⚠️ Custom code |
| **Site-selectie UI** | ✅ Volledig custom | ✅ Ingebouwd | ✅ Ingebouwd | ⚠️ Custom code |
| **Tijd** | ⚠️ 4-6 weken | ✅ 1-2 weken | ⚠️ 1-2 weken | ⚠️ 1-2 weken |
| **Onderhoud** | ❌ Alles zelf | ✅ Community | ✅ Community | ⚠️ Custom code |
| **Stack** | ✅ Python (comfort zone!) | ✅ Python/Django (comfort zone!) | ❌ Node.js | ❌ Node.js |
| **Learning curve** | ⚠️ React nieuw | ✅ Geen (Django bekend!) | ❌ Node.js nieuw | ❌ Node.js nieuw |
| **"Geen poespas"** | ⚠️ Veel werk | ✅ Gebruik wat er is | ✅ Gebruik wat er is | ⚠️ Custom code |
| **Maurice-friendly** | ⚠️ Onbekend | ✅ Goed (Django admin) | ✅ Goed | ⚠️ Custom UI |
| **Comfort zone** | ✅ Python bekend | ✅ Django bekend | ❌ Node.js onbekend | ❌ Node.js onbekend |

---

## 🎯 Conclusie (HERZIEN)

**Aanbeveling: Wagtail (Python/Django)** ⭐

**Waarom (met 15 jaar Django ervaring):**
- ✅ **Python/Django = je comfort zone** - Geen learning curve
- ✅ **Sites framework = precies wat je wilt** - Inloggen → site kiezen
- ✅ **Werkt out-of-the-box** - Geen custom code voor multi-tenant
- ✅ **Past bij "geen poespas maar wel resultaat"** - Gebruik wat er is
- ✅ **Self-hostable** - Gratis, open source
- ✅ **1-2 weken werk** - Veel sneller met Django ervaring
- ✅ **Django admin** - Maurice-friendly, simpel en bekend

**Alternatief: Zelf bouwen met FastAPI**
- ✅ **Python stack** - Je comfort zone
- ✅ **Volledige controle** - Precies wat je wilt
- ⚠️ **4-6 weken werk** - Meer tijd, maar je kent Python
- ⚠️ **React admin UI** - Nieuw voor je, maar simpel met Tailwind

**Wat NIET te doen:**
- ❌ **Directus** - Node.js is niet je comfort zone
- ❌ **Payload fixen** - Node.js is niet je comfort zone, blijft custom code

**Volgende stap:**
1. Test Wagtail lokaal (Docker)
2. Configureer Sites framework (ingebouwd in Django)
3. Test site-selectie in Django admin UI
4. Als het werkt: migreer van Payload naar Wagtail

---

## 📝 Notities (HERZIEN)

**Over zelf bouwen (met Python ervaring):**
- ✅ **Met 15 jaar Python/Django ervaring is dit veel haalbaarder**
- ✅ FastAPI is modern en snel, maar je kent Python al
- ✅ Multi-tenant logica ken je uit Django Sites framework
- ⚠️ Admin UI is nieuw (React), maar simpel met Tailwind
- ⚠️ 4-6 weken werk (veel sneller dan zonder Python ervaring)

**Over Wagtail:**
- ✅ **Django Sites framework = precies wat je wilt**
- ✅ Je kent Django al, geen learning curve
- ✅ Site-selectie werkt out-of-the-box
- ✅ Geen custom code nodig voor multi-tenant isolatie
- ✅ Django admin is Maurice-friendly (simpel en bekend)

**Over Payload/Directus:**
- ❌ **Node.js stack is niet je comfort zone**
- ❌ Waarom Node.js als je Python kent?
- ❌ Learning curve voor iets wat je al kent (Django)

**Filosofie:**
- "Geen poespas maar wel resultaat" = gebruik wat je al kent
- **Wagtail gebruikt Django Sites = je kent dit al!**
- Waarom Node.js leren als je Django al kent?
- **Met 15 jaar Django ervaring is Wagtail de simpelste optie**

---

**Laatste update:** December 2024

