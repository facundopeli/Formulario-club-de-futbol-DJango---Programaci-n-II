from django.contrib import admin
from .models import InscripcionInfantil,InscripcionPreJuvenil,InscripcionJuvenil,FormularioEstado
# Register your models here.

@admin.register(FormularioEstado)
class FormularioEstadoAdmin(admin.ModelAdmin):
    list_display =("nombre",)
    search_fields = ("nombre",)

    class Meta:
        verbose_name = "estado"
        verbose_name_plural = "Estados"

@admin.register(InscripcionInfantil)
class InscripcionInfantilAdmin(admin.ModelAdmin):
    list_display = ("apellido","nombre","dni","fecha_nacimiento","estado")
    search_fields =("apellido","nombre","dni","fecha_nacimiento","estado")
    
    class Meta:
        verbose_name = "aspirante"
        verbose_name_plural = "aspirantes"

@admin.register(InscripcionPreJuvenil)
class InscripcionPreJuvenilAdmin(admin.ModelAdmin):
    list_display = ("apellido","nombre","dni","fecha_nacimiento","estado")
    search_fields =("apellido","nombre","dni","fecha_nacimiento","estado")
    
    class Meta:
        verbose_name = "aspirante"
        verbose_name_plural = "aspirantes"

@admin.register(InscripcionJuvenil)
class InscripcionJuvenilAdmin(admin.ModelAdmin):
    list_display = ("apellido","nombre","dni","fecha_nacimiento","estado")
    search_fields =("apellido","nombre","dni","fecha_nacimiento","estado")
    
    class Meta:
        verbose_name = "aspirante"
        verbose_name_plural = "aspirantes"