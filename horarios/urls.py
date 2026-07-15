from django.urls import path
from . import views

urlpatterns = [
    path('', views.vista_horarios, name='vista_horarios'),
    path('nuevo/', views.guardar_horario, name='guardar_horario'),
    path('eliminar/<int:id>/', views.eliminar_horario, name='eliminar_horario'),
    path('editar/<int:id>/', views.editar_horario, name='editar_horario'),
]