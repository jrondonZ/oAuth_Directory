from django.urls import path
from directory.views.search import search_view
from directory.views.results import results_view

urlpatterns = [
<<<<<<< HEAD
    path('', search_view, name='home'),  
    path('results/', results_view, name='results'),
    path('person/<str:person_id>/', person_detail_view, name='person_detail'),

]
=======
    path('', search_view, name='search'),  # landing page with search form
    path('results/', results_view, name='results'),  # results page showing search results
]
>>>>>>> add-randomuser-api
