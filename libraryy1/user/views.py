from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.template.context_processors import request
from django.views import View
from pyexpat.errors import messages
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from user.forms import SignupForm
from django.contrib.auth import logout

from user.forms import LoginForm


# Create your views here.
class Register(View):
    def post(self,request):
        form_instance=SignupForm(request.POST)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('book:home')
    def get(self,request):
        form_instance=SignupForm()
        context={'form':form_instance}
        return render(request,'register.html',context)

class Userlogin(View):
    def post(self,request):
        form_instance = LoginForm(request.POST)
        if form_instance.is_valid():
            u=form_instance.cleaned_data['username']
            p = form_instance.cleaned_data['password']
            user=authenticate(username=u,password=p)
            if user:
                login(request,user)
                return redirect('book:home')
            else:
                messages.error(request,"invalid user")
                return render(request,'login page.html',{'form':form_instance})


    def get(self,request):
        form_instance=LoginForm()
        context={'form':form_instance}
        return render(request,'login page.html',context)

class Userlogout(View):
    def get(self, request):
        logout(request)
        return redirect('user:login page')
