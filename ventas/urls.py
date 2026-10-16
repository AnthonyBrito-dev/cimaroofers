from django.urls import path
from .views import (
    VentasListView, VentasDetailView, VentasCreateView, VentasDeleteView,
    proforma_pdf_view
)

app_name = "ventas"

urlpatterns = [
    path('', VentasListView.as_view(), name='ventas_list'),
    path('/detail/<int:pk>', VentasDetailView.as_view(), name='ventas_detail'),
    path('/nuevo', VentasCreateView.as_view(), name='ventas_create'),
    path('/eliminar/<int:pk>', VentasDeleteView.as_view(), name='ventas_delete'),
    path('/proforma/<int:pk>', proforma_pdf_view, name='proforma_pdf'),
]