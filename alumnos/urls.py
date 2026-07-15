from django.urls import path
from . import views

urlpatterns = [
    path('', views.vista_alumnos, name='vista_alumnos'),
    path('nuevo/', views.guardar_alumno, name='guardar_alumno'),
    path('eliminar/<int:id>/', views.eliminar_alumno, name='eliminar_alumno'),
    path('editar/<int:id>/', views.editar_alumno, name='editar_alumno'),
]