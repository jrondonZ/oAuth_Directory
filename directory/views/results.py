# directory/views/results.py
from django.shortcuts import render
import requests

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
