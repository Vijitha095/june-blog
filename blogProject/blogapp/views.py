from django.shortcuts import render,redirect
from django.views import View
from blogapp.forms import UserRegisterForm,UserLoginForm
from django.contrib.auth.models import User
from django.http import HttpResponse
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
# Create your views here.

class UserRegister(View):
    def get(self,request):
        form=UserRegisterForm()
        return render(request,'user_register.html',{'form':form})
    
    def post(self,request):
        form=UserRegisterForm(request.POST)
        if form.is_valid():
            try:
                User.objects.create_user(**form.cleaned_data)
                messages.success(request,'Registration successful')
                return redirect("login_view")
            except:
                messages.warning(request,"User already exists")
                return redirect('register_view')
        

class UserLogin(View):
    def get(self,request):
        form=UserLoginForm()
        return render(request,'user_register.html',{'form':form})
    def post(self,request):
        uname=request.POST.get("username")
        psw=request.POST.get('password')
        usertype=request.POST.get("usertype")
        res=authenticate(request,username=uname,password=psw)
        if res:
            login(request,res)
            if usertype=="reader":
                messages.success(request,'Login successful')
                return render(request,'reader_home.html')
            else:
                messages.success(request,'Login successful')
                return render(request,'writer_home.html')
        else:
            messages.warning(request,'Invalid username or password')
            return redirect("login_view")
        