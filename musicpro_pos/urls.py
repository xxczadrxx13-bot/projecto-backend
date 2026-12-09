from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from sucursal.views import (
    CategoriaViewSet,
    ProductoViewSet,
    ClienteViewSet,
    VentaViewSet,
    usuario_actual_api,
    api_v1_productos_catalogo,
    api_v1_stock_critico,
    api_v1_operaciones,
)

# Router para API Interna (v0)
router_v0 = DefaultRouter()
router_v0.register(r'categorias', CategoriaViewSet, basename='categorias')
router_v0.register(r'products', ProductoViewSet, basename='products')
router_v0.register(r'productos', ProductoViewSet, basename='productos')
router_v0.register(r'clientes', ClienteViewSet, basename='clientes')
router_v0.register(r'ventas', VentaViewSet, basename='ventas')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('sucursal.urls')),

    # =========================================================
    # API INTERNA (/api/v0/...) -> Para Frontend React
    # =========================================================
    path('api/v0/auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/v0/auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/v0/auth/me/', usuario_actual_api, name='auth_me'),
    path('api/v0/', include(router_v0.urls)),

    # =========================================================
    # API EXTERNA (/api/v1/...) -> Rol Proveedor para el compañero
    # =========================================================
    path('api/v1/auth/login/', TokenObtainPairView.as_view(), name='v1_token_obtain_pair'),
    path('api/v1/auth/refresh/', TokenRefreshView.as_view(), name='v1_token_refresh'),
    path('api/v1/productos/', api_v1_productos_catalogo, name='v1_productos'),
    path('api/v1/productos/stock-critico/', api_v1_stock_critico, name='v1_stock_critico'),
    path('api/v1/operaciones/', api_v1_operaciones, name='v1_operaciones'),
]