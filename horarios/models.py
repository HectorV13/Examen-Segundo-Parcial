from django.db import models
from grupos.models import Grupos

class Horarios(models.Model):
    DIAS_DE_LA_SEMANA = [
        ('Lunes', 'Lunes'),
        ('Martes', 'Martes'),
        ('Miércoles', 'Miércoles'),
        ('Jueves', 'Jueves'),
        ('Viernes', 'Viernes'),
        ('Sábado', 'Sábado'),
    ]
    grupo = models.ForeignKey(Grupos, on_delete=models.CASCADE)
    dia = models.CharField(max_length=15, choices=DIAS_DE_LA_SEMANA)
    hora_inicio = models.TimeField() 
    hora_fin = models.TimeField()    
    aula = models.CharField(max_length=50, blank=True, null=True)
    def __str__(self):
        return f"{self.grupo.nombre} - {self.dia} ({self.hora_inicio} a {self.hora_fin})"