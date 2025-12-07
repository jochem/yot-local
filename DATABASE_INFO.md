# Database Dump Informatie

## Database Dump

**Bestand:** `database_dump.sql`

**Datum:** December 2024

**Database:** PostgreSQL 16.11

**Inhoud:**
- Volledige database schema
- Alle data (sites, pages, users, content, etc.)
- Migrations status

## Restore Instructies

### Via Docker Compose

```bash
# Start PostgreSQL container
docker compose up -d postgres

# Wacht tot PostgreSQL klaar is
docker compose exec postgres pg_isready -U wagtail

# Restore database
docker compose exec -T postgres psql -U wagtail wagtail < database_dump.sql
```

### Direct via psql

```bash
psql -U wagtail -d wagtail < database_dump.sql
```

## Database Configuratie

**Default waarden (uit docker-compose.yml):**
- Database: `wagtail`
- User: `wagtail`
- Password: (zie `.env` bestand)
- Host: `postgres` (in Docker) of `localhost` (lokaal)
- Port: `5432`

## Backup Maken

```bash
# Via Docker
docker compose exec -T postgres pg_dump -U wagtail wagtail > backup_$(date +%Y%m%d_%H%M%S).sql

# Direct
pg_dump -U wagtail wagtail > backup_$(date +%Y%m%d_%H%M%S).sql
```

## Belangrijke Tabellen

- `cms_homepage` - Homepage content
- `cms_standardpage` - Standaard pagina's
- `cms_sitesettings` - Site instellingen (templates, etc.)
- `wagtailcore_page` - Wagtail page structuur
- `wagtailcore_site` - Wagtail sites
- `django_site` - Django Sites framework
- `auth_user` - Gebruikers

## Let Op

⚠️ **Security:** De database dump kan gevoelige informatie bevatten (wachtwoorden, etc.). 
- Gebruik alleen in development/test omgevingen
- Verwijder gevoelige data voordat je deelt
- Gebruik sterke wachtwoorden in productie

