from django.forms import modelform_factory, forms
from django.shortcuts import render, redirect
from simon.models import Profesor, Calificacion, Student


ProfesorForm = modelform_factory(Profesor, exclude=[])

CalificacionForm = modelform_factory(Calificacion, exclude=['estado'])

StudentForm = modelform_factory(Student, exclude=[])


def clean_nota(self):
    nota = self.cleaned_data.get('nota')
    if nota < 0 or nota > 10:
        raise forms.ValidationError("La nota debe estar obligatoriamente entre 0.00 y 10.00.")
    return nota

CalificacionForm.clean_nota = clean_nota

# Create your views here.
def inicioProfesor(request):
    busqueda = request.GET.get('buscar')

    # Buscamos primero en el modelo de PROFESORES
    if busqueda:
        # Filtramos profesores por nombre o apellido
        profesores = Profesor.objects.filter(name__icontains=busqueda) | Profesor.objects.filter(
            apellido__icontains=busqueda)
    else:
        # Traemos a TODOS los profesores
        profesores = Profesor.objects.all().prefetch_related('calificacion_set')

    return render(request, 'profesor.html', {
        'profesores': profesores
    })
def listaProfesores(request):
    # Esta función busca a todos los profesores en la base de datos
    profesores = Profesor.objects.all()
    # Y los manda a una página específica para ellos
    return render(request, 'lista_profesores.html', {'profesores': profesores})

def detalleProfesor(request, id): # Ver un Profesor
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
    profesor = Profesor.objects.get( pk=id)

    if request.method == 'POST':
        formaProfesor = ProfesorForm(request.POST, instance=profesor)
        if formaProfesor.is_valid():
            formaProfesor.save()
            return redirect(inicioProfesor)
    else:
        formaProfesor = ProfesorForm(instance=profesor)

    return render(request, 'editarprofesor.html', {'formaProfesor': formaProfesor})

def nuevoProfesor(request):
    if request.method == "POST":  # 2da fase: El usuario envía los datos
        formaProfesor = ProfesorForm(request.POST)
        if formaProfesor.is_valid():
            formaProfesor.save()
            #redirige a la lista principal de profesores
            return redirect(inicioProfesor)

    else:  # 1ra fase: El usuario entra por primera vez a ver el formulario (GET)
        formaProfesor = ProfesorForm()
        return render(request, 'nuevoProfesor.html', {'formaProfesor': formaProfesor})

def eliminarProfesor(request, id):
    profesor = Profesor.objects.get(pk=id)
    try:
        profesor.delete()
    except Exception:
        # Por si el profesor tiene materias o notas amarradas y el PROTECT frena el borrado
        pass
    return redirect('/profesor/')

def registrarNota(request):
    if request.method == "POST":
        formaCalificacion = CalificacionForm(request.POST)
        if formaCalificacion.is_valid():
            formaCalificacion.save()
            return redirect(listaCalificaciones)
    else:
        formaCalificacion = CalificacionForm()

    # Reutilizaremos un HTML limpio para renderizar el formulario
    return render(request, 'nuevaNota.html', {'formaCalificacion': formaCalificacion})


def listaCalificaciones(request):
    # Traemos todas las calificaciones registradas
    calificaciones = Calificacion.objects.all()
    return render(request, 'calificaciones.html', {'calificaciones': calificaciones})


def aprobarNota(request, id):
    calificacion = Calificacion.objects.get(pk=id)

    if calificacion.estado == 'PENDIENTE':
        if float(calificacion.nota) < 7.00:
            calificacion.estado = 'RECUPERACION'
        else:
            calificacion.estado = 'APROBADO'

        calificacion.save()

    return redirect('/calificaciones/')

def eliminarNota(request, id):
    calificacion = Calificacion.objects.get(pk=id)
    calificacion.delete()  # <--- Esto borra  de Post
    return redirect('/calificaciones/')

def nuevoEstudiante(request):
    # Capturamos lo que el usuario escribe en la barra de búsqueda
    busqueda = request.GET.get('buscar')

    if busqueda:
        # Filtramos a los estudiantes por nombre o apellido
        estudiantes = Student.objects.filter(name__icontains=busqueda) | Student.objects.filter(apellido__icontains=busqueda)
    else:
        # Si no están buscando nada, traemos a TODOS los estudiantes
        estudiantes = Student.objects.all()

    # Mandamos la variable 'estudiantes' a tu plantilla HTML
    return render(request, 'nuevo_estudiante.html', {
        'estudiantes': estudiantes
    })


def detalleEstudiante(request, id): # Ver un Profesor
    estudiante = Student.objects.get(pk=id)
    return render(request, 'detalleEstudiante.html', {'estudiante': estudiante})

def agregarEstudiante(request):
    if request.method == "POST":
        formaStudent = StudentForm(request.POST)
        if formaStudent.is_valid():
            formaStudent.save()
            return redirect('nuevo_estudiante') # Vuelves al formulario de estudiante
    else:
        formaStudent = StudentForm()
    return render(request, 'agregar_estudiante.html', {'formaStudent': formaStudent})

def editarEstudiante(request, id):
    # Buscamos al estudiante por su ID
    estudiante = Student.objects.get(pk=id)

    if request.method == 'POST':
        # Pasamos la instancia para que Django sepa que es una edición
        formaStudent = StudentForm(request.POST, instance=estudiante)
        if formaStudent.is_valid():
            formaStudent.save()
            # Redirigimos a la función nuevoEstudiante (que es tu lista de alumnos)
            return redirect('nuevo_estudiante')
    else:
        # Aquí asignamos a 'formaStudent' para que coincida con tu HTML
        formaStudent = StudentForm(instance=estudiante)

    return render(request, 'editarestudiante.html', {'formaStudent': formaStudent})