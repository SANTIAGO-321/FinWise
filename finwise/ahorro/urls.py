from django.urls import path
from . import views
from rest_framework.routers import DefaultRouter
from .views import AhorroViewSet

router = DefaultRouter()
router.register(r'ahorros', AhorroViewSet)

urlpatterns = router.urls + [
    path('crear/', views.crear_ahorro_html, name='crear_ahorro'),
    path('ahorros_html/', views.ahorros_html, name='ahorros_html'),
    path('ingresar/<int:id>/', views.ingresar_dinero_html, name='ingresar_dinero'),
    path('eliminar/<int:id>/', views.eliminar_ahorro_html, name='eliminar_ahorro'),
    path('editar/<int:id>/', views.editar_ahorro_html, name='editar_ahorro'),
]