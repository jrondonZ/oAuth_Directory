#Displays mutliple search results
from django.shortcuts import render

def results_view(request):
    query = request.GET.get('q', ' ')  # default value for now

    # Mock search results
    results = [
        {
            'id': '1',
            'name': 'Teresa Joseph',
            'role': 'ITS Summer College Intern',
            'phone': '203-555-1234'
        },
        {
            'id': '2',
            'name': 'Josiah Rondon',
            'role': 'ITS Summer College Intern',
            'phone': '203-555-5678'
        },
       
    ]

    return render(request, 'directory/results.html', {
        'query': query,
        'results': results
    })
