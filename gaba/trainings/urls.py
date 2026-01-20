from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.accueil, name='accueil'),
    path('formations/', views.liste_formations, name='liste_formations'),
    path('formations/<int:id>/', views.detail_formation, name='formation_detail'),
    path('suivre/<int:formation_id>/', views.suivre_formation, name='suivre_formation'),
    path("payer/<int:formation_id>/", views.paiement_page, name="paiement_page"),
    path('paiement/callback/', views.paiement_callback, name='paiement_callback'),
    path('evenements/', views.liste_evenements, name='liste_evenements'),
    path('evenements/<int:pk>/', views.detail_evenement, name='detail_evenement'),
    path("a_propos/", views.a_propos, name="about"),
]
