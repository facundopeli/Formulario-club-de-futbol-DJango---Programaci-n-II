from django.db import models

class Equipo(models.Model):
    nombre = models.CharField(max_length=100)
    logo = models.ImageField(upload_to='logos/',null=True)

    def __str__(self):
        return self.nombre

class Partidos(models.Model):
    fecha = models.IntegerField(default=1)
    fechahora = models.DateTimeField()
    equipolocal = models.ForeignKey(Equipo,on_delete=models.CASCADE,related_name="local")
    equipovisitante = models.ForeignKey(Equipo,on_delete=models.CASCADE,related_name="visitante")
    lugar = models.CharField(max_length=100)

    class Meta:
        verbose_name = "Partido"
        verbose_name_plural = "Partidos"

        ordering = ['fechahora']

    def __str__(self):
        return f"Equipo Local: {self.equipolocal} vs Equipo Visitante{self.equipovisitante} | Fecha: {self.fechahora} | Lugar: {self.lugar} "