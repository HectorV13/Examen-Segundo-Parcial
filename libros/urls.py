from django.urls import path
from . import views

urlpatterns = [
    path('', views.vista_libros, name='vista_libros'),
    path('nuevo/', views.guardar_libro, name='guardar_libro'),
    path('eliminar/<int:id>/', views.eliminar_libro, name='eliminar_libro'),
    path('editar/<int:id>/', views.editar_libro, name='editar_libro'),
]