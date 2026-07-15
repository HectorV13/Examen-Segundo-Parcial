from django.shortcuts import render, redirect
from .models import Alumnos
from escuela.models import Escuela

def vista_alumnos(request):
    contexto = {
        'alumnos': Alumnos.objects.all(),
        'escuelas': Escuela.objects.all()
    }
    return render(request, 'alumnos/alumnos.html', contexto)

def guardar_alumno(request):
    if request.method == 'POST':
        v_nombre = request.POST['nombre']
        v_grado = request.POST['grado']
        v_carrera = request.POST['carrera']
        v_escuela_id = request.POST['escuela']
        
        instancia_escuela = Escuela.objects.get(id=v_escuela_id)
        
        Alumnos(
            nombre=v_nombre,
            grado=v_grado,
            carrera=v_carrera,
            escuela=instancia_escuela
        ).save()
        
        return redirect('/pagealumnos/')

def eliminar_alumno(request, id):
    Alumnos.objects.get(id=id).delete()
    return redirect('/pagealumnos/')

def editar_alumno(request, id):
    alumno = Alumnos.objects.get(id=id)
    
    if request.method == 'POST':
        alumno.nombre = request.POST['nombre']
        alumno.grado = request.POST['grado']
        alumno.carrera = request.POST['carrera']
        
        v_escuela_id = request.POST['escuela']
        alumno.escuela = Escuela.objects.get(id=v_escuela_id)
        
        alumno.save() 
        return redirect('/pagealumnos/')
    
    contexto = {
        'alumnos': Alumnos.objects.all(),
        'escuelas': Escuela.objects.all(),
        'alumno_edit': alumno
    }
    return render(request, 'alumnos/alumnos.html', contexto)