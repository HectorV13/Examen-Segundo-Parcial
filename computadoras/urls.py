from django.urls import path
from . import views

urlpatterns = [
    path('', views.vista_computadoras, name='vista_computadoras'),
    path('nuevo/', views.guardar_computadora, name='guardar_computadora'),
    path('eliminar/<int:id>/', views.eliminar_computadora, name='eliminar_computadora'),
    path('editar/<int:id>/', views.editar_computadora, name='editar_computadora'),
]