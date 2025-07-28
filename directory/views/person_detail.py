#Displays individual record
from django.shortcuts import render

from django.shortcuts import render
from django.conf import settings

def person_detail_view(request, person_id):
    # Fetch data from Random User API using the person_id as seed
    api_url = f"https://randomuser.me/api/?seed={person_id}&results=1"
    
    try:
        response = requests.get(api_url)
        response.raise_for_status()  # Raises an HTTPError for bad responses
        data = response.json()
        
        # Extract the first (and only) result
        user_data = data['results'][0]
        
        # Map the API data to your person structure
        person = {
            'id': person_id,
            'name': f"{user_data['name']['first']} {user_data['name']['last']}",
            'role': 'Staff Member',  # Default role since API doesn't provide this
            'phone': user_data['phone'],
            'email': user_data['email'],
            'office': '25 Science Park',  # Default office
        }
        
    except requests.RequestException as e:
        # Fallback data if API fails
        person = {
            'id': person_id,
            'name': 'Unknown User',
            'role': 'Unknown Role',
            'phone': 'N/A',
            'email': 'N/A',
            'office': 'Unknown Office',
        }
    
    return render(request, 'directory/person_detail.html', {
        'person': person
    })