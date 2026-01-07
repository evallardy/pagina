from django.db import models

class ContenidoCapacitacion(models.Model):
    """Modelo para gestionar el contenido de capacitación con imágenes y textos"""
    
    titulo = models.CharField(max_length=200, verbose_name="Título")
    imagen = models.ImageField(upload_to='capacitacion/', verbose_name="Imagen")
    texto_corto = models.CharField(max_length=500, verbose_name="Texto Corto", 
                                   help_text="Descripción breve para vista previa")
    texto_largo = models.TextField(verbose_name="Texto Largo", 
                                   help_text="Descripción completa del contenido")
    orden = models.IntegerField(default=0, verbose_name="Orden de visualización",
                                help_text="Orden en que aparecerá en la página")
    activo = models.BooleanField(default=True, verbose_name="Activo",
                                 help_text="Si está marcado, se mostrará en la página")
    fecha_creacion = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de creación")
    fecha_modificacion = models.DateTimeField(auto_now=True, verbose_name="Última modificación")
    
    class Meta:
        verbose_name = "Contenido de Capacitación"
        verbose_name_plural = "Contenidos de Capacitación"
        ordering = ['orden', '-fecha_creacion']
    
    def __str__(self):
        return self.titulo


class ConfiguracionSitio(models.Model):
    """Configuración general del sitio"""
    
    nombre_sitio = models.CharField(max_length=200, default="CapacitaciónPro", blank=True)
    eslogan = models.CharField(max_length=500, blank=True)
    descripcion = models.TextField(blank=True)
    logo = models.ImageField(upload_to='configuracion/', blank=True, null=True)
    email_contacto = models.EmailField()
    telefono = models.CharField(max_length=50)
    direccion = models.TextField(blank=True)
    fecha_modificacion = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Configuración del Sitio"
        verbose_name_plural = "Configuración del Sitio"
    
    def __str__(self):
        return self.nombre_sitio or "Configuración del Sitio"


class RedSocial(models.Model):
    """Redes sociales de la empresa"""
    
    REDES_CHOICES = [
        ('facebook', 'Facebook'),
        ('instagram', 'Instagram'),
        ('linkedin', 'LinkedIn'),
        ('twitter', 'Twitter'),
        ('youtube', 'YouTube'),
        ('tiktok', 'TikTok'),
        ('whatsapp', 'WhatsApp'),
    ]
    
    nombre = models.CharField(max_length=50, choices=REDES_CHOICES)
    url = models.URLField(verbose_name="URL")
    activo = models.BooleanField(default=True)
    orden = models.IntegerField(default=0)
    
    class Meta:
        verbose_name = "Red Social"
        verbose_name_plural = "Redes Sociales"
        ordering = ['orden', 'nombre']
    
    def __str__(self):
        return f"{self.get_nombre_display()}"


class Ubicacion(models.Model):
    """Ubicaciones de la empresa"""
    
    nombre = models.CharField(max_length=200, verbose_name="Nombre de la ubicación")
    direccion = models.TextField(verbose_name="Dirección completa")
    ciudad = models.CharField(max_length=100)
    estado = models.CharField(max_length=100, blank=True)
    pais = models.CharField(max_length=100)
    codigo_postal = models.CharField(max_length=20, blank=True)
    telefono = models.CharField(max_length=50, blank=True)
    email = models.EmailField(blank=True)
    latitud = models.DecimalField(max_digits=10, decimal_places=7, 
                                  help_text="Latitud para mostrar en el mapa")
    longitud = models.DecimalField(max_digits=10, decimal_places=7,
                                   help_text="Longitud para mostrar en el mapa")
    activo = models.BooleanField(default=True)
    orden = models.IntegerField(default=0)
    
    class Meta:
        verbose_name = "Ubicación"
        verbose_name_plural = "Ubicaciones"
        ordering = ['orden', 'nombre']
    
    def __str__(self):
        return f"{self.nombre} - {self.ciudad}, {self.pais}"


class MensajeContacto(models.Model):
    """Mensajes de contacto recibidos"""
    
    nombre = models.CharField(max_length=200)
    email = models.EmailField()
    telefono = models.CharField(max_length=50, blank=True)
    asunto = models.CharField(max_length=200)
    mensaje = models.TextField()
    fecha_envio = models.DateTimeField(auto_now_add=True)
    leido = models.BooleanField(default=False)
    
    class Meta:
        verbose_name = "Mensaje de Contacto"
        verbose_name_plural = "Mensajes de Contacto"
        ordering = ['-fecha_envio']
    
    def __str__(self):
        return f"{self.nombre} - {self.asunto} ({self.fecha_envio.strftime('%d/%m/%Y')})"
