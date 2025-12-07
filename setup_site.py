#!/usr/bin/env python
"""
Setup script om een Wagtail site aan te maken met homepage en template configuratie
"""
import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "wagtail_backend.settings.dev")
django.setup()

from django.contrib.sites.models import Site as DjangoSite
from wagtail.models import Site as WagtailSite, Page
from cms.models import HomePage, SiteSettings
from django.contrib.contenttypes.models import ContentType


def setup_site(domain="localhost:8000", hostname="localhost", port=8000, site_name="YOT Local", template="yot"):
    """
    Maak een complete site setup aan:
    1. Django Site
    2. HomePage
    3. Wagtail Site (gekoppeld aan HomePage)
    4. SiteSettings (met template selectie)
    """
    
    # 1. Maak of haal Django Site op
    django_site, created = DjangoSite.objects.get_or_create(
        domain=domain,
        defaults={"name": site_name}
    )
    if created:
        print(f"✅ Django Site aangemaakt: {domain}")
    else:
        print(f"ℹ️  Django Site bestaat al: {domain}")
    
    # 2. Haal root page op (of maak aan als die niet bestaat)
    root_pages = Page.objects.filter(depth=1)
    if not root_pages.exists():
        # Maak root page aan
        root_page = Page(
            title="Root",
            slug="root",
            content_type=ContentType.objects.get_for_model(Page),
            path="0001",
            depth=1,
            numchild=0,
            url_path="/",
        )
        root_page.save()
        print("✅ Root page aangemaakt")
    else:
        root_page = root_pages.first()
        print(f"ℹ️  Root page bestaat al: {root_page.title}")
    
    # 3. Maak HomePage aan (als die nog niet bestaat)
    homepage_content_type = ContentType.objects.get_for_model(HomePage)
    
    # Check of er al een HomePage is
    existing_homepages = HomePage.objects.all()
    
    if existing_homepages.exists():
        homepage = existing_homepages.first()
        print(f"ℹ️  HomePage bestaat al: {homepage.title} (slug: {homepage.slug})")
    else:
        # Check of er al een pagina met slug "home" is
        existing_home = Page.objects.filter(slug="home").first()
        if existing_home and existing_home.content_type.model != "homepage":
            # Verwijder oude pagina
            print(f"⚠️  Oude pagina met slug 'home' gevonden, wordt verwijderd...")
            existing_home.delete()
            existing_home = None
        
        if existing_home and existing_home.content_type.model == "homepage":
            # Bestaande HomePage gebruiken
            homepage = existing_home.specific
            print(f"ℹ️  Bestaande HomePage gevonden: {homepage.title}")
        else:
            # Maak nieuwe HomePage aan als child van root
            homepage = HomePage(
                title="Home",
                slug="home",
                content_type=homepage_content_type,
            )
            root_page.add_child(instance=homepage)
            homepage.intro = "<p>Welkom bij YOT Local</p>"
            homepage.body = "<p>Dit is de homepage van je site.</p>"
            homepage.save()
            print(f"✅ HomePage aangemaakt: {homepage.title}")
    
    # 4. Maak of update Wagtail Site
    wagtail_site, created = WagtailSite.objects.get_or_create(
        hostname=hostname,
        port=port,
        defaults={
            "site_name": site_name,
            "root_page": homepage,
            "is_default_site": True,
        }
    )
    
    if not created:
        # Update bestaande site
        wagtail_site.site_name = site_name
        wagtail_site.root_page = homepage
        wagtail_site.is_default_site = True
        wagtail_site.save()
        print(f"✅ Wagtail Site bijgewerkt: {site_name}")
    else:
        print(f"✅ Wagtail Site aangemaakt: {site_name}")
    
    # 5. Maak SiteSettings aan met template selectie
    site_settings, created = SiteSettings.objects.get_or_create(
        site=wagtail_site,
        defaults={
            "template": template,
            "site_name": site_name,
        }
    )
    
    if not created:
        # Update bestaande settings
        site_settings.template = template
        site_settings.site_name = site_name
        site_settings.save()
        print(f"✅ SiteSettings bijgewerkt: template={template}")
    else:
        print(f"✅ SiteSettings aangemaakt: template={template}")
    
    print("\n" + "="*60)
    print("🎉 Site setup voltooid!")
    print("="*60)
    print(f"Site naam: {site_name}")
    print(f"Domain: {domain}")
    print(f"Template: {template}")
    print(f"HomePage URL: http://{hostname}:{port}/")
    print(f"Admin URL: http://{hostname}:{port}/admin/")
    print("="*60)


if __name__ == "__main__":
    # Maak standaard site aan met YOT template
    setup_site(
        domain="localhost:8000",
        hostname="localhost",
        port=8000,
        site_name="YOT Local",
        template="yot"
    )

