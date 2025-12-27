import re
from django.conf import settings
from django.contrib.auth import logout
from django.shortcuts import redirect
from django.urls import reverse


class RequireLoginMiddleware:
    """
    Middleware that requires a user to be authenticated to view any page.
    Exemptions are set in settings.REQUIRE_LOGIN_EXEMPT_URLS.
    """
    def __init__(self, get_response):
        self.get_response = get_response
        # Compile exempt URLs from settings
        exempt_urls = getattr(settings, 'REQUIRE_LOGIN_EXEMPT_URLS', [])
        self.exempt_urls = [re.compile(url) for url in exempt_urls]

    def __call__(self, request):
        # Check if user is authenticated
        if request.user.is_authenticated:
            return self.get_response(request)  # User is logged in, allow access

        # Check if the current path is exempt from login requirement
        path = request.path.lstrip('/')  # Remove leading slash for matching
        if any(m.match(path) for m in self.exempt_urls):
            return self.get_response(request)  # This URL is exempt, allow access

        # User is not authenticated and URL is not exempt, redirect to login
        login_url = reverse('account:login')
        
        # Preserve the original URL for redirect after login
        if request.method == 'GET':
            next_url = request.get_full_path()
            if next_url != login_url:  # Don't redirect to login if already on login page
                return redirect(f"{login_url}?next={next_url}")
        else:
            # For POST requests, redirect to login without preserving the path
            return redirect(login_url)
