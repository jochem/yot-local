"""
CMS views voor page rendering met template selectie
"""
from django.shortcuts import render
from wagtail.models import Page, Site
from cms.models import SiteSettings


def get_template_for_site(site):
    """
    Haal template op voor deze site
    """
    try:
        site_settings = SiteSettings.for_site(site)
        return site_settings.template or "default"
    except SiteSettings.DoesNotExist:
        return "default"


def page_view(request, slug):
    """
    Render een pagina met site-specifieke template
    """
    # Haal huidige site op (via middleware of request)
    site = Site.objects.get_current(request)
    
    # Haal page op voor deze site
    try:
        page = Page.objects.live().in_site(site).get(slug=slug)
    except Page.DoesNotExist:
        # Fallback: probeer zonder site filter
        try:
            page = Page.objects.live().get(slug=slug)
        except Page.DoesNotExist:
            from django.http import Http404
            raise Http404("Page not found")
    
    # Haal template op voor deze site
    template_name = get_template_for_site(site)
    
    # Bepaal template path op basis van page type
    if page.specific_class.__name__ == "HomePage":
        template_path = f"cms/templates/{template_name}/home_page.html"
    else:
        template_path = f"cms/templates/{template_name}/standard_page.html"
    
    # Render Django template met site-specifieke base template
    return render(request, template_path, {
        "page": page,
        "site": site,
        "template": template_name,
    })

