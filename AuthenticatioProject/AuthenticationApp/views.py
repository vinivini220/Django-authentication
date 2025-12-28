from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required

# Create your views here.


def home(request):
    return render(request,'home.html')



def signup(request):
    if request.method == 'POST':
        username=request.POST['username']
        password=request.POST['password']


        User.objects.create_user(
            username=username,
            password=password
        )
        return render(request,'login.html')
    

def user_login(request):
    if request.method =='POST':
        username=request.POST['username']
        password=request.POST['password']


        user=authenticate(request,username=username,password=password)


        if user:
            login(request,user)
            return redirect('dashboard')
        else:
            return render(request,'login.html',{'error':'Invalid details'})
    return render(request,'login.html')


@login_required(login_url='login')

def dashboard(request):
    return render(request,'dashboard.html')



def user_logout(request):
    logout(request)
    return redirect('login')