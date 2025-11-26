from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Producto

# ----------------------------------
# Helper para saber si es admin
# ----------------------------------
def es_admin(user):
    return user.is_authenticated and user.is_staff

# ----------------------------------
# LOGIN
# ----------------------------------
def login_view(request):
    if request.user.is_authenticated:
        return redirect('listar_productos')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('listar_productos')
        else:
            messages.error(request, "Usuario o contraseña incorrectos")

    return render(request, 'crud/login.html')
# ----------------------------------
# LOGOUT
# ----------------------------------
def logout_view(request):
    logout(request)
    return redirect('listar_productos')

# ----------------------------------
# LISTAR PRODUCTOS (visible a todos)
# ----------------------------------
def listar_productos(request):
    productos = Producto.objects.all().order_by('-fecha_creacion')
    return render(request, 'crud/listar.html', {
        'productos': productos,
        'es_admin': es_admin(request.user)
    })

# ----------------------------------
# CREAR PRODUCTO (solo admin)
# ----------------------------------
@user_passes_test(es_admin, login_url='login')
def crear_producto(request):
    if request.method == 'POST':
        nombre = request.POST['nombre']
        descripcion = request.POST.get('descripcion', '')
        precio = request.POST['precio']
        stock = request.POST['stock']

        Producto.objects.create(
            nombre=nombre,
            descripcion=descripcion,
            precio=precio,
            stock=stock
        )
        return redirect('listar_productos')

    return render(request, 'crud/crear.html')

# ----------------------------------
# EDITAR PRODUCTO (solo admin)
# ----------------------------------
@user_passes_test(es_admin, login_url='login')
def editar_producto(request, id):
    producto = get_object_or_404(Producto, id=id)
    if request.method == 'POST':
        producto.nombre = request.POST['nombre']
        producto.descripcion = request.POST.get('descripcion', '')
        producto.precio = request.POST['precio']
        producto.stock = request.POST['stock']
        producto.save()
        return redirect('listar_productos')

    return render(request, 'crud/editar.html', {'producto': producto})

# ----------------------------------
# ELIMINAR PRODUCTO (solo admin)
# ----------------------------------
@user_passes_test(es_admin, login_url='login')
def eliminar_producto(request, id):
    producto = get_object_or_404(Producto, id=id)
    producto.delete()
    return redirect('listar_productos')