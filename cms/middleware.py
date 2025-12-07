"""
Multi-tenant middleware voor tenant detection via subdomain/domain
"""
from django.contrib.sites.models import Site
from django.http import Http404


class TenantMiddleware:
    """
    Middleware voor tenant detection via subdomain/domain
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Detect tenant via subdomain/domain
        hostname = request.get_host().split(':')[0]
        
        # Check subdomain (e.g., kindercafe-lemoise.yotlocal.nl)
        if '.' in hostname:
            parts = hostname.split('.')
            if len(parts) > 2:
                subdomain = parts[0]
                try:
                    site = Site.objects.get(domain__contains=subdomain)
                    request.site = site
                except Site.DoesNotExist:
                    pass
        
        # Check custom domain
        if not hasattr(request, 'site'):
            try:
                site = Site.objects.get(domain=hostname)
                request.site = site
            except Site.DoesNotExist:
                # Fallback: use default site
                try:
                    request.site = Site.objects.get_current()
                except Site.DoesNotExist:
                    # Create default site if it doesn't exist
                    request.site = Site.objects.get(pk=1)
        
        response = self.get_response(request)
        return response

