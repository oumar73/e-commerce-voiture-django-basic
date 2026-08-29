from django.http import HttpResponse
from django.shortcuts import render
 
def home_views(request):
    # return HttpResponse("homme")
    return render(request, 'accueil.html')