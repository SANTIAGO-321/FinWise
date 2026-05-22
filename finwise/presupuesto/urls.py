from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_presupuestos, name='lista_presupuestos'),
    path('crear/', views.crear_presupuesto, name='crear_presupuesto'),
    path('editar/<int:id>/', views.editar_presupuesto, name='editar_presupuesto'),
    path('eliminar/<int:id>/', views.eliminar_presupuesto, name='eliminar_presupuesto'),
    path('gasto/<int:id>/', views.registrar_gasto, name='registrar_gasto'),
]
