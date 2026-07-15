from django.db import models

class Materias(models.Model):
    nombre = models.CharField(max_length=150)
    cuatrimestre = models.CharField(max_length=50)  

    def __str__(self):
        return f"{self.nombre} ({self.cuatrimestre})"