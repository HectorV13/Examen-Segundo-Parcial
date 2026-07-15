from django.shortcuts import render, redirect
from .models import Grupos
from materias.models import Materias
from profesores.models import Profesores
from alumnos.models import Alumnos

def vista_grupos(request):
    contexto = {
        'grupos': Grupos.objects.all(),
        'materias': Materias.objects.all(),
        'profesores': Profesores.objects.all(),
        'alumnos': Alumnos.objects.all()
    }
    return render(request, 'grupos/grupos.html', contexto)

def guardar_grupo(request):
    if request.method == 'POST':
        v_nombre = request.POST['nombre']
        v_materia = Materias.objects.get(id=request.POST['materia'])
        v_profesor = Profesores.objects.get(id=request.POST['profesor'])
        
        nuevo_grupo = Grupos(
            nombre=v_nombre,
            materia=v_materia,
            profesor=v_profesor
        )
        nuevo_grupo.save()
        
        lista_alumnos = request.POST.getlist('alumnos')
        if lista_alumnos:
            nuevo_grupo.alumnos.set(lista_alumnos)
            
        return redirect('/pagegrupos/')

def eliminar_grupo(request, id):
    Grupos.objects.get(id=id).delete()
    return redirect('/pagegrupos/')

def editar_grupo(request, id):
    grupo = Grupos.objects.get(id=id)
    
    if request.method == 'POST':
        grupo.nombre = request.POST['nombre']
        grupo.materia = Materias.objects.get(id=request.POST['materia'])
        grupo.profesor = Profesores.objects.get(id=request.POST['profesor'])
        grupo.save()
        
        lista_alumnos = request.POST.getlist('alumnos')
        grupo.alumnos.set(lista_alumnos)
        
        return redirect('/pagegrupos/')
    
    contexto = {
        'grupos': Grupos.objects.all(),
        'materias': Materias.objects.all(),
        'profesores': Profesores.objects.all(),
        'alumnos': Alumnos.objects.all(),
        'grupo_edit': grupo
    }
    return render(request, 'grupos/grupos.html', contexto)