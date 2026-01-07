from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, FormView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.shortcuts import redirect, get_object_or_404
from django.contrib import messages
from .models import (ContenidoCapacitacion, ConfiguracionSitio, RedSocial, 
                     Ubicacion, MensajeContacto)
from .forms import (ContenidoCapacitacionForm, ConfiguracionSitioForm, 
                    RedSocialForm, UbicacionForm, MensajeContactoForm)

# Vistas públicas
class IndexView(ListView):
    """Vista basada en clase para mostrar todos los contenidos activos"""
    model = ContenidoCapacitacion
    template_name = 'capacitacion/index.html'
    context_object_name = 'contenidos'
    
    def get_queryset(self):
        return ContenidoCapacitacion.objects.filter(activo=True)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['ubicaciones'] = Ubicacion.objects.filter(activo=True)
        context['redes_sociales'] = RedSocial.objects.filter(activo=True)
        context['configuracion'] = ConfiguracionSitio.objects.first()
        return context

class DetalleView(DetailView):
    """Vista basada en clase para mostrar el detalle de un contenido"""
    model = ContenidoCapacitacion
    template_name = 'capacitacion/detalle.html'
    context_object_name = 'contenido'
    
    def get_queryset(self):
        return ContenidoCapacitacion.objects.filter(activo=True)
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['ubicaciones'] = Ubicacion.objects.filter(activo=True)
        context['redes_sociales'] = RedSocial.objects.filter(activo=True)
        context['configuracion'] = ConfiguracionSitio.objects.first()
        return context

class ContactoView(FormView):
    """Vista para el formulario de contacto"""
    form_class = MensajeContactoForm
    template_name = 'capacitacion/contacto.html'
    success_url = reverse_lazy('capacitacion:contacto_exito')
    
    def form_valid(self, form):
        form.save()
        messages.success(self.request, '¡Mensaje enviado exitosamente! Nos pondremos en contacto contigo pronto.')
        return super().form_valid(form)

# Panel de Gestión - Contenidos
class GestionContenidosView(LoginRequiredMixin, ListView):
    """Vista para listar todos los contenidos (panel de gestión)"""
    model = ContenidoCapacitacion
    template_name = 'capacitacion/gestion/contenidos_list.html'
    context_object_name = 'contenidos'
    login_url = '/login/'

class ContenidoCreateView(LoginRequiredMixin, CreateView):
    """Vista para crear nuevo contenido"""
    model = ContenidoCapacitacion
    form_class = ContenidoCapacitacionForm
    template_name = 'capacitacion/gestion/contenido_form.html'
    success_url = reverse_lazy('capacitacion:gestion_contenidos')
    login_url = '/login/'
    
    def form_valid(self, form):
        messages.success(self.request, 'Contenido creado exitosamente.')
        return super().form_valid(form)

class ContenidoUpdateView(LoginRequiredMixin, UpdateView):
    """Vista para editar contenido"""
    model = ContenidoCapacitacion
    form_class = ContenidoCapacitacionForm
    template_name = 'capacitacion/gestion/contenido_form.html'
    success_url = reverse_lazy('capacitacion:gestion_contenidos')
    login_url = '/login/'
    
    def form_valid(self, form):
        messages.success(self.request, 'Contenido actualizado exitosamente.')
        return super().form_valid(form)

class ContenidoDeleteView(LoginRequiredMixin, DeleteView):
    """Vista para eliminar contenido"""
    model = ContenidoCapacitacion
    template_name = 'capacitacion/gestion/contenido_confirm_delete.html'
    success_url = reverse_lazy('capacitacion:gestion_contenidos')
    login_url = '/login/'
    
    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Contenido eliminado exitosamente.')
        return super().delete(request, *args, **kwargs)

# Panel de Gestión - Configuración del Sitio
class ConfiguracionSitioView(LoginRequiredMixin, UpdateView):
    """Vista para editar la configuración del sitio"""
    model = ConfiguracionSitio
    form_class = ConfiguracionSitioForm
    template_name = 'capacitacion/gestion/configuracion_form.html'
    success_url = reverse_lazy('capacitacion:gestion_configuracion')
    login_url = '/login/'
    
    def get_object(self, queryset=None):
        obj, created = ConfiguracionSitio.objects.get_or_create(pk=1)
        return obj
    
    def form_valid(self, form):
        messages.success(self.request, 'Configuración actualizada exitosamente.')
        return super().form_valid(form)

# Panel de Gestión - Redes Sociales
class GestionRedesSocialesView(LoginRequiredMixin, ListView):
    """Vista para listar redes sociales"""
    model = RedSocial
    template_name = 'capacitacion/gestion/redes_sociales_list.html'
    context_object_name = 'redes'
    login_url = '/login/'

class RedSocialCreateView(LoginRequiredMixin, CreateView):
    """Vista para crear red social"""
    model = RedSocial
    form_class = RedSocialForm
    template_name = 'capacitacion/gestion/red_social_form.html'
    success_url = reverse_lazy('capacitacion:gestion_redes')
    login_url = '/login/'
    
    def form_valid(self, form):
        messages.success(self.request, 'Red social agregada exitosamente.')
        return super().form_valid(form)

class RedSocialUpdateView(LoginRequiredMixin, UpdateView):
    """Vista para editar red social"""
    model = RedSocial
    form_class = RedSocialForm
    template_name = 'capacitacion/gestion/red_social_form.html'
    success_url = reverse_lazy('capacitacion:gestion_redes')
    login_url = '/login/'
    
    def form_valid(self, form):
        messages.success(self.request, 'Red social actualizada exitosamente.')
        return super().form_valid(form)

class RedSocialDeleteView(LoginRequiredMixin, DeleteView):
    """Vista para eliminar red social"""
    model = RedSocial
    template_name = 'capacitacion/gestion/red_social_confirm_delete.html'
    success_url = reverse_lazy('capacitacion:gestion_redes')
    login_url = '/login/'
    
    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Red social eliminada exitosamente.')
        return super().delete(request, *args, **kwargs)

# Panel de Gestión - Ubicaciones
class GestionUbicacionesView(LoginRequiredMixin, ListView):
    """Vista para listar ubicaciones"""
    model = Ubicacion
    template_name = 'capacitacion/gestion/ubicaciones_list.html'
    context_object_name = 'ubicaciones'
    login_url = '/login/'

class UbicacionCreateView(LoginRequiredMixin, CreateView):
    """Vista para crear ubicación"""
    model = Ubicacion
    form_class = UbicacionForm
    template_name = 'capacitacion/gestion/ubicacion_form.html'
    success_url = reverse_lazy('capacitacion:gestion_ubicaciones')
    login_url = '/login/'
    
    def form_valid(self, form):
        messages.success(self.request, 'Ubicación agregada exitosamente.')
        return super().form_valid(form)

class UbicacionUpdateView(LoginRequiredMixin, UpdateView):
    """Vista para editar ubicación"""
    model = Ubicacion
    form_class = UbicacionForm
    template_name = 'capacitacion/gestion/ubicacion_form.html'
    success_url = reverse_lazy('capacitacion:gestion_ubicaciones')
    login_url = '/login/'
    
    def form_valid(self, form):
        messages.success(self.request, 'Ubicación actualizada exitosamente.')
        return super().form_valid(form)

class UbicacionDeleteView(LoginRequiredMixin, DeleteView):
    """Vista para eliminar ubicación"""
    model = Ubicacion
    template_name = 'capacitacion/gestion/ubicacion_confirm_delete.html'
    success_url = reverse_lazy('capacitacion:gestion_ubicaciones')
    login_url = '/login/'
    
    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Ubicación eliminada exitosamente.')
        return super().delete(request, *args, **kwargs)

# Panel de Gestión - Mensajes de Contacto
class GestionMensajesView(LoginRequiredMixin, ListView):
    """Vista para listar mensajes de contacto"""
    model = MensajeContacto
    template_name = 'capacitacion/gestion/mensajes_list.html'
    context_object_name = 'mensajes'
    paginate_by = 20
    login_url = '/login/'
    
    def get_queryset(self):
        return MensajeContacto.objects.all().order_by('-fecha_envio')

class MensajeDetalleView(LoginRequiredMixin, DetailView):
    """Vista para ver detalle de mensaje y marcarlo como leído"""
    model = MensajeContacto
    template_name = 'capacitacion/gestion/mensaje_detalle.html'
    context_object_name = 'mensaje'
    login_url = '/login/'
    
    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        if not obj.leido:
            obj.leido = True
            obj.save()
        return obj

# Dashboard principal
class DashboardView(LoginRequiredMixin, ListView):
    """Dashboard principal del panel de gestión"""
    model = ContenidoCapacitacion
    template_name = 'capacitacion/gestion/dashboard.html'
    context_object_name = 'contenidos_recientes'
    login_url = '/login/'
    
    def get_queryset(self):
        return ContenidoCapacitacion.objects.all()[:5]
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_contenidos'] = ContenidoCapacitacion.objects.count()
        context['contenidos_activos'] = ContenidoCapacitacion.objects.filter(activo=True).count()
        context['mensajes_nuevos'] = MensajeContacto.objects.filter(leido=False).count()
        context['total_ubicaciones'] = Ubicacion.objects.filter(activo=True).count()
        context['redes_sociales'] = RedSocial.objects.filter(activo=True).count()
        return context
