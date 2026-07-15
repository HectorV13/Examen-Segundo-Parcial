from django.shortcuts import render, redirect
from .models import Computadoras
from alumnos.models import Alumnos

def vista_computadoras(request):
    contexto = {
        'computadoras': Computadoras.objects.all(),
        'alumnos': Alumnos.objects.all()
    }
    return render(request, 'computadoras/computadoras.html', contexto)

def guardar_computadora(request):
    if request.method == 'POST':
        v_marca = request.POST['marca']
        v_modelo = request.POST['modelo']
        v_alumno_id = request.POST.get('alumno_asignado')
        
        instancia_alumno = None
        if v_alumno_id:
            instancia_alumno = Alumnos.objects.get(id=v_alumno_id)
            
        Computadoras(
            marca=v_marca,
            modelo=v_modelo,
            alumno_asignado=instancia_alumno
        ).save()
        
        return redirect('/pagecomputadoras/')

def eliminar_computadora(request, id):
    Computadoras.objects.get(id=id).delete()
    return redirect('/pagecomputadoras/')

def editar_computadora(request, id):
    computadora = Computadoras.objects.get(id=id)
    
    if request.method == 'POST':
        computadora.marca = request.POST['marca']
        computadora.modelo = request.POST['modelo']
        
        v_alumno_id = request.POST.get('alumno_asignado')
        if v_alumno_id:
            computadora.alumno_asignado = Alumnos.objects.get(id=v_alumno_id)
        else:
            computadora.alumno_asignado = None
            
        computadora.save() 
        return redirect('/pagecomputadoras/')
    
    contexto = {
        'computadoras': Computadoras.objects.all(),
        'alumnos': Alumnos.objects.all(),
        'computadora_edit': computadora
    }
    return render(request, 'computadoras/computadoras.html', contexto)