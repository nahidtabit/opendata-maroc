from django.urls import path
from . import views

urlpatterns = [
    path('',                      views.accueil,         name='accueil'),
    path('datasets/',             views.liste_datasets,  name='datasets'),
    path('comparaison/',          views.comparaison,     name='comparaison'),
    path('region/<str:nom>/',     views.detail_region,   name='detail'),
]
