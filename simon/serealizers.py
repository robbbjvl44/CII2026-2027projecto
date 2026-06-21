from rest_framework import serializers
from simon.models import Profesor, Curso, Student, Subject, Grado

class ProfesorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profesor
        fields = '__all__'

class CursoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Curso
        fields = '__all__'

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model= Student
        fields= '__all__'

class SubjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subject
        fields= '__all__'

class GradoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Grado
        fields= '__all__'

