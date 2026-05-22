from django.db import models
from django.contrib.auth.models import User

class Ahorro(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    
    nombre_ahorro = models.CharField(max_length=100)
    tipo_ahorro = models.CharField(max_length=50)

    total_ahorro = models.DecimalField(max_digits=10, decimal_places=2)
    monto_objetivo = models.DecimalField(max_digits=10, decimal_places=2)

    fecha_inicio = models.DateField()
    fecha_fin_ahorro = models.DateField()

    frecuencia = models.CharField(max_length=50)
    ultima_fecha_ingreso = models.DateField()

    def __str__(self):
        return self.nombre_ahorro
    