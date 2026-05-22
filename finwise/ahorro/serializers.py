from rest_framework import serializers
from .models import Ahorro

class AhorroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ahorro
        fields = '__all__'

    def validate_total_ahorro(self, value):
        if value < 0:
            raise serializers.ValidationError("El total no puede ser negativo")
        return value

    def validate_monto_objetivo(self, value):
        if value <= 0:
            raise serializers.ValidationError("El objetivo debe ser mayor a 0")
        return value