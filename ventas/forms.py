from django import forms
from .models import Venta

class VentaForm(forms.ModelForm):
    class Meta:
        model = Venta
        fields = ['numero_proforma', 'fecha', 'cliente', 'referencia', 'observaciones']
        widgets = {
            'fecha': forms.DateInput(attrs={'type': 'date'}),
            'numero_proforma': forms.TextInput(attrs={'placeholder': 'Ej. 000 - 002 - 1 (Opcional)'}),
            'referencia': forms.TextInput(attrs={'placeholder': 'Ej. IMPERPOL 3000'}),
            'observaciones': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Texto o notas adicionales bajo la tabla de precios (opcional)'}),
        }