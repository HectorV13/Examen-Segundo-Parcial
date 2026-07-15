from django.shortcuts import render, redirect
from .models import Libros
from alumnos.models import Alumnos

def vista_libros(request):
    contexto = {
        'libros': Libros.objects.all(),
        'alumnos': Alumnos.objects.all()
    }
    return render(request, 'libros/libros.html', contexto)

def guardar_libro(request):
    if request.method == 'POST':
        v_nombre = request.POST['nombre']
        v_grado = request.POST['grado']
        v_stock = request.POST['stock']
        v_alumno_id = request.POST.get('alumno')
        
        instancia_alumno = None
        if v_alumno_id:
            instancia_alumno = Alumnos.objects.get(id=v_alumno_id)
            
        nuevo_libro = Libros(
            nombre=v_nombre,
            grado=v_grado,
            stock=v_stock,
            alumno=instancia_alumno
        )
        nuevo_libro.save()
        
        return redirect('/pagelibros/')

def eliminar_libro(request, id):
    libro = Libros.objects.get(id=id)
    libro.delete()
    return redirect('/pagelibros/')

def editar_libro(request, id):
    libro = Libros.objects.get(id=id)
    
    if request.method == 'POST':
        libro.nombre = request.POST['nombre']
        libro.grado = request.POST['grado']
        libro.stock = request.POST['stock']
        
        v_alumno_id = request.POST.get('alumno')
        if v_alumno_id:
            libro.alumno = Alumnos.objects.get(id=v_alumno_id)
        else:
            libro.alumno = None
            
        libro.save() 
        return redirect('/pagelibros/')
    
    contexto = {
        'libros': Libros.objects.all(),
        'alumnos': Alumnos.objects.all(),
        'libro_edit': libro
    }
    return render(request, 'libros/libros.html', contexto)