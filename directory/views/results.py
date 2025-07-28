#Displays mutliple search results
from django.shortcuts import render

def results_view(request):
    query = request.GET.get('q', '').strip()  # get the search query parameter, default to empty string
    results = []
    
    if query:
        # Fetch 20 random users from the API (you can change 'results' param)
        response = requests.get('https://randomuser.me/api/', params={'results': 20, 'nat': 'us'})
        if response.status_code == 200:
            data = response.json()
            users = data.get('results', [])

            # Filter users whose full name contains the query (case-insensitive)
            for user in users:
                full_name = f"{user['name']['first']} {user['name']['last']}"
                if query.lower() in full_name.lower():
                    results.append({
                        'id': user['login']['uuid'],  # unique id
                        'name': full_name,
                        'role': 'Random User',  # API doesn't provide role, you can customize
                        'phone': user['phone'],
                    })
    #query = request.GET.get('q', ' ')  # default value for now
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

