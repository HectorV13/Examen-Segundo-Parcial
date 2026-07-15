from django.db import models

class Profesores(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    sexo = models.CharField(max_length=1)
    edad = models.IntegerField()

    def __str__(self):
        return f"Ing. {self.nombre} {self.apellido}"