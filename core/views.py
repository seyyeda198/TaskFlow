
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

from .forms import SignUpForm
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
def dashboard(request):
    user_tasks = Task.objects.filter(user=request.user)

    context = {
        'total_tasks': user_tasks.count(),
        'pending_tasks': user_tasks.filter(status='Pending').count(),
        'completed_tasks': user_tasks.filter(status='Done').count(),
        'high_priority_tasks': user_tasks.filter(priority='High').count(),
    }

    return render(request, 'core/dashboard.html', context)
