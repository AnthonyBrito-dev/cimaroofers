from django.views.generic import ListView, DetailView, CreateView, DeleteView
from .models import Venta, DetalleVenta
from .forms import VentaForm
from django.forms import inlineformset_factory
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy

class VentasListView(LoginRequiredMixin, ListView):
    model = Venta
    template_name = 'ventas/ventas_list.html'
    context_object_name = 'ventas'
    login_url = 'login'

class VentasDetailView(LoginRequiredMixin, DetailView):
    model = Venta
    template_name = 'ventas/ventas_detail.html'
    context_object_name = 'venta'
    login_url = 'login'

# Crea los formularios relacionados
DetalleVentaFormSet = inlineformset_factory(
    Venta, DetalleVenta, 
    fields=('producto', 'cantidad', 'precio_unitario'),
    extra=10, can_delete=True
)

class VentasCreateView(LoginRequiredMixin, CreateView):
    model = Venta
    form_class = VentaForm
    template_name = 'ventas/ventas_create.html'
    login_url = 'login'
    success_url = reverse_lazy('ventas:ventas_list')

    # Agrega el formset al contexto del template
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.POST:
            context['formset'] = DetalleVentaFormSet(self.request.POST)
        else:
            context['formset'] = DetalleVentaFormSet()
        return context

    # Valida y guarda tanto la Venta como sus detalles
    def form_valid(self, form):
        context = self.get_context_data()
        formset = context['formset']
        if formset.is_valid():
            self.object = form.save()
            formset.instance = self.object # Une los detalles a esta venta
            formset.save()
            return super().form_valid(form)
        else:
            return self.render_to_response(self.get_context_data(form=form))

class VentasDeleteView(LoginRequiredMixin, DeleteView):
    model = Venta
    template_name = 'ventas/ventas_delete.html'
    success_url = reverse_lazy('ventas:ventas_list')
    login_url = 'login'


from django.shortcuts import get_object_or_404, HttpResponse
from django.template.loader import render_to_string
from django.contrib.auth.decorators import login_required
from weasyprint import HTML

@login_required(login_url='login')
def proforma_pdf_view(request, pk):
    venta = get_object_or_404(Venta, pk=pk)
    html_string = render_to_string('general/proforma_pdf.html', {'venta': venta}, request=request)
    pdf_file = HTML(string=html_string, base_url=request.build_absolute_uri('/')).write_pdf()
    
    response = HttpResponse(pdf_file, content_type='application/pdf')
    response['Content-Disposition'] = f'inline; filename="proforma_{venta.id}.pdf"'
    return response