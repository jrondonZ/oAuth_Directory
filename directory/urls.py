from django.urls import path
from directory.views.results import results_view
from directory.views.person_detail import person_detail_view
from directory.views.search import search_view  

urlpatterns = [
    path('', search_view, name='home'),  
    path('results/', results_view, name='results'),
    path('person_detail/', person_detail_view, name='person_detail'),
    path('search/', search_view, name='search'),

] [
path('', search_view, name='search'),  # landing page with search form
path('results/', results_view, name='results'),  # results page showing search results
]
