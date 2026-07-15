"""
URL configuration for mysiteescuela project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.vista_home, name='home'),
    path('admin/', admin.site.urls),
    path('pagealumnos/', include('alumnos.urls')),
    path('pageescuela/', include('escuela.urls')),
    path('pagefolio/', include('folio.urls')),
    path('pagelibros/', include('libros.urls')),
    path('pageprofesores/', include('profesores.urls')),
    path('pagematerias/', include('materias.urls')),
    path('pagecomputadoras/', include('computadoras.urls')),
    path('pagegrupos/', include('grupos.urls')),
    path('pagehorarios/', include('horarios.urls')),
]
