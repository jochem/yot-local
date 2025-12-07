"""
CMS models voor YOT Local
- HomePage: Homepage model
- StandardPage: Standaard pagina model
- SiteSettings: Per-site instellingen inclusief template selectie
"""
from django.db import models
from django.shortcuts import render
from wagtail.models import Page, Site
from wagtail.contrib.settings.models import BaseSiteSetting, register_setting
from wagtail.fields import RichTextField, StreamField
from wagtail.blocks import RichTextBlock, CharBlock, TextBlock
from wagtail.admin.panels import FieldPanel


class HomePage(Page):
    """
    Homepage model voor elke site
    """
    # Hero sectie velden
    hero_title = models.CharField(
        max_length=255,
        blank=True,
        help_text="Hero titel (bijv. 'Welkom bij YOT Local'). Laat leeg om pagina titel te gebruiken.",
    )
    hero_subtitle = RichTextField(
        blank=True,
        help_text="Hero subtitle/intro tekst die onder de titel verschijnt",
    )
    
    # Intro veld (voor backwards compatibility)
    intro = RichTextField(blank=True, help_text="Introductie tekst voor de homepage (oude veld, gebruik hero_subtitle)")
    
    # StreamField voor flexibele content met split block feature
    body = StreamField([
        ('rich_text', RichTextBlock(
            label='Rich Text',
            help_text='Tekst met opmaak. Je kunt dit block splitten door op de cursor te klikken en "Split block" te kiezen.',
            template='blocks/rich_text_block.html',
        )),
        ('heading', CharBlock(
            label='Heading',
            help_text='Een heading/titel',
            max_length=255,
            template='blocks/heading_block.html',
        )),
        ('paragraph', TextBlock(
            label='Paragraaf',
            help_text='Een simpele tekst paragraaf',
            template='blocks/paragraph_block.html',
        )),
    ], blank=True, use_json_field=True, help_text="Hoofdcontent voor de homepage. Je kunt blocks toevoegen, verwijderen en splitten.")

    content_panels = Page.content_panels + [
        FieldPanel("hero_title"),
        FieldPanel("hero_subtitle"),
        FieldPanel("intro"),
        FieldPanel("body"),
    ]

    def get_template(self, request):
        """
        Haal template op op basis van SiteSettings
        """
        # Import hier om circular import te voorkomen
        from cms.models import SiteSettings
        
        site = Site.find_for_request(request)
        try:
            site_settings = SiteSettings.for_site(site)
            template_name = site_settings.template or "default"
        except (SiteSettings.DoesNotExist, AttributeError):
            template_name = "default"
        
        return f"{template_name}/home_page.html"

    def serve(self, request):
        """
        Custom serve method met template selectie
        """
        return render(
            request,
            self.get_template(request),
            {
                "page": self,
                "site": Site.find_for_request(request),
            },
        )

    class Meta:
        verbose_name = "Homepage"
        verbose_name_plural = "Homepages"


class StandardPage(Page):
    """
    Standaard pagina model voor content pagina's
    """
    intro = RichTextField(blank=True, help_text="Introductie tekst")
    
    # StreamField voor flexibele content met split block feature
    body = StreamField([
        ('rich_text', RichTextBlock(
            label='Rich Text',
            help_text='Tekst met opmaak. Je kunt dit block splitten door op de cursor te klikken en "Split block" te kiezen.',
        )),
        ('heading', CharBlock(
            label='Heading',
            help_text='Een heading/titel',
            max_length=255,
        )),
        ('paragraph', TextBlock(
            label='Paragraaf',
            help_text='Een simpele tekst paragraaf',
        )),
    ], blank=True, use_json_field=True, help_text="Hoofdcontent. Je kunt blocks toevoegen, verwijderen en splitten.")

    content_panels = Page.content_panels + [
        FieldPanel("intro"),
        FieldPanel("body"),
    ]

    def get_template(self, request):
        """
        Haal template op op basis van SiteSettings
        """
        # Import hier om circular import te voorkomen
        from cms.models import SiteSettings
        
        site = Site.find_for_request(request)
        try:
            site_settings = SiteSettings.for_site(site)
            template_name = site_settings.template or "default"
        except (SiteSettings.DoesNotExist, AttributeError):
            template_name = "default"
        
        return f"{template_name}/standard_page.html"

    def serve(self, request):
        """
        Custom serve method met template selectie
        """
        return render(
            request,
            self.get_template(request),
            {
                "page": self,
                "site": Site.find_for_request(request),
            },
        )

    class Meta:
        verbose_name = "Standaard Pagina"
        verbose_name_plural = "Standaard Pagina's"


@register_setting
class SiteSettings(BaseSiteSetting):
    """
    Site-specifieke instellingen, inclusief template keuze
    
    BaseSiteSetting zorgt automatisch voor:
    - Per-site isolatie (elke site heeft eigen settings)
    - Admin interface in Wagtail (Settings menu)
    - for_site() method om settings op te halen
    """
    template = models.CharField(
        max_length=50,
        choices=[
            ("default", "Default"),
            ("lemoise", "Le Moïse"),
            ("yot", "YOT"),
        ],
        default="default",
        help_text="Kies het template voor deze site",
    )
    site_name = models.CharField(
        max_length=255,
        blank=True,
        help_text="Naam van de site (optioneel)",
    )

    panels = [
        FieldPanel("template"),
        FieldPanel("site_name"),
    ]

    class Meta:
        verbose_name = "Site Instellingen"
        verbose_name_plural = "Site Instellingen"
