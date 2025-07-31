# directory/views/results.py
from django.shortcuts import render
import requests
from requests_oauthlib import OAuth2Session
from oauthlib.oauth2 import TokenExpiredError
from directory.services.oauth import get_oauth_token
from django.conf import settings
import logging


def results_view(request):
    response = requests.get('https://randomuser.me/api/', params={'results': 20, 'nat': 'us'})
    results = []

    if response.status_code == 200:
        data = response.json()
        for user in data.get('results', []):
            results.append({
                'id': user['login']['uuid'],
                'name': f"{user['name']['first']} {user['name']['last']}",
                'email': user['email'],
                'phone': user['phone'],
            })

    return render(request, 'directory/results.html', {'results': results})

def results_view(request):
    access_token = get_oauth_token()

    #Sample query
    payload = {
        "peoplesearch": [
            {
                "queryType": "field",
                "query": [
                    {
                        "NetID": "Arun"
                    }
                ],
                "netid": "yourNetID"  
            }
        ]
    }

    #headers = {
        #"Authorization": f"Bearer {access_token}",
       #"Content-Type": "application/json"
    #}

    oauth = OAuth2Session(settings.OAUTH_CLIENT_ID, token=access_token)
    response = oauth.post("https://gw-dev.its.yale.edu/soa-gateway/yaledir/search", json=payload) #Replace link with real Layer 7 link

    results = []
    if response.status_code == 200:
        data = response.json()
        results = data.get("results", [])

    logging.info(response)

    return render(request, "directory/results.html", {"results": results})

