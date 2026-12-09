from django.contrib import admin
from .models import Categoria, Producto, Cliente, Venta, DetalleVenta, OperacionExterna


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'descripcion')
    search_fields = ('nombre',)


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('id', 'sku', 'nombre', 'categoria', 'precio', 'stock', 'stock_minimo', 'activo')
    list_filter = ('categoria', 'activo')
    search_fields = ('sku', 'nombre')


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('id', 'rut', 'nombre', 'correo', 'telefono')
    search_fields = ('rut', 'nombre')


@admin.register(Venta)
class VentaAdmin(admin.ModelAdmin):
    list_display = ('id', 'fecha', 'cliente', 'usuario', 'total')
    list_filter = ('fecha',)


@admin.register(DetalleVenta)
class DetalleVentaAdmin(admin.ModelAdmin):
    list_display = ('id', 'venta', 'producto', 'cantidad', 'precio_unitario', 'subtotal')


@admin.register(OperacionExterna)
class OperacionExternaAdmin(admin.ModelAdmin):
    list_display = ('folio', 'producto', 'tipo', 'cantidad', 'sistema_origen', 'stock_anterior', 'stock_actual', 'created_at')
    list_filter = ('tipo', 'sistema_origen')
    search_fields = ('folio', 'producto__sku')