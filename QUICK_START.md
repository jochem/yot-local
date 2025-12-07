# Wagtail Backend - Quick Start

Snelle startgids voor Wagtail backend setup.

## 1. Setup uitvoeren

```bash
cd wagtail-backend
./setup.sh
```

Dit script:
- Maakt `.env` aan (als die niet bestaat)
- Start Docker containers
- Voert database migraties uit
- Collect static files

## 2. Maak Superuser

```bash
docker-compose exec wagtail python manage.py createsuperuser
```

## 3. Open Wagtail Admin

Ga naar: http://localhost:8000/admin

## 4. Maak een Site (Tenant)

1. In Django admin, ga naar **Sites** > **Sites**
2. Klik op **Add Site**
3. Vul in:
   - **Domain name**: Bijv. `lemoise.localhost` of `lemoise.nl`
   - **Display name**: Bijv. `Le Moïse`
4. Sla op

## 5. Maak HomePage voor de Site

1. Ga naar **Pages** in Wagtail admin
2. Klik op **Add child page**
3. Kies **Home Page**
4. Vul de velden in:
   - **Title**: Bijv. "Welkom bij Le Moïse"
   - **Hero title**: Bijv. "Le Moïse"
   - **Hero subtitle**: Bijv. "Kinderkleding & Zwangerschapsmode"
   - **Intro**: Introductietekst (RichText)
5. **Belangrijk**: Selecteer de juiste **Site** in de sidebar
6. Klik op **Publish**

## 6. Test REST API

```bash
# Haal alle sites op
curl http://localhost:8000/api/sites/

# Haal pages op voor een site (via site_id)
curl http://localhost:8000/api/pages/?site_id=1

# Haal page "home" op voor een site
curl http://localhost:8000/api/pages/by_slug/?slug=home&site_id=1
```

## 7. Test Astro Frontend

Zorg dat `PUBLIC_WAGTAIL_URL=http://localhost:8000` in je `.env` staat (project root).

Start Astro:
```bash
npm run dev
```

Ga naar: http://localhost:4321

## Multi-Tenancy

**Hoe het werkt:**
- Elke tenant = 1 Django Site
- Pages zijn gekoppeld aan een Site
- Django admin toont alleen pages van de geselecteerde site
- Site-selectie dropdown in Django admin (ingebouwd)

**Voor Maurice (copywriter):**
1. Log in op http://localhost:8000/admin
2. Kies de juiste Site in de dropdown (rechtsboven)
3. Werk alleen met pages van die Site
4. Geen verwarring tussen verschillende sites!

## Troubleshooting

### Database connection error
```bash
# Check of PostgreSQL draait
docker-compose ps

# Restart containers
docker-compose restart
```

### Migrations error
```bash
# Run migrations opnieuw
docker-compose exec wagtail python manage.py migrate
```

### Static files error
```bash
# Collect static files opnieuw
docker-compose exec wagtail python manage.py collectstatic --noinput
```

### API geeft geen data
- Check of Site correct is ingesteld
- Check of Page gepubliceerd is (live = True)
- Check of Site correct is geselecteerd in Page

## Belangrijke URLs

- **Wagtail Admin**: http://localhost:8000/admin
- **REST API**: http://localhost:8000/api/
- **Django Admin**: http://localhost:8000/django-admin/
- **Astro Frontend**: http://localhost:4321

## Filosofie

**"Geen poespas maar wel resultaat"** ⭐

- Gebruik wat Django/Wagtail al heeft (Sites framework)
- Geen custom code voor multi-tenant isolatie
- Simpel, werkend, geen over-engineering
- Python/Django = comfort zone (15+ jaar ervaring)

