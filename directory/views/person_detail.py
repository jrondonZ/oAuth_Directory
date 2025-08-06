#Displays individual record
from django.shortcuts import render
from django.conf import settings
from directory.services.oauth import create_oauth_session
from requests_oauthlib import OAuth2Session
from django.conf import settings

import requests


def person_detail_view(request, person_id):
    url = "https://gw-dev.its.yale.edu/soa-gateway/yaledir/search/v2"
    headers = {
        "Content-Type": "application/json"
    }
    body = {
        "peoplesearch": [
            {
                "queryType": "field",
                "query": [
                    { "upi": person_id }
                ],
                "netid": ""
            }
        ]
    }

    person = {}

    oauth = create_oauth_session()
    response = oauth.post(url, headers=headers, json=body)

  

    if response.status_code == 200:
        data = response.json()
        #results = data.get("results", [])
        raw_records = data.get("Records", {}).get("Record", [])

        if isinstance(raw_records, dict):
            records = [raw_records]
        else:
            records = raw_records or []

        if records:
            person = records[0]
            person = {
                "name": person.get("DisplayName"),
                "title": person.get("DirectoryTitle"),
                "organization": person.get("PrimaryOrganizationName"),
                "NetId": person.get("NetID"),
                "upi": person.get("UPI"),
                
            }
        else:
            person = {"netid": person_id, "name": "Not Found"}

    return render(request, "directory/person_detail.html", {"person": person})