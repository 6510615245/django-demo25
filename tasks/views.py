from django.shortcuts import render
from django import forms
from django.http import HttpResponseRedirect
from django.urls import reverse

tasks = ['task1' , 'task2', 'task3']
# Create your views here.
def index(request):
    return render(request, "tasks/index.html", {"tasks": tasks})

def add(request):
    if request.method == 'POST'
    task = request.POST.get('task')
    
    return render(request, "tasks/add.html")