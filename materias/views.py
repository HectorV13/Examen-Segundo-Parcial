from django.shortcuts import render, redirect
from .models import Materias

def vista_materias(request):
    todas_las_materias = Materias.objects.all()
    return render(request, 'materias/materias.html', {'materias': todas_las_materias})

def guardar_materia(request):
    if request.method == 'POST':
        v_nombre = request.POST['nombre']
        v_cuatrimestre = request.POST['cuatrimestre']
        Materias(nombre=v_nombre, cuatrimestre=v_cuatrimestre).save()
        return redirect('/pagematerias/')

def eliminar_materia(request, id):
    Materias.objects.get(id=id).delete()
    return redirect('/pagematerias/')

def editar_materia(request, id):
    materia = Materias.objects.get(id=id)
    
    if request.method == 'POST':
        materia.nombre = request.POST['nombre']
        materia.cuatrimestre = request.POST['cuatrimestre']
        materia.save() 
        return redirect('/pagematerias/')
    
    todas_las_materias = Materias.objects.all()
    contexto = {'materias': todas_las_materias, 'materia_edit': materia}
    return render(request, 'materias/materias.html', contexto)