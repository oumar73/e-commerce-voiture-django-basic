from django.contrib import admin
from .models import Voiture, ImageVoiture, commende
# Register your models here.
admin.site.register(Voiture)
admin.site.register(ImageVoiture)
admin.site.register(commende)