from django import forms
from .models import (ContenidoCapacitacion, ConfiguracionSitio, RedSocial, 
                     Ubicacion, MensajeContacto)


class ContenidoCapacitacionForm(forms.ModelForm):
    """Formulario para crear/editar contenido de capacitación"""
    
    class Meta:
        model = ContenidoCapacitacion
        fields = ['titulo', 'imagen', 'texto_corto', 'texto_largo', 'orden', 'activo']
        widgets = {
            'titulo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Título del programa'
            }),
            'imagen': forms.FileInput(attrs={
                'class': 'form-control'
            }),
            'texto_corto': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Descripción breve del programa'
            }),
            'texto_largo': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 8,
                'placeholder': 'Descripción completa del programa'
            }),
            'orden': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 0
            }),
            'activo': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            })
        }


class ConfiguracionSitioForm(forms.ModelForm):
    """Formulario para configuración del sitio"""
    
    class Meta:
        model = ConfiguracionSitio
        fields = ['nombre_sitio', 'eslogan', 'descripcion', 'logo', 
                  'email_contacto', 'telefono', 'direccion']
        widgets = {
            'nombre_sitio': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nombre del sitio'
            }),
            'eslogan': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Eslogan o tagline'
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Descripción general de la empresa'
            }),
            'logo': forms.FileInput(attrs={
                'class': 'form-control'
            }),
            'email_contacto': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'correo@ejemplo.com'
            }),
            'telefono': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+52 55 1234 5678'
            }),
            'direccion': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Dirección principal'
            })
        }


class RedSocialForm(forms.ModelForm):
    """Formulario para redes sociales"""
    
    class Meta:
        model = RedSocial
        fields = ['nombre', 'url', 'activo', 'orden']
        widgets = {
            'nombre': forms.Select(attrs={
                'class': 'form-control'
            }),
            'url': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'https://...'
            }),
            'activo': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
            'orden': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 0
            })
        }


class UbicacionForm(forms.ModelForm):
    """Formulario para ubicaciones"""
    
    class Meta:
        model = Ubicacion
        fields = ['nombre', 'direccion', 'ciudad', 'estado', 'pais', 
                  'codigo_postal', 'telefono', 'email', 'latitud', 
                  'longitud', 'activo', 'orden']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nombre de la sucursal u oficina'
            }),
            'direccion': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
                'placeholder': 'Dirección completa'
            }),
            'ciudad': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ciudad'
            }),
            'estado': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Estado o provincia'
            }),
            'pais': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'País'
            }),
            'codigo_postal': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'C.P.'
            }),
            'telefono': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+52 ...'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'email@ejemplo.com'
            }),
            'latitud': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': '0.0000001',
                'placeholder': 'Ej: 19.4326'
            }),
            'longitud': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': '0.0000001',
                'placeholder': 'Ej: -99.1332'
            }),
            'activo': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
            'orden': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 0
            })
        }


class MensajeContactoForm(forms.ModelForm):
    """Formulario público de contacto"""
    
    class Meta:
        model = MensajeContacto
        fields = ['nombre', 'email', 'telefono', 'asunto', 'mensaje']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Tu nombre completo'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'tu@email.com'
            }),
            'telefono': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Tu teléfono (opcional)'
            }),
            'asunto': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Asunto del mensaje'
            }),
            'mensaje': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Escribe tu mensaje aquí...'
            })
        }