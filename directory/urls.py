from django.urls import path
from directory.views.search import search_view
from directory.views.results import results_view

from django.urls import path
from directory.views.search import search_view
from directory.views.results import results_view
from directory.views.person import person_detail_view  # Make sure this import exists

urlpatterns = [
    path('', search_view, name='home'),  # landing page with search form
    path('results/', results_view, name='results'),  # results page showing search results
    path('person/<str:person_id>/', person_detail_view, name='person_detail'),  # person detail by id
    path('person_detail/', person_detail_view, name='person_detail_alt'),  # alternate person detail route
    path('search/', search_view, name='search'),  # explicit search route
]

