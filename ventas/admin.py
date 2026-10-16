from django.contrib import admin
from .models import Venta, DetalleVenta

class DetalleVentaInline(admin.TabularInline):
    model = DetalleVenta
    extra = 1  # Número de filas vacías para añadir nuevos productos
    readonly_fields = ('subtotal',) # El campo generado es de solo lectura

@admin.register(Venta)
class VentaAdmin(admin.ModelAdmin):
    list_display = ('id', 'codigo_proforma', 'fecha', 'cliente', 'referencia', 'total_venta')
    inlines = [DetalleVentaInline] # Muestra los productos dentro de la venta