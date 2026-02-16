from django.contrib import admin
from . models import Partidos,Equipo
# Register your models here.
@admin.register(Partidos)
class PartidosAdmin(admin.ModelAdmin):
    list_display = ("equipolocal","equipovisitante","fechahora","lugar")
    search_fields =("fechahora","equipolocal","equipovisitante","lugar")
    
    class Meta:
        verbose_name = "partido"
        verbose_name_plural = "partidos"

@admin.register(Equipo)
class EquipoAdmin(admin.ModelAdmin):
    list_display = ("nombre","logo")
    search_fields =("nombre","logo")
    
    class Meta:
        verbose_name = "Equipo"
        verbose_name_plural = "Equipos"