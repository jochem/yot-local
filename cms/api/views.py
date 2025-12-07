"""
REST API views voor Astro frontend.

Gebruikt Django Sites framework voor multi-tenant filtering.
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.contrib.sites.models import Site
from wagtail.models import Page
from ..models import HomePage, StandardPage, SiteSettings
from ..serializers import (
    SiteSerializer,
    PageSerializer,
    HomePageSerializer,
    StandardPageSerializer,
    SiteSettingsSerializer,
)


class SiteViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet voor Django Sites (tenants).
    """
    queryset = Site.objects.all()
    serializer_class = SiteSerializer


class PageViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet voor Wagtail pages.
    
    Filtert automatisch op site (tenant) via query parameter.
    """
    queryset = Page.objects.live().public()
    serializer_class = PageSerializer
    
    def get_queryset(self):
        """Filter pages op site (tenant)."""
        queryset = super().get_queryset()
        
        # Filter op site via query parameter
        site_id = self.request.query_params.get('site_id', None)
        site_domain = self.request.query_params.get('site', None)
        
        if site_id:
            try:
                site = Site.objects.get(pk=site_id)
                queryset = queryset.in_site(site)
            except Site.DoesNotExist:
                queryset = queryset.none()
        elif site_domain:
            try:
                site = Site.objects.get(domain=site_domain)
                queryset = queryset.in_site(site)
            except Site.DoesNotExist:
                queryset = queryset.none()
        
        return queryset
    
    @action(detail=False, methods=['get'])
    def by_slug(self, request):
        """
        Haal een specifieke page op via slug.
        
        Query parameters:
        - site_id: ID van de site (tenant)
        - site: Domain van de site (tenant)
        - slug: Slug van de page
        """
        slug = request.query_params.get('slug', None)
        site_id = request.query_params.get('site_id', None)
        site_domain = request.query_params.get('site', None)
        
        if not slug:
            return Response(
                {'error': 'slug parameter is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        queryset = self.get_queryset()
        
        # Filter op site
        if site_id:
            try:
                site = Site.objects.get(pk=site_id)
                queryset = queryset.in_site(site)
            except Site.DoesNotExist:
                return Response(
                    {'error': 'Site not found'},
                    status=status.HTTP_404_NOT_FOUND
                )
        elif site_domain:
            try:
                site = Site.objects.get(domain=site_domain)
                queryset = queryset.in_site(site)
            except Site.DoesNotExist:
                return Response(
                    {'error': 'Site not found'},
                    status=status.HTTP_404_NOT_FOUND
                )
        
        # Filter op slug
        try:
            page = queryset.get(slug=slug)
            
            # Gebruik specifieke serializer voor page type
            if isinstance(page, HomePage):
                serializer = HomePageSerializer(page)
            elif isinstance(page, StandardPage):
                serializer = StandardPageSerializer(page)
            else:
                serializer = PageSerializer(page)
            
            return Response(serializer.data)
        except Page.DoesNotExist:
            return Response(
                {'error': 'Page not found'},
                status=status.HTTP_404_NOT_FOUND
            )


class SiteSettingsViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet voor SiteSettings.
    
    Filtert automatisch op site (tenant).
    """
    queryset = SiteSettings.objects.all()
    serializer_class = SiteSettingsSerializer
    
    def get_queryset(self):
        """Filter settings op site (tenant)."""
        queryset = super().get_queryset()
        
        site_id = self.request.query_params.get('site_id', None)
        site_domain = self.request.query_params.get('site', None)
        
        if site_id:
            queryset = queryset.filter(site_id=site_id)
        elif site_domain:
            try:
                site = Site.objects.get(domain=site_domain)
                queryset = queryset.filter(site=site)
            except Site.DoesNotExist:
                queryset = queryset.none()
        
        return queryset

