
from django.shortcuts import render, redirect
from .forms import TaskForm


def home(request):
    return render(request, 'tasks/home.html')


def add_task(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)

        if form.is_valid():
            return redirect('success')

    else:
        form = TaskForm()

    return render(request, 'tasks/add_task.html', {'form': form})


def success(request):
    return render(request, 'tasks/success.html')
