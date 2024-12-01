from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Usuario, Moto, CategoriaMoto, Comentario, Transaccion, Favorito

class UsuarioAdmin(UserAdmin):
    fieldsets = (
        (None, {'fields': ('username', 'email', 'password')}),
        (('Información Personal'), {'fields': ('first_name', 'last_name', 'telefono', 'direccion', 'fecha_nacimiento', 'imagen_perfil')}),
        (('Permisos'), {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        (('Fechas Importantes'), {'fields': ('last_login', 'date_joined')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'username', 'password1', 'password2'),
        }),
    )
    list_display = ('email', 'username', 'first_name', 'last_name', 'is_staff')
    search_fields = ('email', 'username', 'first_name', 'last_name')
    ordering = ('email',)

admin.site.register(Usuario, UsuarioAdmin)
admin.site.register(Moto)
admin.site.register(CategoriaMoto)
admin.site.register(Comentario)
admin.site.register(Transaccion)
admin.site.register(Favorito)
