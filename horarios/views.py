from django.shortcuts import render, redirect
from .models import Horarios
from grupos.models import Grupos

def vista_horarios(request):
    contexto = {
        'horarios': Horarios.objects.all(),
        'grupos': Grupos.objects.all()
    }
    return render(request, 'horarios/horarios.html', contexto)

def guardar_horario(request):
    if request.method == 'POST':
        v_grupo_id = request.POST['grupo']
        v_dia = request.POST['dia']
        v_hora_inicio = request.POST['hora_inicio']
        v_hora_fin = request.POST['hora_fin']
        v_aula = request.POST.get('aula', '')
        
        instancia_grupo = Grupos.objects.get(id=v_grupo_id)
        
        nuevo_horario = Horarios(
            grupo=instancia_grupo,
            dia=v_dia,
            hora_inicio=v_hora_inicio,
            hora_fin=v_hora_fin,
            aula=v_aula
        )
        nuevo_horario.save()
        
        return redirect('/pagehorarios/')

def eliminar_horario(request, id):
    Horarios.objects.get(id=id).delete()
    return redirect('/pagehorarios/')

def editar_horario(request, id):
    horario = Horarios.objects.get(id=id)
    
    if request.method == 'POST':
        v_grupo_id = request.POST['grupo']
        horario.grupo = Grupos.objects.get(id=v_grupo_id)
        
        horario.dia = request.POST['dia']
        horario.hora_inicio = request.POST['hora_inicio']
        horario.hora_fin = request.POST['hora_fin']
        horario.aula = request.POST.get('aula', '')
        
        horario.save() 
        return redirect('/pagehorarios/')
    
    contexto = {
        'horarios': Horarios.objects.all(),
        'grupos': Grupos.objects.all(),
        'horario_edit': horario
    }
    return render(request, 'horarios/horarios.html', contexto)