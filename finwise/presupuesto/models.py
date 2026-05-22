from django.db import models
from django.contrib.auth.models import User


class Presupuesto(models.Model):
    CATEGORIAS = [
        ('alimentacion', '🍔 Alimentación'),
        ('transporte', '🚗 Transporte'),
        ('vivienda', '🏠 Vivienda'),
        ('salud', '💊 Salud'),
        ('educacion', '📚 Educación'),
        ('entretenimiento', '🎮 Entretenimiento'),
        ('ropa', '👗 Ropa'),
        ('tecnologia', '💻 Tecnología'),
        ('viajes', '✈️ Viajes'),
        ('otros', '📦 Otros'),
    ]

    PERIODOS = [
        ('semanal', 'Semanal'),
        ('quincenal', 'Quincenal'),
        ('mensual', 'Mensual'),
        ('anual', 'Anual'),
    ]

    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='presupuestos')
    nombre = models.CharField(max_length=100)
    categoria = models.CharField(max_length=50, choices=CATEGORIAS, default='otros')
    monto_limite = models.DecimalField(max_digits=14, decimal_places=2)
    monto_gastado = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    periodo = models.CharField(max_length=20, choices=PERIODOS, default='mensual')
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()
    descripcion = models.TextField(blank=True, null=True)
    creado = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-creado']

    def __str__(self):
        return f"{self.nombre} - {self.usuario.username}"

    @property
    def porcentaje_gastado(self):
        if self.monto_limite > 0:
            return min(float(self.monto_gastado) / float(self.monto_limite) * 100, 100)
        return 0

    @property
    def disponible(self):
        return self.monto_limite - self.monto_gastado

    @property
    def estado(self):
        p = self.porcentaje_gastado
        if p >= 100:
            return 'danger'
        elif p >= 80:
            return 'warning'
        else:
            return 'success'
