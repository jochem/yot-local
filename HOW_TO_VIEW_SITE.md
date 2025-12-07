# Hoe krijg je de juiste site te zien?

## ✅ Site is aangemaakt!

De site is succesvol aangemaakt met:
- **Site naam**: YOT Local
- **Domain**: localhost:8000
- **Template**: yot (YOT minimalisme template)
- **HomePage**: Home

## 🌐 Site bekijken

### Frontend (Publieke site)
Open in je browser:
```
http://localhost:8000/
```

Je zou nu de YOT template moeten zien met:
- YOT minimalisme design
- Tailwind CSS styling
- Hero section met grote titel
- Features sectie
- Footer met navigatie

### Admin (Wagtail CMS)
Open in je browser:
```
http://localhost:8000/admin/
```

Login met:
- **Username**: `admin`
- **Password**: (moet je eerst instellen, zie hieronder)

## 🔑 Password instellen voor admin

```bash
docker compose exec wagtail python manage.py changepassword admin
```

Of reset via Django shell:
```bash
docker compose exec wagtail python manage.py shell
```

In de shell:
```python
from django.contrib.auth import get_user_model
User = get_user_model()
user = User.objects.get(username='admin')
user.set_password('jouw-wachtwoord')
user.save()
```

## ⚙️ Template wijzigen

Als je een ander template wilt gebruiken (default, lemoise, of yot):

1. Ga naar Wagtail admin: http://localhost:8000/admin/
2. Ga naar **Settings** → **Site Instellingen**
3. Kies het gewenste template in het dropdown menu
4. Klik **Save**

De site gebruikt nu automatisch het gekozen template!

## 📝 Content bewerken

1. Ga naar Wagtail admin: http://localhost:8000/admin/
2. Klik op **Pages** in het menu
3. Klik op **Home** om de homepage te bewerken
4. Pas de content aan (intro, body, etc.)
5. Klik **Publish** om de wijzigingen live te zetten

## 🆕 Nieuwe site aanmaken

Om een nieuwe site aan te maken (multi-tenant):

```bash
docker compose exec wagtail python manage.py shell
```

In de shell:
```python
from django.contrib.sites.models import Site as DjangoSite
from wagtail.models import Site as WagtailSite
from cms.models import HomePage, SiteSettings
from wagtail.models import Page

# 1. Maak Django Site
django_site = DjangoSite.objects.create(
    domain='nieuwe-site.localhost:8000',
    name='Nieuwe Site'
)

# 2. Maak HomePage
root = Page.objects.get(depth=1)
homepage = HomePage(title="Home", slug="home")
root.add_child(instance=homepage)
homepage.save()

# 3. Maak Wagtail Site
wagtail_site = WagtailSite.objects.create(
    hostname='nieuwe-site.localhost',
    port=8000,
    site_name='Nieuwe Site',
    root_page=homepage
)

# 4. Maak SiteSettings
SiteSettings.objects.create(
    site=wagtail_site,
    template='yot',  # of 'default', 'lemoise'
    site_name='Nieuwe Site'
)
```

Of gebruik het setup script:
```bash
docker compose exec wagtail python setup_site.py
```

## 🔍 Troubleshooting

### Site niet zichtbaar?
- Check of containers draaien: `docker compose ps`
- Check logs: `docker compose logs wagtail`
- Check of site bestaat: `docker compose exec wagtail python manage.py shell -c "from wagtail.models import Site; print(Site.objects.all())"`

### Verkeerd template?
- Check SiteSettings: Ga naar Settings → Site Instellingen in admin
- Check of template bestaat: `ls cms/templates/`

### 404 Error?
- Check of HomePage bestaat en gepubliceerd is
- Check of Wagtail Site correct is gekoppeld aan HomePage
- Check URL: moet exact `http://localhost:8000/` zijn (geen trailing slash)

## 📚 Meer informatie

- Wagtail admin: http://localhost:8000/admin/
- Wagtail docs: https://docs.wagtail.org/
- Django Sites: https://docs.djangoproject.com/en/stable/ref/contrib/sites/

