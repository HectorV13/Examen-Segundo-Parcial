from django.shortcuts import render, redirect
from .models import Folio 
from alumnos.models import Alumnos

def vista_folios(request):
    contexto = {
        'folios': Folio.objects.all(),
        'alumnos': Alumnos.objects.all()
    }
    return render(request, 'folio/folio.html', contexto)

def guardar_folio(request):
    if request.method == 'POST':
        v_clave_escolar = request.POST['clave_escolar']
        v_vigencia = request.POST['vigencia']
        v_alumno_id = request.POST['alumno']
        
        instancia_alumno = Alumnos.objects.get(id=v_alumno_id)
        
        Folio(
            clave_escolar=v_clave_escolar,
            vigencia=v_vigencia,
            alumno=instancia_alumno
        ).save()
        
        return redirect('/pagefolio/')

def eliminar_folio(request, id):
    Folio.objects.get(id=id).delete()
    return redirect('/pagefolio/')

def editar_folio(request, id):
    folio = Folio.objects.get(id=id)
    
    if request.method == 'POST':
        folio.clave_escolar = request.POST['clave_escolar']
        folio.vigencia = request.POST['vigencia']
        
        v_alumno_id = request.POST['alumno']
        folio.alumno = Alumnos.objects.get(id=v_alumno_id)
        
        folio.save() 
        return redirect('/pagefolio/')
    
    contexto = {
        'folios': Folio.objects.all(),
        'alumnos': Alumnos.objects.all(),
        'folio_edit': folio
    }
    return render(request, 'folio/folio.html', contexto)