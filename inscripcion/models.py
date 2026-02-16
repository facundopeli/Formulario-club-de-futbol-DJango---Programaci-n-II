from django.db import models

# Create your models here.
class FormularioEstado(models.Model):
    nombre = models.CharField(max_length=120,null=True,default="pendiente")
    class meta:
        verbose_name = "Estado"
        verbose_name_plural = "Estados"
    
    def __str__(self):
        return self.nombre

class InscripcionInfantil(models.Model):
    nombre = models.CharField(max_length=120)
    apellido = models.CharField(max_length=120)
    dni = models.CharField(max_length=20)
    fecha_nacimiento = models.DateField()
    correo = models.EmailField(max_length=100,null=True)
    telefono = models.CharField(max_length=20)
    direccion = models.CharField(max_length=100)
    precio = models.FloatField( null=True,default=12500)
    tipo = models.CharField(max_length=8, null=True,default="INFANTIL")
    estado = models.ForeignKey(FormularioEstado,on_delete=models.PROTECT,null=True,default=1,related_name="estados1")
   
    

    class Meta:
        verbose_name = "Inscripcion"
        verbose_name_plural = "Inscripciones Infantiles"

        ordering = ['fecha_nacimiento']

    def __str__(self):
        return f"|{self.nombre} {self.apellido} | Dni:{self.dni} "

class InscripcionPreJuvenil(models.Model):
    nombre = models.CharField(max_length=120)
    apellido = models.CharField(max_length=120)
    dni = models.CharField(max_length=20)
    fecha_nacimiento = models.DateField()
    correo = models.EmailField(max_length=100,null=True)
    telefono = models.CharField(max_length=20)
    direccion = models.CharField(max_length=100)
    precio = models.FloatField( null=True,default=15000)
    tipo = models.CharField(max_length=12, null=True,default="PRE-JUNIVEL")
    estado = models.ForeignKey(FormularioEstado,on_delete=models.PROTECT,null=True,default=1,related_name="estados2")

    class Meta:
        verbose_name = "Inscripcion"
        verbose_name_plural = "Inscripciones Pre-Juveniles"

        ordering = ['fecha_nacimiento']

    def __str__(self):
        return f"|{self.nombre} {self.apellido} | Dni:{self.dni} "

class InscripcionJuvenil(models.Model):
    nombre = models.CharField(max_length=120)
    apellido = models.CharField(max_length=120)
    dni = models.CharField(max_length=20)
    fecha_nacimiento = models.DateField()
    correo = models.EmailField(max_length=100,null=True)
    telefono = models.CharField(max_length=20)
    direccion = models.CharField(max_length=100)
    precio = models.FloatField( null=True,default=18000)
    tipo = models.CharField(max_length=7, null=True,default="JUVENIL")
    estado = models.ForeignKey(FormularioEstado,on_delete=models.PROTECT,null=True,default=1,related_name="estados3")

    class Meta:
        verbose_name = "Inscripcion"
        verbose_name_plural = "Inscripciones Juveniles"

        ordering = ['fecha_nacimiento']

    def __str__(self):
        return f"|{self.nombre} {self.apellido} | Dni:{self.dni} "



