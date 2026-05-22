from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from decimal import Decimal, InvalidOperation
from .models import Presupuesto


@login_required
def lista_presupuestos(request):
    presupuestos = Presupuesto.objects.filter(usuario=request.user)
    total_limite = sum(float(p.monto_limite) for p in presupuestos)
    total_gastado = sum(float(p.monto_gastado) for p in presupuestos)
    return render(request, 'presupuesto_lista.html', {
        'presupuestos': presupuestos,
        'total_limite': total_limite,
        'total_gastado': total_gastado,
    })


@login_required
def crear_presupuesto(request):
    categorias = Presupuesto.CATEGORIAS
    periodos = Presupuesto.PERIODOS
    error = None

    if request.method == 'POST':
        try:
            nombre = request.POST.get('nombre', '').strip()
            categoria = request.POST.get('categoria', 'otros')
            monto_limite = Decimal(request.POST.get('monto_limite', '0').replace(',', '.'))
            periodo = request.POST.get('periodo', 'mensual')
            fecha_inicio = request.POST.get('fecha_inicio')
            fecha_fin = request.POST.get('fecha_fin')
            descripcion = request.POST.get('descripcion', '').strip()

            if not nombre:
                error = "El nombre del presupuesto es obligatorio."
            elif monto_limite <= 0:
                error = "El monto límite debe ser mayor a cero."
            elif not fecha_inicio or not fecha_fin:
                error = "Las fechas de inicio y fin son obligatorias."
            else:
                Presupuesto.objects.create(
                    usuario=request.user,
                    nombre=nombre,
                    categoria=categoria,
                    monto_limite=monto_limite,
                    periodo=periodo,
                    fecha_inicio=fecha_inicio,
                    fecha_fin=fecha_fin,
                    descripcion=descripcion,
                )
                return redirect('lista_presupuestos')
        except (InvalidOperation, ValueError):
            error = "Por favor ingresa un monto numérico válido."

    return render(request, 'presupuesto_crear.html', {
        'categorias': categorias,
        'periodos': periodos,
        'error': error,
    })


@login_required
def editar_presupuesto(request, id):
    presupuesto = get_object_or_404(Presupuesto, id=id, usuario=request.user)
    categorias = Presupuesto.CATEGORIAS
    periodos = Presupuesto.PERIODOS
    error = None

    if request.method == 'POST':
        try:
            nombre = request.POST.get('nombre', '').strip()
            monto_limite = Decimal(request.POST.get('monto_limite', '0').replace(',', '.'))
            monto_gastado = Decimal(request.POST.get('monto_gastado', '0').replace(',', '.'))

            if not nombre:
                error = "El nombre es obligatorio."
            elif monto_limite <= 0:
                error = "El monto límite debe ser mayor a cero."
            elif monto_gastado < 0:
                error = "El monto gastado no puede ser negativo."
            else:
                presupuesto.nombre = nombre
                presupuesto.categoria = request.POST.get('categoria', presupuesto.categoria)
                presupuesto.monto_limite = monto_limite
                presupuesto.monto_gastado = monto_gastado
                presupuesto.periodo = request.POST.get('periodo', presupuesto.periodo)
                presupuesto.fecha_inicio = request.POST.get('fecha_inicio')
                presupuesto.fecha_fin = request.POST.get('fecha_fin')
                presupuesto.descripcion = request.POST.get('descripcion', '').strip()
                presupuesto.save()
                return redirect('lista_presupuestos')
        except (InvalidOperation, ValueError):
            error = "Por favor ingresa montos numéricos válidos."

    return render(request, 'presupuesto_editar.html', {
        'presupuesto': presupuesto,
        'categorias': categorias,
        'periodos': periodos,
        'error': error,
    })


@login_required
def eliminar_presupuesto(request, id):
    presupuesto = get_object_or_404(Presupuesto, id=id, usuario=request.user)
    presupuesto.delete()
    return redirect('lista_presupuestos')


@login_required
def registrar_gasto(request, id):
    presupuesto = get_object_or_404(Presupuesto, id=id, usuario=request.user)
    error = None

    if request.method == 'POST':
        try:
            monto = Decimal(request.POST.get('monto', '0').replace(',', '.'))
            if monto <= 0:
                error = "El monto debe ser mayor a cero."
            else:
                presupuesto.monto_gastado += monto
                presupuesto.save()
                return redirect('lista_presupuestos')
        except (InvalidOperation, ValueError):
            error = "Monto inválido."

    return render(request, 'presupuesto_gasto.html', {
        'presupuesto': presupuesto,
        'error': error,
    })
