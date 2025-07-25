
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
<<<<<<< HEAD
    if request.method == 'POST':
        #token = get_valid_token()
        #query = request.POST.get('query')
        query = request.POST.get('query', '').strip()
        results = []
        if query:
            #Call Random User API to get 20 users
            response = requests.get('https://randomuser.me/api/', params={'results': 20, 'nat': 'us'})
            if response.status_code == 200:
                data = response.json()
                users = data.get('results', [])

                #Filter users by name matching query
                for user in users:
                    full_name = f"{user['name']['first']} {user['name']['last']}"
                    if query.lower() in full_name.lower():
                        results.append({
                            'id': user['login']['uuid'],
                            'name': full_name,
                            'email': user['email'],
                            'phone': user['phone'],
                            'location': f"{user['location']['city']}, {user['location']['state']}"
                        })

        return render(request, 'directory/results.html', {
            'results': results,
            'query': query,
        })

    # For non-GET requests, just show the empty search page
    return render(request, 'directory/home.html')
        
        #(replace with API call later)
       #mock_results = [
            #{'id': '1', 'name': 'Alice Johnson'},
            #{'id': '2', 'name': 'Bob Smith'},
            #{'id': '3', 'name': 'Charlie Lee'},
        #]
       # filtered = [r for r in mock_results if query.lower() in r['name'].lower()]
        #return render(request, 'directory/search_results.html', {'results': filtered})

    #return render(request, 'directory/home.html')


def profile_view(request, profile_id):
    token = get_valid_token()

    # Mocked individual profile data
    mock_profiles = {
        '1': {'name': 'Alice Johnson', 'email': 'alice@yale.edu', 'phone': '203-555-1234'},
        '2': {'name': 'Bob Smith', 'email': 'bob@yale.edu', 'phone': '203-555-5678'},
        '3': {'name': 'Charlie Lee', 'email': 'charlie@yale.edu', 'phone': '203-555-9876'},
    }

    profile = mock_profiles.get(profile_id, {'name': 'Unknown'})
    return render(request, 'directory/profile.html', {'profile': profile})
=======
>>>>>>> add-randomuser-api

    return render(request, 'directory/search.html')
        


