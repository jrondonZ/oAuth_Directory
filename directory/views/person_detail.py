#Displays individual record
from django.shortcuts import render

def person_detail_view(request, person_id):
    
    people = {
        '1': {
            'id': '1',
            'name': 'Teresa Joseph',
            'role': 'ITS Summer College Intern',
            'phone': '203-555-1234',
            'email': 't.joseph@yale.edu',
            'office': '25 Science Park',
        },
        '2': {
            'id': '2',
            'name': 'Josiah Rondon',
            'role': 'ITS Summer College Intern',
            'phone': '203-555-5678',
            'email': 'josiah.rondon@yale.edu',
            'office': '25 Science Park',
        },
    }

    person = people.get(person_id)

    return render(request, 'directory/person_detail.html', {
        'person': person
    })
