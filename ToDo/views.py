from django.shortcuts import render, redirect
from .models import Task
from .forms import TaskForm, EditForm, RegisterForm
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required
def listTask(request):
    task = Task.objects.filter(user=request.user)
    return render(request,'to_do.html',{'task':task})
@login_required
def create_form(request):
    if request.method =="POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            return redirect('listTask')
    else:
        form = TaskForm()
    return render(request, 'add_task.html', {'form':form}) 
@login_required
def toggle_status(request,task_id):
    task = Task.objects.get(id=task_id, user=request.user)
    task.completed= not task.completed
    task.save()
    return redirect('listTask')  
@login_required
def delete_task(request,task_id):
    task = Task.objects.get(id=task_id, user=request.user)
    task.delete()
    return redirect('listTask')
@login_required
def edit_task(request,task_id):
    task = Task.objects.get(id=task_id, user=request.user)
    if request.method == "POST":
        form = EditForm(request.POST, instance=task)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            return redirect('listTask')
    else:
        form = EditForm(instance=task)
    return render(request, 'edit_task.html', {'form':form}) 
@login_required
def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form':form})
    