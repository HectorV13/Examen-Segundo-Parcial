from django.urls import path
from . import views

urlpatterns = [
    path('', views.vista_folios, name='vista_folios'),
    path('nuevo/', views.guardar_folio, name='guardar_folio'),
    path('eliminar/<int:id>/', views.eliminar_folio, name='eliminar_folio'),
    path('editar/<int:id>/', views.editar_folio, name='editar_folio'),
]