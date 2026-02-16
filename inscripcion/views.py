from django.shortcuts import render,redirect
from django.http import HttpResponse
from .forms import InscripcionInfantilForm,InscripcionPreJuvenilForm,InscripcionJuvenilForm
from .validators import edad

# Create your views here.
def finFormulario(request):
    return render(request,"gestion_inscripcion/finFormulario.html")

def inscripciones(request):
    return render(request,"gestion_inscripcion/inscripcion.html")

def formularios1(request):
    PRECIO = 12500
    TIPO = "INFANTIL"

    if request.method == "POST":
        form = InscripcionInfantilForm(request.POST)
        
        
        if form.is_valid():
            fecha_nac = form.cleaned_data["fecha_nacimiento"]
            edad_usuario = edad(fecha_nac)

            if 5 <= edad_usuario <= 8:
                form.save()
                return redirect("gestion_inscripcion:finFormulario")
            else:
                form.add_error(
                    "fecha_nacimiento",
                    "La edad debe estar entre 5 y 8 años para la categoría INFANTIL."
                )
    else:   
        form = InscripcionInfantilForm()
    
    contexto ={
        'form': form,
        'precio': PRECIO,
        'tipo': TIPO,
    }
    return render(request,"gestion_inscripcion/formulario.html",contexto)


def formularios2(request):
    PRECIO = 15000
    TIPO = "PRE-JUVENIL"
    
    if request.method == "POST":
        form = InscripcionPreJuvenilForm(request.POST)

        if form.is_valid():
            fecha_nac = form.cleaned_data["fecha_nacimiento"]
            edad_usuario = edad(fecha_nac)

            if 9 <= edad_usuario <= 12:
                form.save()
                return redirect("gestion_inscripcion:finFormulario")
            else:
                form.add_error(
                    "fecha_nacimiento",
                    "La edad debe estar entre 9 y 12 años para la categoría PRE-JUVENIL."
                )

    else:
        form = InscripcionPreJuvenilForm()
    
    contexto = {
        'form': form,
        'precio': PRECIO,
        'tipo': TIPO,
    }
    return render(request, "gestion_inscripcion/formulario.html", contexto)

def formularios3(request):
    PRECIO = 18000
    TIPO = "JUVENIL"
    
    if request.method == "POST":
        form = InscripcionJuvenilForm(request.POST)
        
        if form.is_valid():
            fecha_nac = form.cleaned_data["fecha_nacimiento"]
            edad_usuario = edad(fecha_nac)

            if 13 <= edad_usuario <= 16:
                form.save()
                return redirect("gestion_inscripcion:finFormulario")
            else:
                form.add_error(
                    "fecha_nacimiento",
                    "La edad debe estar entre 13 y 16 años para la categoría JUVENIL."
                )
    else:
        form = InscripcionJuvenilForm()
    contexto ={
        'form': form,
        'precio': PRECIO,
        'tipo': TIPO,
    }
    return render(request,"gestion_inscripcion/formulario.html",contexto)
