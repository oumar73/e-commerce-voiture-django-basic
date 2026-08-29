from django.shortcuts import render
from .models import Voiture,commende

# Create your views here.
def voitures_views(request):
    voitures=Voiture.objects.all()
    return render(request, 'appvoiture/models.html',{"voitures":voitures})
def detail_views(request,id):
    voiture=Voiture.objects.get(id=id)
    images=voiture.imagevoiture_set.all()
    if request.method== "POST":
        nom=request.POST['nom']
        email=request.POST['email']
        num=request.POST['numero']
        adress=request.POST['adress']
        commende.objects.create(
            nom_client=nom,
            email_client=email,
            num_client=num,
            adress_client=adress,
            voiture_commender=voiture
        )
            
        
    return render(request, 'appvoiture/detail.html',{"voiture":voiture,"images":images})
