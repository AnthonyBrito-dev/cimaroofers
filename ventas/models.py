# ventas/models.py
from django.db import models
from clientes.models import Cliente
from productos.models import Producto
from django.db.models import F, Sum
from django.contrib import admin

class Venta(models.Model):
    id = models.AutoField(primary_key=True) 
    fecha = models.DateField()
    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT)
    productos = models.ManyToManyField(Producto, through='DetalleVenta', related_name="ventas")
    numero_proforma = models.CharField(
        max_length=50, 
        blank=True, 
        null=True, 
        verbose_name="Número de Proforma",
        help_text="Opcional. Si se deja en blanco, se genera con el formato por defecto."
    )
    referencia = models.CharField(
        max_length=200, 
        default="IMPERPOL 3000", 
        blank=True, 
        verbose_name="Referencia"
    )
    observaciones = models.TextField(
        blank=True, 
        null=True, 
        verbose_name="Observaciones / Texto adicional"
    )

    @property
    def codigo_proforma(self):
        if self.numero_proforma:
            return self.numero_proforma
        return f"000 - 002 - {self.id}"

    @property
    def total_venta(self):
        # Suma todos los campos 'subtotal' de los detalles relacionados
        resultado = self.detalleventa_set.aggregate(total=Sum('subtotal'))
        valor = resultado['total'] or 0
        return f"{valor:.2f}" 

    def __str__(self):
        return f"Venta #{self.id} - {self.cliente.nombre}"

class DetalleVenta(models.Model):
    venta = models.ForeignKey(Venta, on_delete=models.CASCADE)
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT)
    cantidad = models.PositiveIntegerField(default=1)
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    subtotal = models.GeneratedField(
        expression=F('cantidad') * F('precio_unitario'),
        output_field=models.DecimalField(max_digits=12, decimal_places=2),
        db_persist=True
    )

    @property
    @admin.display(description='Total de la Venta')
    def total_venta_padre(self):
        # Accede directamente al cálculo realizado en el modelo Venta
        return self.venta.total_venta 