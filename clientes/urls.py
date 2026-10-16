from django.urls import path
from .views import ClienteListView, ClienteDetailView, ClienteCreateView, ClienteUpdateView, ClienteDeleteView

app_name = "clientes"

urlpatterns = [
    path('', ClienteListView.as_view(), name='cliente_list'),
    path('/detail/<pk>', ClienteDetailView.as_view(), name='cliente_detail'),
    path('/nuevo', ClienteCreateView.as_view(), name='cliente_create'),
    path('/actualizar/<pk>', ClienteUpdateView.as_view(), name='cliente_update'),
    path('/eliminar/<pk>', ClienteDeleteView.as_view(), name='cliente_delete'),
]