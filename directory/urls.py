from django.urls import path
from directory.views.search import search_view
from directory.views.results import results_view

urlpatterns = [
    path('', search_view, name='search'),  # landing page with search form
    path('results/', results_view, name='results'),  # results page showing search results
]