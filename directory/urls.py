# directory/urls.py
from django.urls import path
from directory.views.search import search_view
from directory.views.results import results_view
from directory.views.person_detail import person_detail_view


urlpatterns = [
    path('', search_view, name='search'),
    path('results/', results_view, name='results'),
    path('person/<str:person_id>/', person_detail_view, name='person_detail'),
]

