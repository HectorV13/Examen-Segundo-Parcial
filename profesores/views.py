from django.shortcuts import render, redirect
from .models import Profesores

def vista_profesores(request):
    todos_los_profesores = Profesores.objects.all()
    return render(request, 'profesores/profesores.html', {'profesores': todos_los_profesores})

def guardar_profesor(request):
    if request.method == 'POST':
        v_nombre = request.POST['nombre']
        v_apellido = request.POST['apellido']
        v_sexo = request.POST['sexo']
        v_edad = request.POST['edad']
        
        Profesores(nombre=v_nombre, apellido=v_apellido, sexo=v_sexo, edad=v_edad).save()
        return redirect('/pageprofesores/')

def eliminar_profesor(request, id):
    Profesores.objects.get(id=id).delete()
    return redirect('/pageprofesores/')

def editar_profesor(request, id):
    profesor = Profesores.objects.get(id=id)
    
    if request.method == 'POST':
        profesor.nombre = request.POST['nombre']
        profesor.apellido = request.POST['apellido']
        profesor.sexo = request.POST['sexo']
        profesor.edad = request.POST['edad']
        profesor.save() 
        return redirect('/pageprofesores/')
    
    todos_los_profesores = Profesores.objects.all()
    contexto = {
        'profesores': todos_los_profesores, 
        'profesor_edit': profesor
    }
    return render(request, 'profesores/profesores.html', contexto)