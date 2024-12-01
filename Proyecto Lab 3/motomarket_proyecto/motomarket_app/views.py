from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import get_user_model
from .models import Moto, InteresMoto
from .forms import LoginForm, MotoForm, RegistroUsuarioForm, UsuarioForm

# Función para verificar si el usuario es superusuario
def is_superuser(user):
    return user.is_superuser

# Vista para la página de inicio
def landing_page(request):
    motos = Moto.objects.all()

    motos_nuevas = Moto.objects.filter(estado='Nueva')
    motos_usadas = Moto.objects.filter(estado='Usada')
    motos_destacadas = Moto.objects.filter(destacada=True)

    if request.user.is_authenticated:
        intereses = InteresMoto.objects.filter(usuario=request.user)
    else:
        intereses = []

    return render(request, 'motos/landing_page.html', {
        'motos': motos,
        'motos_nuevas': motos_nuevas,
        'motos_usadas': motos_usadas,
        'motos_destacadas': motos_destacadas,
        'intereses': intereses,  # Pasar los intereses al contexto
    })
# Vista para iniciar sesión
def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            user = authenticate(request, username=email, password=password)
            if user is not None:
                login(request, user)
                return redirect('landing_page')  # Redirigir a la página de inicio
            else:
                messages.error(request, "Credenciales incorrectas.")
        else:
            messages.error(request, "Por favor, corrige los errores.")
    else:
        form = LoginForm()
    
    return render(request, 'registration/login.html', {'form': form})

# Vista para cerrar sesión
def logout_view(request):
    logout(request)
    return redirect('landing_page')

# Vista para el registro de nuevos usuarios
def registro_view(request):
    if request.method == 'POST':
        form = RegistroUsuarioForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password1'])  
            user.is_staff = False 
            user.is_superuser = False 
            user.save()
            messages.success(request, "Cuenta creada con éxito.")
            return redirect('login')
        else:
            messages.error(request, "Por favor, corrige los errores.")
    else:
        form = RegistroUsuarioForm()
    return render(request, 'registration/register.html', {'form': form})

# Vista del panel de administración, solo accesible para superusuarios
@user_passes_test(is_superuser)
def admin_dashboard(request):
    return render(request, 'Admin/admin_dashboard.html')

# Vista para la lista de motos con búsqueda (para clientes)
def lista_motos_clientes(request):
    query = request.GET.get('q', '')
    if query:
        motos = Moto.objects.filter(marca__icontains=query) | Moto.objects.filter(modelo__icontains=query)
    else:
        motos = Moto.objects.all()

    return render(request, 'motos/lista_motos.html', {
        'motos': motos,
        'query': query
    })

# Vista de lista de motos (solo admin)
@login_required
@user_passes_test(is_superuser)
def lista_motos(request):
    motos = Moto.objects.all()
    return render(request, 'Admin/lista.html', {'motos': motos})

# Vista para agregar una moto (Crear) - solo accesible para admin
@login_required
@user_passes_test(is_superuser)
def agregar_moto(request):
    if request.method == 'POST':
        form = MotoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Moto añadida con éxito.")
            return redirect('lista_motos')
        else:
            messages.error(request, "Por favor, corrija los errores.")
    else:
        form = MotoForm()
    return render(request, 'Admin/crear.html', {'form': form})

# Vista para editar una moto (Actualizar) - solo accesible para admin
@login_required
@user_passes_test(is_superuser)
def editar_moto(request, id):
    moto = get_object_or_404(Moto, id=id)
    
    if request.method == 'POST':
        form = MotoForm(request.POST, request.FILES, instance=moto)
        if form.is_valid():
            form.save()
            messages.success(request, "Moto actualizada con éxito.")
            return redirect('lista_motos')
        else:
            messages.error(request, "Por favor, corrija los errores.")
    else:
        form = MotoForm(instance=moto)
        
    return render(request, 'Admin/editar.html', {'form': form, 'moto': moto})

# Vista para eliminar una moto - solo accesible para admin
@login_required
@user_passes_test(is_superuser)
def eliminar_moto(request, id):
    moto = get_object_or_404(Moto, id=id)
    moto.delete()
    messages.success(request, "Moto eliminada con éxito.")
    return redirect('lista_motos')

# Vista para gestionar usuarios - solo accesible para admin
@login_required
@user_passes_test(is_superuser)
def gestionar_usuarios(request):
    Usuario = get_user_model()  # Obtiene el modelo de usuario personalizado
    usuarios = Usuario.objects.all()
    return render(request, 'Admin/gestionar_usuarios.html', {'usuarios': usuarios})

# Vista para editar un usuario - solo accesible para admin
@login_required
@user_passes_test(is_superuser)
def editar_usuario(request, id):
    usuario = get_object_or_404(get_user_model(), id=id)

    if request.method == 'POST':
        form = UsuarioForm(request.POST, instance=usuario)
        if form.is_valid():
            user = form.save(commit=False)
            # Actualizar la contraseña solo si se proporciona una nueva
            password = form.cleaned_data.get('password')
            if password:
                user.set_password(password)
            user.save()
            messages.success(request, "Usuario actualizado con éxito.")
            return redirect('gestionar_usuarios')
        else:
            messages.error(request, "Hubo un error al actualizar el usuario.")
    else:
        form = UsuarioForm(instance=usuario)

    return render(request, 'Admin/editar_usuario.html', {'form': form, 'usuario': usuario})

# Vista para eliminar un usuario - solo accesible para admin
@login_required
@user_passes_test(is_superuser)
def eliminar_usuario(request, id):
    usuario = get_object_or_404(get_user_model(), id=id)
    usuario.delete()
    messages.success(request, "Usuario eliminado con éxito.")
    return redirect('gestionar_usuarios')

# Vista para mostrar los detalles de una moto (admin)
@login_required
def detalles_moto(request, id):
    moto = get_object_or_404(Moto, id=id)
    return render(request, 'Admin/detalles_admin.html', {'moto': moto})

# Vista para mostrar los detalles de una moto para clientes
def detalles_moto_cliente(request, id):
    moto = get_object_or_404(Moto, id=id)
    return render(request, 'motos/detalles_moto_cliente.html', {'moto': moto})

# Vista para mostrar motos nuevas
def motos_nuevas(request):
    motos = Moto.objects.filter(estado='Nueva')
    return render(request, 'motos/motos_nuevas.html', {'motos': motos})

# Vista para mostrar motos usadas
def motos_usadas(request):
    motos = Moto.objects.filter(estado='Usada')
    return render(request, 'motos/motos_usadas.html', {'motos': motos})

# Vista para manejar el interés de los clientes en una moto
@login_required
def interes_moto(request, id):
    moto = get_object_or_404(Moto, id=id)
    
    if request.method == 'POST':
        nombre_completo = request.POST.get('nombre_completo')
        telefono = request.POST.get('telefono')

        if nombre_completo and telefono:
            interes = InteresMoto(
                moto=moto,
                usuario=request.user,
                nombre=nombre_completo,
                telefono=telefono,
                email=request.user.email,
                username=request.user.username
            )
            interes.save()
            messages.success(request, "Tu interés ha sido registrado con éxito.")
            return redirect('detalles_moto_cliente', id=moto.id)
        else:
            messages.error(request, "Por favor, completa todos los campos.")
    
    return render(request, 'motos/detalles_moto_cliente.html', {'moto': moto})

# Vista para mostrar los clientes interesados
@login_required
@user_passes_test(is_superuser)
def clientes_interesados(request):
    interesados = InteresMoto.objects.all().select_related('moto', 'usuario')
    return render(request, 'Admin/clientes_interesados.html', {'intereses': interesados})
@login_required
def intereses_cliente(request):
    """Vista para mostrar los intereses recientes del usuario autenticado."""
    intereses = InteresMoto.objects.filter(usuario=request.user).select_related('moto')
    return render(request, 'motos/intereses_cliente.html', {'intereses': intereses})
