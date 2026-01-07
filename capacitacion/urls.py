from django.urls import path
from django.contrib.auth import views as auth_views
from django.shortcuts import render
from . import views

app_name = 'capacitacion'

urlpatterns = [
    # Vistas públicas
    path('', views.IndexView.as_view(), name='index'),
    path('detalle/<int:pk>/', views.DetalleView.as_view(), name='detalle'),
    path('contacto/', views.ContactoView.as_view(), name='contacto'),
    path('contacto/exito/', lambda request: render(request, 'capacitacion/contacto_exito.html'), name='contacto_exito'),
    
    # Dashboard
    path('gestion/', views.DashboardView.as_view(), name='dashboard'),
    
    # Gestión de Contenidos
    path('gestion/contenidos/', views.GestionContenidosView.as_view(), name='gestion_contenidos'),
    path('gestion/contenidos/crear/', views.ContenidoCreateView.as_view(), name='contenido_crear'),
    path('gestion/contenidos/<int:pk>/editar/', views.ContenidoUpdateView.as_view(), name='contenido_editar'),
    path('gestion/contenidos/<int:pk>/eliminar/', views.ContenidoDeleteView.as_view(), name='contenido_eliminar'),
    
    # Gestión de Configuración
    path('gestion/configuracion/', views.ConfiguracionSitioView.as_view(), name='gestion_configuracion'),
    
    # Gestión de Redes Sociales
    path('gestion/redes-sociales/', views.GestionRedesSocialesView.as_view(), name='gestion_redes'),
    path('gestion/redes-sociales/crear/', views.RedSocialCreateView.as_view(), name='red_social_crear'),
    path('gestion/redes-sociales/<int:pk>/editar/', views.RedSocialUpdateView.as_view(), name='red_social_editar'),
    path('gestion/redes-sociales/<int:pk>/eliminar/', views.RedSocialDeleteView.as_view(), name='red_social_eliminar'),
    
    # Gestión de Ubicaciones
    path('gestion/ubicaciones/', views.GestionUbicacionesView.as_view(), name='gestion_ubicaciones'),
    path('gestion/ubicaciones/crear/', views.UbicacionCreateView.as_view(), name='ubicacion_crear'),
    path('gestion/ubicaciones/<int:pk>/editar/', views.UbicacionUpdateView.as_view(), name='ubicacion_editar'),
    path('gestion/ubicaciones/<int:pk>/eliminar/', views.UbicacionDeleteView.as_view(), name='ubicacion_eliminar'),
    
    # Gestión de Mensajes
    path('gestion/mensajes/', views.GestionMensajesView.as_view(), name='gestion_mensajes'),
    path('gestion/mensajes/<int:pk>/', views.MensajeDetalleView.as_view(), name='mensaje_detalle'),
]