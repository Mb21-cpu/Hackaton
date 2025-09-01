from django.db import models
from django.contrib.auth.models import User

class Local(models.Model):
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField()
    departamento = models.CharField(max_length=100) # Ej. Managua, Masaya
    productos = models.TextField()
    propietario = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.nombre
