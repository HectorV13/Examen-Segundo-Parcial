from django.db import models
from escuela.models import Escuela

class Alumnos(models.Model):
    nombre = models.CharField(max_length=100)
    grado = models.CharField(max_length=50)
    carrera = models.CharField(max_length=100)
    escuela = models.ForeignKey(Escuela, on_delete=models.CASCADE)

    def __str__(self):
        return self.nombre