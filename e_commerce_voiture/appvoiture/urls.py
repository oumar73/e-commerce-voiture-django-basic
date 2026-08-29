from django.contrib import admin
from django.urls import path
from . import views
urlpatterns = [
    path("",views.voitures_views,name="models"),
    path("/detail/<int:id>",views.detail_views,name="detail")
]