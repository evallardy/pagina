from .models import ConfiguracionSitio, RedSocial, Ubicacion

def configuracion_global(request):
    """Context processor para hacer disponible la configuración en todos los templates"""
    return {
        'configuracion': ConfiguracionSitio.objects.first(),
        'redes_sociales': RedSocial.objects.filter(activo=True),
        'ubicaciones': Ubicacion.objects.filter(activo=True),
    }
