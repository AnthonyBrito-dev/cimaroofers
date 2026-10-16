from django.urls import path
from .views import ProductoListView, ProductoDetailView, ProductoCreateView, ProductoDeleteView, ProductoUpdateView

app_name = "productos"

urlpatterns = [
    path('', ProductoListView.as_view(), name='producto_list'),
    path('/detail/<pk>', ProductoDetailView.as_view(), name='producto_detail'),
    path('/nuevo', ProductoCreateView.as_view(), name='producto_create'),
    path('/actualizar/<pk>', ProductoUpdateView.as_view(), name='producto_update'),
    path('/eliminar/<pk>', ProductoDeleteView.as_view(), name='producto_delete'),
]