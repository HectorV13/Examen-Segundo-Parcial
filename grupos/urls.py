from django.urls import path
from . import views

urlpatterns = [
    path('', views.vista_grupos, name='vista_grupos'),
    path('nuevo/', views.guardar_grupo, name='guardar_grupo'),
    path('eliminar/<int:id>/', views.eliminar_grupo, name='eliminar_grupo'),
    path('editar/<int:id>/', views.editar_grupo, name='editar_grupo'),
]