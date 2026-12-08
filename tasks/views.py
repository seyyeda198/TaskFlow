
from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return render(request, 'tasks/home.html')

def add_task(request):
    if request.method == 'POST':
        return HttpResponse("Task form submitted successfully")

    return render(request, 'tasks/add_task.html')
