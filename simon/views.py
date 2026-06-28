from django.forms import modelform_factory, forms
from django.shortcuts import render, redirect
from simon.models import Profesor, Calificacion, Student, Representante

# ==========================================
# FORMULARIOS
# ==========================================
ProfesorForm = modelform_factory(Profesor, exclude=[])
CalificacionForm = modelform_factory(Calificacion, exclude=['estado'])
StudentForm = modelform_factory(Student, exclude=[])
RepresentanteForm = modelform_factory(Representante, exclude=[])

# Validación personalizada
def clean_nota(self):
    nota = self.cleaned_data.get('nota')
    if nota is not None and (nota < 0 or nota > 10):
        raise forms.ValidationError("La nota debe estar entre 0.00 y 10.00.")
    return nota

CalificacionForm.clean_nota = clean_nota

# ==========================================
# VISTAS DE PROFESORES
# ==========================================
def inicioProfesor(request):
    busqueda = request.GET.get('buscar')
    if busqueda:
        profesores = Profesor.objects.filter(name__icontains=busqueda) | Profesor.objects.filter(apellido__icontains=busqueda)
    else:
        profesores = Profesor.objects.all().prefetch_related('calificacion_set')
    return render(request, 'profesor.html', {'profesores': profesores})

def listaProfesores(request):
    profesores = Profesor.objects.all()
    return render(request, 'lista_profesores.html', {'profesores': profesores})

def detalleProfesor(request, id):
    profesor = Profesor.objects.get(pk=id)
    return render(request, 'detalleprofesor.html', {'profesor': profesor})

def buscarProfesor(request):
    name = request.GET.get('name', '')
    if name:
        profesores = Profesor.objects.filter(name__icontains=name)
    else:
        profesores = Profesor.objects.all()
    return render(request, 'profesor.html', {'profesores': profesores})

def editarProfesor(request, id):
    profesor = Profesor.objects.get(pk=id)
    if request.method == 'POST':
        formaProfesor = ProfesorForm(request.POST, instance=profesor)
        if formaProfesor.is_valid():
            formaProfesor.save()
            return redirect(inicioProfesor)
    else:
        formaProfesor = ProfesorForm(instance=profesor)
    return render(request, 'editarprofesor.html', {'formaProfesor': formaProfesor})

def nuevoProfesor(request):
    if request.method == "POST":
        formaProfesor = ProfesorForm(request.POST)
        if formaProfesor.is_valid():
            formaProfesor.save()
            return redirect(inicioProfesor)
    else:
        formaProfesor = ProfesorForm()
    return render(request, 'nuevoProfesor.html', {'formaProfesor': formaProfesor})

def eliminarProfesor(request, id):
    profesor = Profesor.objects.get(pk=id)
    try:
        profesor.delete()
    except Exception:
        pass
    return redirect('/profesor/')

# ==========================================
# VISTAS DE ESTUDIANTES Y REPRESENTANTES
# ==========================================
def nuevoEstudiante(request):
    busqueda = request.GET.get('buscar')
    if busqueda:
        estudiantes = Student.objects.filter(name__icontains=busqueda) | Student.objects.filter(apellido__icontains=busqueda)
    else:
        estudiantes = Student.objects.all()
    return render(request, 'nuevo_estudiante.html', {'estudiantes': estudiantes})

def detalleEstudiante(request, id):
    estudiante = Student.objects.get(pk=id)
    return render(request, 'detalleEstudiante.html', {'estudiante': estudiante})

def agregarEstudiante(request):
    if request.method == "POST":
        formaStudent = StudentForm(request.POST)
        if formaStudent.is_valid():
            formaStudent.save()
            return redirect('nuevo_estudiante')
    else:
        formaStudent = StudentForm()
    return render(request, 'agregar_estudiante.html', {'formaStudent': formaStudent})

def editarEstudiante(request, id):
    estudiante = Student.objects.get(pk=id)
    if request.method == 'POST':
        formaStudent = StudentForm(request.POST, instance=estudiante)
        if formaStudent.is_valid():
            formaStudent.save()
            return redirect('nuevo_estudiante')
    else:
        formaStudent = StudentForm(instance=estudiante)
    return render(request, 'editarestudiante.html', {'formaStudent': formaStudent})

def eliminarEstudiante(request, id):
    estudiante = Student.objects.get(pk=id)
    try:
        estudiante.delete()
    except Exception:
        pass
    return redirect('/nuevoEstudiante/')

def nuevoRepresentante(request):
    if request.method == "POST":
        formaRepresentante = RepresentanteForm(request.POST)
        if formaRepresentante.is_valid():
            formaRepresentante.save()
            return redirect('nuevo_estudiante')
    else:
        formaRepresentante = RepresentanteForm()
    return render(request, 'nuevorepresentante.html', {'formaRepresentante': formaRepresentante})

# ==========================================
# VISTAS DE CALIFICACIONES
# ==========================================
def registrarNota(request):
    if request.method == "POST":
        formaCalificacion = CalificacionForm(request.POST)
        if formaCalificacion.is_valid():
            formaCalificacion.save()
            return redirect(listaCalificaciones)
    else:
        formaCalificacion = CalificacionForm()
    return render(request, 'nuevaNota.html', {'formaCalificacion': formaCalificacion})

def listaCalificaciones(request):
    calificaciones = Calificacion.objects.all()
    return render(request, 'calificaciones.html', {'calificaciones': calificaciones})

def aprobarNota(request, id):
    calificacion = Calificacion.objects.get(pk=id)
    if calificacion.estado == 'PENDIENTE':
        calificacion.estado = 'APROBADO' if float(calificacion.nota) >= 7.00 else 'RECUPERACION'
        calificacion.save()
    return redirect('/calificaciones/')

def eliminarNota(request, id):
    calificacion = Calificacion.objects.get(pk=id)
    calificacion.delete()
    return redirect('/calificaciones/')