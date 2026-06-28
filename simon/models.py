from django.db import models

# ==========================================
# GRUPO 1: GESTIÓN DE PERSONAS
# ==========================================

class Representante(models.Model):
    id = models.IntegerField(primary_key=True)
    nombre = models.CharField(max_length=50)
    telefono = models.CharField(max_length=20)
    email = models.EmailField()

    def __str__(self):
        return f'{self.nombre}'

class Profesor(models.Model):
    id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=30)
    apellido = models.CharField(max_length=30)
    mail = models.EmailField()

    def __str__(self):
        return f'Docente: {self.name} {self.apellido}'

class Student(models.Model):
    id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=30)
    apellido = models.CharField(max_length=30)
    edad = models.IntegerField()
    representante = models.ForeignKey(Representante, on_delete=models.CASCADE, null=True, blank=True)
    curso = models.ForeignKey('Curso', on_delete=models.CASCADE)

    def __str__(self):
        return f'Estudiante: {self.name} {self.apellido}'

# ==========================================
# GRUPO 2: GESTIÓN ACADÉMICA
# ==========================================

# AHORA GRADO ES EL NIVEL (PRIMERO, SEGUNDO, ETC.)
class Grado(models.Model):
    id = models.IntegerField(primary_key=True)
    nombre = models.CharField(max_length=30) # Ej: "Primero", "Segundo", "Inicial"

    def __str__(self):
        return f'Grado: {self.nombre}'

class Curso(models.Model):
    id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=30) # Ej: "A", "B"
    grado = models.ForeignKey(Grado, on_delete=models.CASCADE) # Conectamos con el nivel
    teacher = models.ForeignKey(Profesor, on_delete=models.CASCADE)

    def __str__(self):
        return f'Curso: {self.grado.nombre} "{self.name}"'

class Subject(models.Model):
    id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=30)

    def __str__(self):
        return f'Materia: {self.name}'

# MANTENEMOS CALIFICACIÓN PARA LAS NOTAS
class Calificacion(models.Model):
    id = models.IntegerField(primary_key=True)
    MATERIAS_CHOICES = [('MATE', 'Matemáticas'), ('LENG', 'Lengua'), ('CIEN', 'Ciencias')]
    ESTADOS_CHOICES = [('PENDIENTE', 'Pendiente'), ('APROBADO', 'Aprobado'), ('RECUPERACION', 'Recuperacion')]

    profesor = models.ForeignKey(Profesor, on_delete=models.PROTECT)
    estudiante = models.ForeignKey(Student, on_delete=models.CASCADE)
    materia = models.CharField(max_length=15, choices=MATERIAS_CHOICES)
    nota = models.DecimalField(max_digits=15, decimal_places=2)
    estado = models.CharField(max_length=200, choices=ESTADOS_CHOICES, default='PENDIENTE')
    fecha_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Nota de {self.estudiante.name}: {self.nota}"