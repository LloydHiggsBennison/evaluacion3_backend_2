from django.shortcuts import render
from rest_framework import viewsets, filters
from .models import Tarea
from .serializers import TareasSerializer

class TareasViewSet(viewsets.ModelViewSet):
    queryset = Tarea.objects.all().order_by('-created_at')
    serializer_class = TareasSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['titulo', 'hecho']
    ordering_fields = ['created_at', 'titulo']