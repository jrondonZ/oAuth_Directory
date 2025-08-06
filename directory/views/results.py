# directory/views/results.py
from django.shortcuts import render
import requests
from directory.services.oauth import get_oauth_token, create_oauth_session
from requests_oauthlib import OAuth2Session
from django.conf import settings
from oauthlib.oauth2 import TokenExpiredError

import json


#---------------------------------------------------------------------------------------------------------------------------

def results_view(request):
    query = request.GET.get("q", "").strip()
    results = []

    if query:
        headers = {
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

        # Get OAuth session
        oauth = create_oauth_session()

        try:
            response = oauth.post(url, headers=headers, json=payload)
        except TokenExpiredError:
            print("Token expired. Refreshing token and retrying...")
            oauth = create_oauth_session()  # Get new token/session
            response = oauth.post(url, headers=headers, json=payload)
        except Exception as e:
            print("OAuth request failed:", e)
            response = None

        try:
            response = oauth.post(url, headers = headers, json = payload)
            if response.status_code == 200:
                 data = response.json()
                 raw_records = data.get("Records", {}).get("Record", [])

                 if isinstance(raw_records, dict):
                    raw_records = [raw_records]

                 records = raw_records[:30]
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