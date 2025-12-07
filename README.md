# Wagtail Backend - YOT Local

Wagtail CMS backend voor YOT Local multi-tenant website platform.

**Status:** Deze repository bevat de volledige Wagtail implementatie zoals deze op dit moment staat, inclusief database dump en relevante documentatie.

---

## 📦 Wat zit er in deze repository?

- **Wagtail Backend Code** - Volledige Django/Wagtail implementatie
- **Database Dump** - `database_dump.sql` met alle huidige data
- **Documentatie** - Relevante documenten in `docs/` directory
- **Docker Setup** - Complete containerized setup
- **Templates** - Multi-tenant templates (default, lemoise, yot)

---

## 🛠️ Tech Stack

- **Wagtail CMS** - Python/Django-based CMS
- **Django Sites Framework** - Multi-tenant support
- **PostgreSQL** - Database
- **Docker** - Containerized deployment

---

## 🚀 Quick Start

### 1. Environment Variables

Kopieer `.env.example` naar `.env` en vul de waarden in:

```bash
cp .env.example .env
```

**Minimale .env configuratie:**
```env
POSTGRES_DB=wagtail
POSTGRES_USER=wagtail
POSTGRES_PASSWORD=your-secure-password
SECRET_KEY=your-django-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

### 2. Database Restore

Herstel de database vanuit de dump:

```bash
# Start PostgreSQL container eerst
docker compose up -d postgres

# Wacht tot PostgreSQL klaar is
docker compose exec postgres pg_isready -U wagtail

# Restore database
docker compose exec -T postgres psql -U wagtail wagtail < database_dump.sql
```

### 3. Docker Setup

Start alle containers:

```bash
docker compose up -d
```

### 4. Database Migrations

Run migrations (als nodig):

```bash
docker compose exec wagtail python manage.py migrate
```

### 5. Collect Static Files

```bash
docker compose exec wagtail python manage.py collectstatic --noinput
```

### 6. Create Superuser (als nodig)

Maak een admin gebruiker:

```bash
docker compose exec wagtail python manage.py createsuperuser
```

**Of gebruik bestaande admin uit database dump** (als die erin zit).

---

## 🌐 Access

- **Wagtail Admin**: http://localhost:8000/admin/
- **Frontend**: http://localhost:8000/
- **Django Admin**: http://localhost:8000/django-admin/
- **REST API**: http://localhost:8000/api/

---

## 📚 Documentatie

Alle relevante documentatie staat in de `docs/` directory:

- **`CMS_KEUZE_ANALYSE.md`** - Waarom Wagtail gekozen is (met Python/Django ervaring)
- **`WAGTAIL_ASTRO_KEUZE.md`** - Analyse: Wagtail alleen vs. Wagtail + Astro
- **`WAGTAIL_PERMISSIONS_PROBLEEM.md`** - Multi-tenant permissions uitdagingen
- **`CMS_CONTENT_HOMEPAGE.md`** - Content voor homepage (copy-paste ready)
- **`project-brief.md`** - Volledige project context en filosofie

**Lokale documentatie:**
- **`README.md`** - Dit bestand
- **`QUICK_START.md`** - Snelle startgids
- **`HOW_TO_VIEW_SITE.md`** - Hoe sites te bekijken en beheren

---

## 🏗️ Multi-Tenancy

Elke tenant is een Django Site. Gebruikers kunnen inloggen, een site kiezen, en werken in een geïsoleerde omgeving.

### Site Settings

Per site kan een template gekozen worden:
- `default` - Standaard template
- `lemoise` - Le Moïse template
- `yot` - YOT minimalisme template

Configureer dit in Wagtail admin: **Settings → Site Instellingen**

### Nieuwe Site Aanmaken

Zie `HOW_TO_VIEW_SITE.md` voor uitgebreide instructies, of gebruik het setup script:

```bash
docker compose exec wagtail python setup_site.py
```

---

## 🎨 Templates

Templates staan in `cms/templates/`:

- `default/` - Standaard template
- `lemoise/` - Le Moïse template (kinderkleding winkel)
- `yot/` - YOT minimalisme template

Elke template heeft:
- `base.html` - Base template
- `home_page.html` - Homepage template
- `standard_page.html` - Standaard pagina template

---

## 🔧 Development

### Run Development Server

```bash
docker compose up
```

### Create New Page Types

Voeg nieuwe page types toe in `cms/models.py`:

```python
from wagtail.models import Page
from wagtail.fields import RichTextField
from wagtail.admin.panels import FieldPanel

class MyPage(Page):
    body = RichTextField()
    
    content_panels = Page.content_panels + [
        FieldPanel("body"),
    ]
```

### Add Templates

Voeg templates toe in `cms/templates/{template_name}/`:
- `base.html` - Base template
- `home_page.html` - Homepage template
- `standard_page.html` - Standaard pagina template

### REST API

De REST API is beschikbaar op `/api/`:

```bash
# Haal alle sites op
curl http://localhost:8000/api/sites/

# Haal pages op voor een site
curl http://localhost:8000/api/pages/?site_id=1

# Haal page "home" op voor een site
curl http://localhost:8000/api/pages/by_slug/?slug=home&site_id=1
```

---

## 🗄️ Database

### Database Dump

De `database_dump.sql` bevat:
- Alle database schema's
- Alle data (sites, pages, users, etc.)
- Migrations status

### Restore Database

```bash
docker compose exec -T postgres psql -U wagtail wagtail < database_dump.sql
```

### Backup Database

```bash
docker compose exec -T postgres pg_dump -U wagtail wagtail > backup_$(date +%Y%m%d_%H%M%S).sql
```

---

## 🐛 Troubleshooting

### Database connection error
```bash
# Check of PostgreSQL draait
docker compose ps

# Restart containers
docker compose restart
```

### Migrations error
```bash
# Run migrations opnieuw
docker compose exec wagtail python manage.py migrate
```

### Static files error
```bash
# Collect static files opnieuw
docker compose exec wagtail python manage.py collectstatic --noinput
```

### API geeft geen data
- Check of Site correct is ingesteld
- Check of Page gepubliceerd is (live = True)
- Check of Site correct is geselecteerd in Page

### Site niet zichtbaar?
- Check of containers draaien: `docker compose ps`
- Check logs: `docker compose logs wagtail`
- Check of site bestaat: `docker compose exec wagtail python manage.py shell -c "from wagtail.models import Site; print(Site.objects.all())"`

---

## 📋 Filosofie

**"Geen poespas maar wel resultaat"** ⭐

- Simpel, werkend, geen over-engineering
- Django Sites framework voor multi-tenancy
- Per-site template selectie
- Maurice-first design (simpel voor copywriters)
- Python/Django = comfort zone (15+ jaar ervaring)

---

## 📝 Belangrijke Notities

### Multi-Tenant Permissions

**Let op:** Wagtail's multi-tenant via Django Sites heeft geen ingebouwde per-site permissions. Zie `docs/WAGTAIL_PERMISSIONS_PROBLEEM.md` voor details en alternatieven.

**Aanbeveling voor productie:**
- **Tier 1:** Statisch (geen CMS)
- **Tier 2:** Aparte Wagtail installaties (één per site)
- **Tier 3:** Aparte Wagtail + custom (één per site)

### Wagtail vs. Astro

Zie `docs/WAGTAIL_ASTRO_KEUZE.md` voor analyse:
- **Wagtail Alleen** (Django templates) - Aanbevolen voor simpliciteit
- **Wagtail + Astro** (REST API) - Voor statische hosting en lagere kosten

---

## 🔗 Belangrijke Links

- **Wagtail Docs**: https://docs.wagtail.org/
- **Django Sites**: https://docs.djangoproject.com/en/stable/ref/contrib/sites/
- **Django REST Framework**: https://www.django-rest-framework.org/

---

## 📅 Status

**Datum:** December 2024  
**Versie:** Wagtail implementatie zoals deze nu staat  
**Database:** Inclusief in `database_dump.sql`

---

## 👥 Project Context

**YOT Local** is een samenwerking tussen:
- **Maurice Driessens (Municatie.com)** - Content partner, copywriter
- **Jochem Oosterveen (yot.nl)** - Technische partner

**Doel:** Betaalbare websites voor lokale ondernemers - professioneel, modern, tegen lage kosten.

Zie `docs/project-brief.md` voor volledige project context en filosofie.

---

**"Geen poespas maar wel resultaat"** ⭐
