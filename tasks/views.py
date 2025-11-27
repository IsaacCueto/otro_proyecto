from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .models import Task

def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if password1 != password2:
            messages.error(request, 'Las contraseñas no coinciden')
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Ese usuario ya existe')
            return redirect('register')

        user = User.objects.create_user(username=username, password=password1)
        messages.success(request, 'Usuario creado. Ahora puedes iniciar sesión.')
        return redirect('login')

    return render(request, 'tasks/register.html')

def home(request):
    # Si está logueado, mándalo directo a las tareas
    if request.user.is_authenticated:
        return redirect('task_list')
    return render(request, 'tasks/home.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('task_list')
        else:
            messages.error(request, 'Usuario o contraseña incorrectos')
            return redirect('login')

    return render(request, 'tasks/login.html')

def logout_view(request):
    logout(request)
    return redirect('home')

@login_required
def task_list(request):
    tasks = Task.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'tasks/task_list.html', {'tasks': tasks})


@login_required
def task_create(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description', '')

        Task.objects.create(
            user=request.user,
            title=title,
            description=description
        )
        return redirect('task_list')

    return render(request, 'tasks/task_form.html', {'action': 'Crear'})

@login_required
def task_edit(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)

    if request.method == 'POST':
        task.title = request.POST.get('title')
        task.description = request.POST.get('description', '')
        task.save()
        return redirect('task_list')

    return render(request, 'tasks/task_form.html', {'action': 'Editar', 'task': task})

@login_required
def task_delete(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)

    if request.method == 'POST':
        task.delete()
        return redirect('task_list')

    return render(request, 'tasks/task_confirm_delete.html', {'task': task})

@login_required
def task_toggle_complete(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    task.completed = not task.completed
    task.save()
    return redirect('task_list')

from .utils import obtener_recursos
from .models import Task, TaskResource

@login_required
def task_recursos(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    recursos = obtener_recursos()

    if request.method == "POST":
        recurso_id = request.POST.get("recurso_id")
        recurso_nombre = request.POST.get("recurso_nombre")

        TaskResource.objects.create(
            task=task,
            external_id=recurso_id,
            name=recurso_nombre
        )

        return redirect('task_list')

    return render(request, 'tasks/task_recursos.html', {
        'task': task,
        'recursos': recursos
    })
