from django.db import models

class Escuela(models.Model):
    nombre = models.CharField(max_length=100)     
    institucion = models.CharField(max_length=100) 

    def __str__(self):
        return f"{self.institucion} - {self.nombre}"