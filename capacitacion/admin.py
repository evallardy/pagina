from django.contrib import admin
from .models import ContenidoCapacitacion

@admin.register(ContenidoCapacitacion)
class ContenidoCapacitacionAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'texto_corto', 'orden', 'activo', 'fecha_creacion']
    list_filter = ['activo', 'fecha_creacion']
    search_fields = ['titulo', 'texto_corto', 'texto_largo']
    list_editable = ['orden', 'activo']
    readonly_fields = ['fecha_creacion', 'fecha_modificacion']
    
    fieldsets = (
        ('Información Principal', {
            'fields': ('titulo', 'imagen', 'orden', 'activo')
        }),
        ('Contenido', {
            'fields': ('texto_corto', 'texto_largo')
        }),
        ('Fechas', {
            'fields': ('fecha_creacion', 'fecha_modificacion'),
            'classes': ('collapse',)
        }),
    )
