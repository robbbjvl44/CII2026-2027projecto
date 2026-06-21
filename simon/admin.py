
from django.contrib import admin
from simon.models import Profesor, Student, Calificacion # <--- Asegúrate de importar Calificacion

# Registra tu modelo aquí
admin.site.register(Profesor)
admin.site.register(Student)
admin.site.register(Calificacion)
# Register your models here.
