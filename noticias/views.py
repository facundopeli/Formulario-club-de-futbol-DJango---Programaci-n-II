from django.shortcuts import render,HttpResponse
from . models import Partidos
# Create your views here.
def noticias(request):
    return render(request,"gestion_noticias/noticias.html")

def torneos(request):
    return render(request,"gestion_noticias/torneos.html")

def partidos(request):
    lista_partidos = Partidos.objects.all()
    fechas = list(range(1, 20))
    contexto = {
        "partidos": zip(fechas,lista_partidos)
    }
    return render(request,"gestion_noticias/partidos.html",contexto)

def noticias_inscripcion(request):
    return render(request,"gestion_noticias/noticias_inscripcion.html")

#ACA YA ESTA NORMAL
