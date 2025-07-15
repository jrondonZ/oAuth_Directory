from django.urls import path
from directory.views.results import results_view

urlpatterns = [
    path('', results_view, name='home'),   
    path('results/', results_view, name='results'),
]
