from django.db import models
from django.contrib.auth.models import User

class Tarea(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    completada = models.BooleanField(default=False)
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.titulo
