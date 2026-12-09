from django.urls import path
from . import views

urlpatterns = [
    # Vitrina pública
    path('', views.tienda_vitrina, name='tienda_vitrina'),

    # Autenticación web
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Panel administrativo y CRUD
    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('productos/', views.productos_lista, name='productos_lista'),
    path('productos/crear/', views.producto_crear, name='producto_crear'),
    path('productos/editar/<int:pk>/', views.producto_editar, name='producto_editar'),
    path('productos/eliminar/<int:pk>/', views.producto_eliminar, name='producto_eliminar'),

    # Gestión de usuarios
    path('usuarios/', views.usuarios_gestion, name='usuarios_gestion'),
    path('usuarios/toggle/<int:user_id>/', views.usuario_toggle_estado, name='usuario_toggle_estado'),

    # Reportes ORM
    path('reportes/', views.reportes_view, name='reportes_view'),

    # Integración externa /api/v1/ (Rol Cliente hacia el compañero)
    path('integracion-companero/', views.integracion_companero_view, name='integracion_companero'),
]