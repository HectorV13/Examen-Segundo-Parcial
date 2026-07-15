from django.urls import path
from . import views

urlpatterns = [
    path('', views.vista_materias, name='vista_materias'),
    path('nuevo/', views.guardar_materia, name='guardar_materia'),
    path('eliminar/<int:id>/', views.eliminar_materia, name='eliminar_materia'),
    path('editar/<int:id>/', views.editar_materia, name='editar_materia'),
]