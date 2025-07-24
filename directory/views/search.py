
import time
import requests
from django.shortcuts import redirect, render
from django.conf import settings
from urllib.parse import urlencode

OAUTH_SESSION = {}



def oauth_login(request):
    """Start OAuth login by redirecting to Entra/Layer7 auth URL."""
    params = {
        'client_id': settings.OAUTH_CLIENT_ID,
        'response_type': 'code',
        'redirect_uri': settings.OAUTH_REDIRECT_URI,
        'scope': settings.OAUTH_SCOPE,
    }
    auth_url = f"{settings.OAUTH_AUTHORIZE_URL}?{urlencode(params)}"
    return redirect(auth_url)


def oauth_callback(request):
    """Handle OAuth redirect and exchange code for token."""
    code = request.GET.get('code')
    if not code:
        return render(request, 'directory/home.html', {'error': 'Missing auth code'})

    # Simulate token exchange response
    OAUTH_SESSION['access_token'] = 'mock-access-token'
    OAUTH_SESSION['refresh_token'] = 'mock-refresh-token'
    OAUTH_SESSION['expires_at'] = time.time() + 300  # 5 minutes from now

    return redirect('/search/')


def get_valid_token():
    """Simulate token refresh logic."""
    if time.time() >= OAUTH_SESSION.get('expires_at', 0):
        # Simulate refreshing the token
        OAUTH_SESSION['access_token'] = 'new-mock-access-token'
        OAUTH_SESSION['expires_at'] = time.time() + 300
    return OAUTH_SESSION['access_token']

# ------------------ Directory Views ------------------

def search_view(request):

    return render(request, 'directory/search.html')
        


