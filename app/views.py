from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login,logout
from .forms import registerForm
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
# Create your views here.

def sample(request):
    return HttpResponse('<h1>Hello Sai</h1>')

@login_required
def dashboard(request):
    return render(request, 'dashboard.html')

def register(request):
    if request.method == 'POST':
        form = registerForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])  # encrypt password
            user.save()
            return redirect('login')
    else:
        form = registerForm()

    return render(request, 'register.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)   # session created
            return redirect('dashboard')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})

    return render(request, 'login.html')

def user_logout(request):
    logout(request)
    return redirect('login')





