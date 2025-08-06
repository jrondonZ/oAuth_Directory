# directory/views/results.py
from django.shortcuts import render
import requests
from directory.services.oauth import get_oauth_token
from requests_oauthlib import OAuth2Session
from django.conf import settings
import json


#---------------------------------------------------------------------------------------------------------------------------

def results_view(request):
    query = request.GET.get("q", "").strip()
    results = []

    if query:
        #Get OAuth token via oauth.py
        token = get_oauth_token()
        access_token = token["access_token"]

        headers = {
            "Authorization": f"Bearer {access_token}",
            "Content-Type": "application/json"
        }


        payload = {
            "peoplesearch": [
                {
                    "queryType": "auto",
                    "query": [{"pattern": query}],
                    "netid": "tj435"
                }
            ]
        }

        url = "https://gw-dev.its.yale.edu/soa-gateway/yaledir/search/v2"

        try:
            oauth = OAuth2Session(settings.OAUTH_CLIENT_ID, token=token)
            response = requests.post(url, headers = headers, json = payload)
            if response.status_code == 200:
                data = response.json()
                records = data.get("Records", {}).get("Record", [])[:20]

                for person in records:
                    results.append({
                        "name": person.get("DisplayName"),
                        "title": person.get("DirectoryTitle"),
                        "school": person.get("PrimarySchoolName"),
                        "organization": person.get("PrimaryOrganizationName"),
                        "phone": person.get("PhoneNumber"),
                        "upi": person.get("UPI"),
                    })
            else:
                print("API error:", response.status_code, response.text)
        except Exception as e:
            print("OAuth request failed:", e)

    return render(request, "directory/results.html", {"results": results, "query": query})