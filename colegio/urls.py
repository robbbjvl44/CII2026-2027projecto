"""
URL configuration for colegio project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from simon.views import inicioProfesor, nuevoProfesor, editarProfesor, detalleProfesor, listaCalificaciones, \
    registrarNota, aprobarNota, eliminarProfesor, eliminarNota, listaProfesores, nuevoEstudiante, detalleEstudiante, \
    agregarEstudiante, editarEstudiante, eliminarEstudiante, nuevoRepresentante

urlpatterns = [
    path('admin/', admin.site.urls),
    path('profesor/', inicioProfesor, name='inicio_profesor'),
    path('nuevoprofesor/', nuevoProfesor, name='nuevo_profesor'),
    path('editprofesor/<int:id>/', editarProfesor, name='editar_profesor'),
    path('detalleprofesor/<int:id>/', detalleProfesor, name='detalle_profesor'),
    path('verprofesores/', listaProfesores, name='lista_profesores'),
    path('nuevoEstudiante/', nuevoEstudiante, name='nuevo_estudiante'),
    path('nuevoProfesor/', nuevoProfesor, name='nuevo_profesor'),
    path('calificaciones/', listaCalificaciones, name='lista_calificaciones'),
    path('nuevanota/', registrarNota, name='registrar_nota'),
    path('aprobarnota/<int:id>/', aprobarNota, name='aprobar_nota'),
    path('eliminarnota/<int:id>/', eliminarNota, name='eliminar_nota'),
    path('eliminarprofesor/<int:id>/', eliminarProfesor, name='eliminar_profesor'),
    path('detalleEstudiante/<int:id>/', detalleEstudiante, name='detalle_estudiante'),
    path('agregarEstudiante/', agregarEstudiante, name='agregar_estudiante'),
    path('editarestudiante/<int:id>/', editarEstudiante, name='editar_estudiante'),
    path('eliminarestudiante/<int:id>/', eliminarEstudiante, name='eliminar_estudiante'),
    path('nuevorepresentante/',nuevoRepresentante, name='Nuevo_representante'),

]

