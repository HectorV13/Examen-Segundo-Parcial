from django.urls import path
from . import views

urlpatterns = [
    path('', views.vista_escuelas, name='vista_escuelas'),
    path('nuevo/', views.guardar_escuela, name='guardar_escuela'),
    path('eliminar/<int:id>/', views.eliminar_escuela, name='eliminar_escuela'),
    path('editar/<int:id>/', views.editar_escuela, name='editar_escuela'),
]