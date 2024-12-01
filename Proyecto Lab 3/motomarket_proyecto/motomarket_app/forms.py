from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
from .models import CategoriaMoto, Moto

# Formulario para el registro de usuarios
class RegistroUsuarioForm(UserCreationForm):
    fecha_nacimiento = forms.DateField(required=False)
    telefono = forms.CharField(max_length=15, required=False)
    direccion = forms.CharField(widget=forms.Textarea, required=False)
    imagen_perfil = forms.ImageField(required=False)

    class Meta:
        model = get_user_model()  # Usamos el modelo de usuario personalizado
        fields = ('email', 'username', 'fecha_nacimiento', 'telefono', 'direccion', 'imagen_perfil')

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if get_user_model().objects.filter(email=email).exists():  # Aquí usamos get_user_model() para obtener el modelo
            raise forms.ValidationError("Este correo electrónico ya está registrado.")
        return email


# Formulario de inicio de sesión (modificado para usar correo electrónico en lugar de nombre de usuario)
class LoginForm(forms.Form):
    email = forms.EmailField(max_length=255, widget=forms.EmailInput(attrs={'class': 'form-control'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control'}))

    def clean_email(self):
        email = self.cleaned_data['email']
        Usuario = get_user_model() 
        try:
            user = Usuario.objects.get(email=email)  
        except Usuario.DoesNotExist:
            raise forms.ValidationError("El correo electrónico no está registrado.")
        return email


# Formulario para crear o editar motos
class MotoForm(forms.ModelForm):
    class Meta:
        model = Moto
        fields = ['categoria', 'marca', 'referencia', 'modelo', 'precio', 'descripcion', 'imagenes', 'estado', 'destacada']
        widgets = {
            'categoria': forms.Select(attrs={'class': 'form-select'}),
            'marca': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Marca'}),
            'referencia': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Referencia'}),
            'modelo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Modelo/Año'}),
            'precio': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Precio'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Descripción'}),
            'imagenes': forms.FileInput(attrs={'class': 'form-control-file'}),
            'estado': forms.Select(attrs={'class': 'form-select'}),
            'destacada': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

    def __init__(self, *args, **kwargs):
        super(MotoForm, self).__init__(*args, **kwargs)
        self.fields['categoria'].queryset = CategoriaMoto.objects.all()


# Formulario para editar usuarios (gestión de roles, etc.)
class UsuarioForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Nueva Contraseña'}), required=False)
    confirm_password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Confirmar Contraseña'}), required=False)

    class Meta:
        model = get_user_model()  # Usamos el modelo de usuario personalizado
        fields = ['username', 'email', 'first_name', 'last_name', 'is_staff', 'is_superuser', 'password']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'is_staff': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'is_superuser': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        # Validación de contraseñas
        if password and confirm_password and password != confirm_password:
            raise forms.ValidationError("Las contraseñas no coinciden.")
        
        return cleaned_data
