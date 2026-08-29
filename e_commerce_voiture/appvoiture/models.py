from django.db import models

# Create your models here.
# modele voiture
class Voiture(models.Model):
    marque=models.CharField(max_length=100)
    prix=models.DecimalField(max_digits=15, decimal_places=2)
    description=models.TextField()
    date=models.DateField(auto_now_add=True)

    def __str__(self):
        return self.marque
# modele images
class ImageVoiture(models.Model):
    voiture=models.ForeignKey(Voiture, on_delete=models.CASCADE)
    image= models.ImageField(upload_to='image/')
    def __str__(self):
        return f"Image de {self.voiture.marque}"
# modele commende
class commende(models.Model):
    nom_client=models.CharField(max_length=100)
    email_client=models.EmailField()
    num_client=models.CharField(max_length=30)
    adress_client=models.CharField(max_length=200)
    date_commende=models.DateTimeField(auto_now_add=True)
    voiture_commender=models.ForeignKey(Voiture, on_delete=models.PROTECT)

    def __str__(self):
        return f"{self.nom_client} a commendé {self.voiture_commender.marque}"