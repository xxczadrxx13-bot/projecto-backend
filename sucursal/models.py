import uuid
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Categoria(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nombre


class Producto(models.Model):
    sku = models.CharField(max_length=50, unique=True)
    nombre = models.CharField(max_length=150)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)
    stock_minimo = models.IntegerField(default=5)
    activo = models.BooleanField(default=True)
    imagen_url = models.URLField(max_length=500, blank=True, null=True)

    def __str__(self):
        return f"{self.sku} - {self.nombre}"


class Cliente(models.Model):
    rut = models.CharField(max_length=12, unique=True)
    nombre = models.CharField(max_length=150)
    correo = models.EmailField(blank=True, null=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return f"{self.rut} - {self.nombre}"


class Venta(models.Model):
    fecha = models.DateTimeField(auto_now_add=True)
    cliente = models.ForeignKey(Cliente, on_delete=models.SET_NULL, null=True, blank=True, related_name='ventas')
    usuario = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    total = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def __str__(self):
        return f"Venta #{self.id} - ${self.total}"


class DetalleVenta(models.Model):
    venta = models.ForeignKey(Venta, on_delete=models.CASCADE, related_name='detalles')
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT)
    cantidad = models.PositiveIntegerField()
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    subtotal = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return f"{self.cantidad}x {self.producto.nombre} (Venta #{self.venta.id})"


class OperacionExterna(models.Model):
    """
    Modelo para persistir reservas y reposiciones recibidas desde sistemas externos
    a través de la API /api/v1/operaciones/ (Evaluación 4).
    """
    TIPOS = (
        ('reserva', 'Reserva / Traspaso Saliente'),
        ('reposicion', 'Reposición / Ingreso'),
    )
    folio = models.CharField(max_length=35, unique=True, editable=False)
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name='operaciones_externas')
    tipo = models.CharField(max_length=20, choices=TIPOS)
    cantidad = models.PositiveIntegerField()
    sistema_origen = models.CharField(max_length=50)
    referencia_externa = models.CharField(max_length=100, blank=True, default='')
    stock_anterior = models.IntegerField()
    stock_actual = models.IntegerField()
    creado_por = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.folio:
            fecha_str = timezone.now().strftime('%Y%m%d')
            codigo = uuid.uuid4().hex[:8].upper()
            self.folio = f"EXT-{fecha_str}-{codigo}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.folio} - {self.tipo} ({self.producto.sku})"