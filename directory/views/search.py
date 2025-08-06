
import time
import requests
from django.shortcuts import redirect, render
from django.conf import settings
from urllib.parse import urlencode


def search_view(request):
    return render(request, 'directory/search.html')


