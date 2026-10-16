from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Producto
from .forms import ProductoForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy

class ProductoListView(ListView):
    model = Producto
    template_name = 'productos/producto_list.html'
    context_object_name = 'productos'

class ProductoDetailView(DetailView):
    model = Producto
    template_name = 'productos/producto_detail.html'
    context_object_name = 'producto'

class ProductoCreateView(LoginRequiredMixin, CreateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'productos/producto_create.html'
    success_url = reverse_lazy('productos:producto_list')
    login_url = 'login'

class ProductoUpdateView(LoginRequiredMixin, UpdateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'productos/producto_update.html'
    success_url = reverse_lazy('productos:producto_list')
    login_url = 'login'

class ProductoDeleteView(LoginRequiredMixin, DeleteView):
    model = Producto
    template_name = 'productos/producto_delete.html'
    success_url = reverse_lazy('productos:producto_list')
    login_url = 'login'