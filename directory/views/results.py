from django.shortcuts import render
import requests

def results_view(request):
    #Always get random users
    response = requests.get(
        'https://randomuser.me/api/',
        params={'results': 20, 'nat': 'us'}
    )
    results = []
    if response.status_code == 200:
        data = response.json()
        users = data.get('results', [])
        for user in users:
            results.append({
                'id': user['login']['uuid'],
                'name': f"{user['name']['first']} {user['name']['last']}",
                'email': user['email'],
                'phone': user['phone'],
            })
    return render(request, 'directory/results.html', {'results': results})

    # Mock search results
    #results = [
        #{
            #'id': '1',
            #'name': 'Teresa Joseph',
            #'role': 'ITS Summer College Intern',
            #'phone': '203-555-1234'
       # },
       # {
        #    'id': '2',
            #'name': 'Josiah Rondon',
            #'role': 'ITS Summer College Intern',
            #'phone': '203-555-5678'
        #},
       
    #]
