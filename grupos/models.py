from django.db import models
from materias.models import Materias
from profesores.models import Profesores
from alumnos.models import Alumnos

class Grupos(models.Model):
    nombre = models.CharField(max_length=50) 
    materia = models.ForeignKey(Materias, on_delete=models.CASCADE)
    profesor = models.ForeignKey(Profesores, on_delete=models.CASCADE)
    alumnos = models.ManyToManyField(Alumnos, blank=True)

    def __str__(self):
        return f"Grupo: {self.nombre} - {self.materia.nombre}"