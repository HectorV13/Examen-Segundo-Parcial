from django.urls import path
from . import views

urlpatterns = [
    path('', views.vista_profesores, name='vista_profesores'),
    path('nuevo/', views.guardar_profesor, name='guardar_profesor'),
    path('eliminar/<int:id>/', views.eliminar_profesor, name='eliminar_profesor'),
    path('editar/<int:id>/', views.editar_profesor, name='editar_profesor'),
]