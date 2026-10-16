from django.db import models

class Producto(models.Model):
    codigo = models.CharField(max_length=15, primary_key=True, unique=True)
    nombre = models.CharField(max_length=150)
    imagen_producto = models.ImageField('Imagen del Producto', upload_to='productos/images/', null=True, blank=True)
    unidad = models.CharField(max_length=15)
    precio_maximo = models.DecimalField('precio maximo', max_digits=10, decimal_places=2)
    precio_piso = models.DecimalField('precio piso', max_digits=10, decimal_places=2)
    precio_vendedores = models.DecimalField('precio vendedores', max_digits=10, decimal_places=2)

    def __str__(self):
        return self.nombre