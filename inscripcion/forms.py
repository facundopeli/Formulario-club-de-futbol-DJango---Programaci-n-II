from django import forms
from .models import InscripcionInfantil,InscripcionPreJuvenil,InscripcionJuvenil

class InscripcionInfantilForm(forms.ModelForm):
    class Meta: 
        model = InscripcionInfantil
        fields = [
            'nombre',
            'apellido',
            'dni',  
            'fecha_nacimiento',
            'correo',
            'telefono',
            'direccion',         
        ] 

class InscripcionPreJuvenilForm(forms.ModelForm):
    class Meta: 
        model = InscripcionPreJuvenil
        fields = [
            'nombre',
            'apellido',
            'dni',  
            'fecha_nacimiento',
            'correo',
            'telefono',
            'direccion',         
        ] 
        
class InscripcionJuvenilForm(forms.ModelForm):
    class Meta: 
        model = InscripcionJuvenil
        fields = [
            'nombre',
            'apellido',
            'dni',  
            'fecha_nacimiento',
            'correo',
            'telefono',
            'direccion',         
        ] 