"""
Django REST Framework serializers voor Wagtail pages.
"""
from rest_framework import serializers
from wagtail.models import Page
from django.contrib.sites.models import Site
from .models import HomePage, StandardPage, SiteSettings


class SiteSerializer(serializers.ModelSerializer):
    """Serializer voor Django Site (tenant)."""
    class Meta:
        model = Site
        fields = ['id', 'name', 'domain']


class PageSerializer(serializers.ModelSerializer):
    """Basis serializer voor Wagtail pages."""
    url = serializers.SerializerMethodField()
    site = serializers.SerializerMethodField()
    
    class Meta:
        model = Page
        fields = ['id', 'title', 'slug', 'url', 'site', 'live', 'first_published_at', 'last_published_at']
    
    def get_url(self, obj):
        """Haal de volledige URL op voor de page."""
        return obj.get_full_url() if obj.live else None
    
    def get_site(self, obj):
        """Haal site informatie op."""
        site = obj.get_site()
        if site:
            return {
                'id': site.id,
                'name': site.name,
                'domain': site.domain,
            }
        return None


class HomePageSerializer(PageSerializer):
    """Serializer voor HomePage."""
    hero_title = serializers.CharField(required=False, allow_blank=True)
    hero_subtitle = serializers.CharField(required=False, allow_blank=True)
    intro = serializers.SerializerMethodField()
    
    class Meta(PageSerializer.Meta):
        model = HomePage
        fields = PageSerializer.Meta.fields + ['hero_title', 'hero_subtitle', 'intro']
    
    def get_intro(self, obj):
        """Serialize RichTextField als HTML string."""
        return str(obj.intro) if obj.intro else ''


class StandardPageSerializer(PageSerializer):
    """Serializer voor StandardPage."""
    intro = serializers.SerializerMethodField()
    body = serializers.SerializerMethodField()
    
    class Meta(PageSerializer.Meta):
        model = StandardPage
        fields = PageSerializer.Meta.fields + ['intro', 'body']
    
    def get_intro(self, obj):
        """Serialize RichTextField als HTML string."""
        return str(obj.intro) if obj.intro else ''
    
    def get_body(self, obj):
        """Serialize RichTextField als HTML string."""
        return str(obj.body) if obj.body else ''


class SiteSettingsSerializer(serializers.ModelSerializer):
    """Serializer voor SiteSettings."""
    site = SiteSerializer(read_only=True)
    
    class Meta:
        model = SiteSettings
        fields = [
            'id', 'site', 'site_name', 'site_description',
            'contact_email', 'contact_phone', 'address', 'opening_hours'
        ]

