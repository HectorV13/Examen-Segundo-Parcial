from django.db import models
from alumnos.models import Alumnos

class Folio(models.Model):
    clave_escolar = models.CharField(max_length=50, unique=True)
    vigencia = models.CharField(max_length=50)
    alumno = models.OneToOneField(Alumnos, on_delete=models.CASCADE)

    def __str__(self):
        return f"Carnet: {self.clave_escolar} ({self.alumno.nombre})"