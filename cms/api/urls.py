"""
REST API URLs voor Astro frontend.
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SiteViewSet, PageViewSet, SiteSettingsViewSet

router = DefaultRouter()
router.register(r'sites', SiteViewSet, basename='site')
router.register(r'pages', PageViewSet, basename='page')
router.register(r'settings', SiteSettingsViewSet, basename='settings')

urlpatterns = [
    path('', include(router.urls)),
]

