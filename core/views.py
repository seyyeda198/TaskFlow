
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_POST
from .forms import SignUpForm, TaskForm
from .models import Task


def home(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    return redirect('signup')


def signup(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = SignUpForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Account created successfully! Please login.'
            )
            return redirect('login')
    else:
        form = SignUpForm()

    return render(request, 'core/signup.html', {'form': form})


def user_login(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = AuthenticationForm()

    return render(request, 'core/login.html', {'form': form})


@require_POST
def user_logout(request):
    logout(request)
    return redirect('login')


@login_required
@never_cache
def dashboard(request):
    user_tasks = Task.objects.filter(user=request.user)

    context = {
        'total_tasks': user_tasks.count(),
        'pending_tasks': user_tasks.filter(
            status='Pending'
        ).count(),
        'completed_tasks': user_tasks.filter(
            status='Done'
        ).count(),
        'high_priority_tasks': user_tasks.filter(
            priority='High'
        ).count(),
        'recent_tasks': user_tasks.order_by(
            '-created_at'
        )[:5],
    }

    return render(request, 'core/dashboard.html', context)


@login_required
@never_cache
def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)

        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()

            messages.success(request, 'Task created successfully!')
            return redirect('task_list')

    else:
        form = TaskForm()

    return render(request, 'core/task_form.html', {'form': form})


@login_required
@never_cache
def task_list(request):
    tasks = Task.objects.filter(user=request.user).order_by('-created_at')

    return render(request, 'core/task_list.html', {
        'tasks': tasks
    })


@login_required
@never_cache
def task_edit(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)

    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)

        if form.is_valid():
            form.save()
            messages.success(request, 'Task updated successfully!')
            return redirect('task_list')
    else:
        form = TaskForm(instance=task)

    return render(request, 'core/task_form.html', {
        'form': form,
        'edit_mode': True
    })


@login_required 
@never_cache
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)

    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Task deleted successfully!')

    return redirect('task_list')

@login_required
@never_cache
@require_POST
def task_complete(request, pk):

    task = get_object_or_404(
        Task,
        pk=pk,
        user=request.user
    )

    task.status = 'Done'
    task.save()

    messages.success(request, 'Task marked as completed!')

    return redirect('task_list')