from django.contrib import admin
from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
from django.contrib.auth.decorators import login_required
from motomarket_app.views import (
    admin_dashboard,
    eliminar_moto,
    intereses_cliente,
    lista_motos,
    agregar_moto,
    gestionar_usuarios,
    editar_usuario,
    eliminar_usuario,
    landing_page,
    login_view,
    logout_view,
    clientes_interesados,
    registro_view,
    detalles_moto,
    editar_moto,
    lista_motos_clientes,
    detalles_moto_cliente,
    motos_nuevas,
    motos_usadas,
    interes_moto  
)

urlpatterns = [
    # Ruta para la página de inicio 
    path('', landing_page, name='landing_page'),

    # Ruta para iniciar sesión
    path('login/', login_view, name='login'),

    # Ruta para registrar un nuevo usuario
    path('registro/', registro_view, name='registro'),

    # Ruta para cerrar sesión
    path('logout/', logout_view, name='logout'),

    # Ruta para la vista de administración (dashboard del admin), protegida por login
    path('admin/dashboard/', login_required(admin_dashboard), name='admin_dashboard'),

    # Rutas de administración de motos, protegidas por login y por permisos de admin
    path('admin/motos/', login_required(lista_motos), name='lista_motos'),  
    path('admin/motos/crear/', login_required(agregar_moto), name='agregar_moto'),  
    path('admin/motos/editar/<int:id>/', login_required(editar_moto), name='editar_moto'),  
    path('admin/motos/detalles/<int:id>/', login_required(detalles_moto), name='detalles_moto'),  
    path('admin/motos/eliminar/<int:id>/', login_required(eliminar_moto), name='eliminar_moto'), 

    # Rutas para gestionar usuarios, protegidas por login y por permisos de admin
    path('admin/usuarios/', login_required(gestionar_usuarios), name='gestionar_usuarios'),
    path('admin/usuarios/editar/<int:id>/', login_required(editar_usuario), name='editar_usuario'),
    path('admin/usuarios/eliminar/<int:id>/', login_required(eliminar_usuario), name='eliminar_usuario'),
    path('admin/clientes_interesados/', clientes_interesados, name='clientes_interesados'),

    # Ruta para la vista de los clientes (lista de motos para clientes)
    path('motos/', lista_motos_clientes, name='lista_motos_clientes'),  
    path('motos/<int:id>/', detalles_moto_cliente, name='detalles_moto_cliente'),  
    # Agrega esta ruta en la sección correspondiente
    path('motos/intereses/', intereses_cliente, name='intereses_cliente'),

    # Rutas de motos por tipo
    path('motos/motos_nuevas/', motos_nuevas, name='motos_nuevas'),
    path('motos/motos_usadas/', motos_usadas, name='motos_usadas'),

    # Nueva ruta para procesar el interés en una moto
    path('motos/interes/<int:id>/', interes_moto, name='interes_moto'),  

    # Ruta para la vista de administración de Django (panel predeterminado de Django)
    path('admin/', admin.site.urls),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
