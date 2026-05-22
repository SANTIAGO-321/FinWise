from django.http import JsonResponse
from decimal import Decimal

import json


from django.views.decorators.csrf import csrf_exempt

from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.authtoken.models import Token

from .models import Ahorro
from .serializers import AhorroSerializer
from .services.ahorro_service import AhorroService

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required


# 🔥 VIEWSET (API PRINCIPAL)
class AhorroViewSet(ModelViewSet):
    queryset = Ahorro.objects.all()
    serializer_class = AhorroSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Ahorro.objects.filter(usuario=self.request.user)

    def perform_create(self, serializer):
        serializer.save(usuario=self.request.user)


# 🔥 SERVICIO (opcional si sigues usando lógica antigua)
service = AhorroService()



    

    

@login_required
def crear_ahorro_html(request):
    if request.method == "POST":
        nombre = request.POST.get("nombre")
        tipo = request.POST.get("tipo")
        total = Decimal(request.POST.get("total"))
        objetivo = Decimal(request.POST.get("objetivo"))
        inicio = request.POST.get("inicio")
        fin = request.POST.get("fin")
        frecuencia = request.POST.get("frecuencia")

        if not nombre:
            return render(request, "crear_ahorro.html", {"error": "Nombre obligatorio"})

        Ahorro.objects.create(
            usuario=request.user,
            nombre_ahorro=nombre,
            tipo_ahorro=tipo,
            total_ahorro=total,
            monto_objetivo=objetivo,
            fecha_inicio=inicio,
            fecha_fin_ahorro=fin,
            frecuencia=frecuencia,
            ultima_fecha_ingreso=inicio
        )

        return redirect("ahorros_html")

    return render(request, "crear_ahorro.html")

@login_required
def ahorros_html(request):
    ahorros = Ahorro.objects.filter(usuario=request.user)

    data = []
    for a in ahorros:
        porcentaje = 0
        if a.monto_objetivo > 0:
            porcentaje = float(a.total_ahorro) / float(a.monto_objetivo) * 100

        porcentaje = min(porcentaje, 100)  

        data.append({
            "ahorro": a,   
            "porcentaje": porcentaje
        })

    return render(request, 'ahorros.html', {"ahorros": data})

@login_required
def ingresar_dinero_html(request, id):
    ahorro = Ahorro.objects.get(id=id, usuario=request.user)

    if request.method == "POST":
        monto = Decimal(request.POST.get("monto"))

        if monto <= 0:
            return render(request, "ingresar.html", {
                "error": "Monto inválido",
                "ahorro": ahorro
            })

        ahorro.total_ahorro += monto
        ahorro.save()

        return redirect('ahorros_html')

    return render(request, "ingresar.html", {"ahorro": ahorro})

# Eliminar ahorro (HTML)
@login_required
def eliminar_ahorro_html(request, id):
    ahorro = Ahorro.objects.get(id=id, usuario=request.user)

    ahorro.delete()

    return redirect('ahorros_html')


# Editar ahorro (HTML)
@login_required
def editar_ahorro_html(request, id):
    ahorro = Ahorro.objects.get(id=id, usuario=request.user)

    if request.method == "POST":
        ahorro.nombre_ahorro = request.POST.get("nombre")
        ahorro.tipo_ahorro = request.POST.get("tipo")
        ahorro.total_ahorro = Decimal(request.POST.get("total"))
        ahorro.monto_objetivo = Decimal(request.POST.get("objetivo"))
        ahorro.fecha_inicio = request.POST.get("inicio")
        ahorro.fecha_fin_ahorro = request.POST.get("fin")
        ahorro.frecuencia = request.POST.get("frecuencia")

        ahorro.save()

        return redirect('ahorros_html')

    return render(request, "editar_ahorro.html", {"ahorro": ahorro})

