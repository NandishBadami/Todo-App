from django.shortcuts import render, redirect
from .models import Todo, User
from django.utils import timezone
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages

@login_required(login_url='/login/')
def home(request):
    return render(request, 'To_Do_App/index.html', {'todo_items': Todo.objects.order_by('-added_date')})

@login_required(login_url='/login/')
def add_todo(request):
    content = request.POST['content']
    Todo.objects.create(user=request.user, text=content, added_date = timezone.now())
    return redirect('/')

@login_required(login_url='/login/')
def delete_todo(request, todo_id):
    Todo.objects.get(id=todo_id).delete()
    return redirect('/')

def sign_up(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']
        if password != confirm_password:
            messages.error(request, "Passwords dosen't match!")
            return redirect('sign_up')
        elif User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return redirect('sign_up')
        user = User.objects.create(username=username)
        user.set_password(password)
        user.save()
        login(request, user)
        return redirect('/')
    return render(request, 'To_Do_App/sign_up.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(username=username, password=password)
        if user:
            login(request, user)
            return redirect('/')
        messages.error(request, "Invalid Username/password")
        return redirect('login')
    return render(request, 'To_Do_App/login.html')

@login_required(login_url='/login/')
def logoutt(request):
    logout(request)
    return redirect('login')