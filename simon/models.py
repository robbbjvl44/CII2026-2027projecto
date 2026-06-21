from django.db import models

# Create your models here.
class Profesor(models.Model):
    id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=30)
    apellido= models.CharField(max_length=30)
    mail= models.EmailField()

    def __str__(self):
        return f'Docente:{self.name}{self.apellido}'

class Curso(models.Model):
    id = models.IntegerField(primary_key=True)
    name= models.CharField(max_length=30)
    paralelo= models.CharField(max_length=30)
    teacher= models.ForeignKey(Profesor,on_delete=models.CASCADE)

    def __str__(self):
        return f'Aula:{self.name}{self.paralelo}'

class Student(models.Model):
    id = models.IntegerField(primary_key=True)
    name= models.CharField(max_length=30)
    apellido= models.CharField(max_length=30)
    edad= models.IntegerField()
    numrepresent= models.IntegerField()
    curso= models.ForeignKey(Curso,on_delete=models.CASCADE)

    def __str__(self):
        return f'estudiante:{self.name}{self.apellido}'

class Subject (models.Model):
    id = models.IntegerField(primary_key=True)
    name= models.CharField(max_length=30)

    def __str__(self):
        return f'Sub:{self.name}{self.id}'

class Grado(models.Model):
    id = models.IntegerField(primary_key=True)
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    nota = models.DecimalField(max_digits=4, decimal_places=2)
    status = models.CharField(max_length=20)

    def __str__(self):
        return f'Curso:{self.student.name}{self.subject.name}{self.nota}'


class Calificacion(models.Model):
    # Opciones para las materias
    MATERIAS_CHOICES = [
        ('MATE', 'Matemáticas'),
        ('LENG', 'Lengua'),
        ('CIEN', 'Ciencias'),
    ]

    # Opciones para los estados
    ESTADOS_CHOICES = [
        ('PENDIENTE', 'Pendiente'),
        ('APROBADO', 'Aprobado'),
        ('RECUPERACION', 'Recuperacion'),
    ]

    # Si el profesor o estudiante se borra, se protegen las notas con PROTECT o se borran en cascada con CASCADE
    profesor = models.ForeignKey(Profesor, on_delete=models.PROTECT)
    estudiante = models.ForeignKey(Student, on_delete=models.CASCADE)

    materia = models.CharField(max_length=15, choices=MATERIAS_CHOICES)
    nota = models.DecimalField(max_digits=15, decimal_places=2)  # Para guardar notas como 8.50 o 10.00

    # El estado por defecto siempre será 'Pendiente' hasta que el coordinador lo revise
    estado = models.CharField(max_length=200, choices=ESTADOS_CHOICES, default='PENDIENTE')

    fecha_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.estudiante.name} - {self.materia}: {self.nota} ({self.estado})"


