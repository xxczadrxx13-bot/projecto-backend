from rest_framework import serializers
from .models import Categoria, Producto, Cliente, Venta, DetalleVenta, OperacionExterna


class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = '__all__'


class ProductoSerializer(serializers.ModelSerializer):
    categoria_nombre = serializers.ReadOnlyField(source='categoria.nombre')

    class Meta:
        model = Producto
        fields = [
            'id',
            'sku',
            'nombre',
            'categoria',
            'categoria_nombre',
            'precio',
            'stock',
            'stock_minimo',
            'activo',
        ]

    def validate_precio(self, value):
        if value <= 0:
            raise serializers.ValidationError("El precio debe ser mayor a 0.")
        return value

    def validate_stock(self, value):
        if value < 0:
            raise serializers.ValidationError("El stock no puede ser negativo.")
        return value

    def validate_stock_minimo(self, value):
        if value < 0:
            raise serializers.ValidationError("El stock mínimo no puede ser negativo.")
        return value


class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = '__all__'


class DetalleVentaSerializer(serializers.ModelSerializer):
    producto_nombre = serializers.ReadOnlyField(source='producto.nombre')

    class Meta:
        model = DetalleVenta
        fields = ['id', 'producto', 'producto_nombre', 'cantidad', 'precio_unitario', 'subtotal']


class VentaSerializer(serializers.ModelSerializer):
    detalles = DetalleVentaSerializer(many=True, read_only=True)

    class Meta:
        model = Venta
        fields = ['id', 'fecha', 'cliente', 'usuario', 'total', 'detalles']


class OperacionExternaSerializer(serializers.ModelSerializer):
    producto_id = serializers.PrimaryKeyRelatedField(
        queryset=Producto.objects.filter(activo=True),
        source='producto'
    )
    sku = serializers.ReadOnlyField(source='producto.sku')
    creado_por = serializers.ReadOnlyField(source='creado_por.username')

    class Meta:
        model = OperacionExterna
        fields = [
            'id',
            'folio',
            'producto_id',
            'sku',
            'tipo',
            'cantidad',
            'sistema_origen',
            'referencia_externa',
            'stock_anterior',
            'stock_actual',
            'creado_por',
            'created_at',
        ]
        read_only_fields = ['folio', 'stock_anterior', 'stock_actual', 'creado_por', 'created_at']

    def validate_cantidad(self, value):
        if value <= 0:
            raise serializers.ValidationError("La cantidad debe ser mayor a 0.")
        return value