from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _


class Usuario(AbstractUser):
    telefono = models.CharField(max_length=15, blank=True, null=True)  
    direccion = models.TextField(blank=True, null=True)  
    fecha_nacimiento = models.DateField(blank=True, null=True)  
    imagen_perfil = models.ImageField(upload_to="perfiles/", blank=True, null=True)  
    email = models.EmailField(unique=True)  

    
    USERNAME_FIELD = "email"  
    REQUIRED_FIELDS = ["username", "first_name", "last_name"]  

    def __str__(self):
        return self.email



class CategoriaMoto(models.Model):
    nombre = models.CharField(max_length=50, choices=[ 
        ('Deportiva', 'Deportiva'),
        ('Naked', 'Naked'),
        ('Touring', 'Touring'),
        ('Scooter', 'Scooter'),
        ('Custom', 'Custom'),
    ])

    def __str__(self):
        return self.nombre



class Moto(models.Model):
    categoria = models.ForeignKey(CategoriaMoto, on_delete=models.SET_NULL, null=True, blank=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2)  
    imagenes = models.ImageField(upload_to='motos/', blank=True, null=True)  
    estado = models.CharField(max_length=50, choices=[('Nueva', 'Nueva'), ('Usada', 'Usada')])  
    fecha_publicacion = models.DateTimeField(auto_now_add=True) 
    marca = models.CharField(max_length=100, default='Sin marca')  
    referencia = models.CharField(max_length=100, default='Sin Referencia')  
    modelo = models.CharField(max_length=100, default='Sin Modelo') 
    descripcion = models.TextField(blank=True, null=True)  
    destacada = models.BooleanField(default=False)  

    def __str__(self):
        return f"{self.marca} - {self.referencia} - {self.modelo} - {self.estado}"


# Modelo para los comentarios sobre las motos
class Comentario(models.Model):
    moto = models.ForeignKey(Moto, on_delete=models.CASCADE, related_name='comentarios')
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='comentarios')
    contenido = models.TextField() 
    fecha_creacion = models.DateTimeField(auto_now_add=True)  

    def __str__(self):
        return f"Comentario de {self.usuario.username} en {self.moto.referencia}"


# Modelo para las transacciones realizadas por los usuarios
class Transaccion(models.Model):
    comprador = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='compras')
    moto = models.ForeignKey(Moto, on_delete=models.CASCADE, related_name='transacciones')
    precio_final = models.DecimalField(max_digits=10, decimal_places=2)  
    fecha_transaccion = models.DateTimeField(auto_now_add=True)  

    def __str__(self):
        return f"Compra de {self.moto.referencia} por {self.comprador.username}"


# Modelo para los favoritos de los usuarios
class Favorito(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='favoritos')
    moto = models.ForeignKey(Moto, on_delete=models.CASCADE, related_name='favoritos')
    fecha = models.DateTimeField(auto_now_add=True)  

    def __str__(self):
        return f"{self.usuario.username} - {self.moto.referencia}"


# Modelo para registrar el interés de los clientes en una moto
class InteresMoto(models.Model):
    moto = models.ForeignKey(Moto, on_delete=models.CASCADE)
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=200)
    telefono = models.CharField(max_length=20)
    email = models.EmailField()
    username = models.CharField(max_length=100)
    fecha_interes = models.DateTimeField(auto_now_add=True)  