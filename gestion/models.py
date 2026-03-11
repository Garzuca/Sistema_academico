from django.db import models

# Create your models here.
class Carrera(models.Model):
    nombre_carrera = models.CharField(max_length=100)
    duracion = models.PositiveIntegerField
    materias = models.ManyToManyField('Materia',related_name='carreras')

    def __str__(self):
        return self.nombre_carrera

class Materia(models.Model):
    nombre_materia = models.CharField(max_length=100)
    codigo = models.CharField(max_length=10, unique=True)

    def __str__(self):
        return self.nombre_materia
# aqui una pequela prueba de terminal para un PR
     