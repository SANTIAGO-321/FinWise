from ..models import Ahorro
from django.utils import timezone

class AhorroService:

    def crear_ahorro(self, data):
        return Ahorro.objects.create(**data)

    def ingresar_monto(self, nombre_ahorro, monto):
        try:
            ahorro = Ahorro.objects.get(nombre_ahorro__iexact=nombre_ahorro)

            ahorro.total_ahorro += monto
            ahorro.ultima_fecha_ingreso = timezone.now()
            ahorro.save()

            return ahorro

        except Ahorro.DoesNotExist:
            return None
    
    def obtener_ahorros(self):
        return Ahorro.objects.all()
    
    def buscar_por_nombre(self, nombre):
        try:
            return Ahorro.objects.get(nombre_ahorro__iexact=nombre)
        except Ahorro.DoesNotExist:
            return None
        
    def eliminar_ahorro(self, nombre):
        try:
            ahorro = Ahorro.objects.get(nombre_ahorro__iexact=nombre)
            ahorro.delete()
            return True
        except Ahorro.DoesNotExist:
            return False