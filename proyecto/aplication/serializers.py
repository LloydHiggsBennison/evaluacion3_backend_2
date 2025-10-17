from .models import Tarea
from rest_framework import serializers

class TareasSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tarea
        fields = ['id', 'titulo', 'descripcion', 'hecho', 'usuario']