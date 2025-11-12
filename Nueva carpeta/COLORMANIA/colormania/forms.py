from django import forms
from .models import Sellador, Producto, Pintura, Usuario, Pedido, Color, Personalizado


class SelladorForm(forms.ModelForm):
    class Meta:
        model = Sellador
        fields = ['nombre', 'descripcion', 'precio', 'stock']
        widgets = {
            'descripcion': forms.Textarea(attrs={'rows': 3}),
        }


class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['nombre', 'descripcion', 'precio', 'stock']
        widgets = {
            'descripcion': forms.Textarea(attrs={'rows': 3}),
        }

class PinturaForm(forms.ModelForm):
    class Meta:
        model = Pintura
        fields = ['nombre', 'descripcion', 'precio', 'stock']
        widgets = {
            'descripcion': forms.Textarea(attrs={'rows': 3}),
        }

class UsuarioForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = ['nombre', 'apellido', 'email', 'telefono', 'contraseña', 'pais', 'estado', 'ciudad', 'codigo_postal', 'calle', 'num_domicilio', 'detalles']
        widgets = {
            'detalles': forms.Textarea(attrs={'rows': 3}),
        }

class PedidoForm(forms.ModelForm):
    class Meta:
        model = Pedido
        fields = ['usuario', 'metodo_pago', 'total', 'fecha']


class ColorForm(forms.ModelForm):
    class Meta:
        model = Color
        fields = ['codigo', 'descripcion', 'tipo', 'popularidad']

class PersonalizadoForm(forms.ModelForm):
    class Meta:
        model = Personalizado
        fields = ['pintura', 'color']
