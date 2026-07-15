from django.db import models
from alumnos.models import Alumnos

class Libros(models.Model):
    nombre = models.CharField(max_length=150)
    grado = models.CharField(max_length=50)
    stock = models.IntegerField()
    alumno = models.ForeignKey(Alumnos, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return self.nombre