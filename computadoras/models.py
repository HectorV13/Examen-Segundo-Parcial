from django.db import models
from alumnos.models import Alumnos

class Computadoras(models.Model):
    marca = models.CharField(max_length=50)  
    modelo = models.CharField(max_length=100) 
    alumno_asignado = models.ForeignKey(Alumnos, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.marca} {self.modelo} (ID: {self.id})"