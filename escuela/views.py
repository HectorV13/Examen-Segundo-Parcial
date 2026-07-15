from django.shortcuts import render, redirect
from .models import Escuela

def vista_escuelas(request):
    todas_las_escuelas = Escuela.objects.all()
    return render(request, 'escuela/escuela.html', {'escuelas': todas_las_escuelas})

def guardar_escuela(request):
    if request.method == 'POST':
        v_nombre = request.POST['nombre']
        v_institucion = request.POST['institucion']
        
        Escuela(
            nombre=v_nombre,
            institucion=v_institucion
        ).save()
        
        return redirect('/pageescuela/')

def eliminar_escuela(request, id):
    Escuela.objects.get(id=id).delete()
    return redirect('/pageescuela/')

def editar_escuela(request, id):
    escuela = Escuela.objects.get(id=id)
    
    if request.method == 'POST':
        escuela.nombre = request.POST['nombre']
        escuela.institucion = request.POST['institucion']
        escuela.save() 
        return redirect('/pageescuela/')
    
    todas_las_escuelas = Escuela.objects.all()
    contexto = {
        'escuelas': todas_las_escuelas,
        'escuela_edit': escuela
    }
    return render(request, 'escuela/escuela.html', contexto)