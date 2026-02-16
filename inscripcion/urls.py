from django.urls import path
from . import views

app_name = "gestion_inscripcion"

urlpatterns = [
    path('',views.inscripciones,name="inscripcion"),
    path('formulario1/',views.formularios1,name="formulario1"),
    path('formulario2/',views.formularios2,name="formulario2"),
    path('formulario3/',views.formularios3,name="formulario3"),
    path('finFormulario/',views.finFormulario,name="finFormulario"),
]