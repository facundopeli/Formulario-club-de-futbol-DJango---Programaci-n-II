from django.urls import path
from . import views

app_name = 'gestion_noticias'

urlpatterns = [
    path('',views.noticias,name="noticias"),
    path('noticias/torneos/',views.torneos,name="torneos"),
    path("noticias/partidos/",views.partidos,name="partidos"),
    path("noticias/inscripciones/",views.noticias_inscripcion,name="noticias_inscripcion")
]