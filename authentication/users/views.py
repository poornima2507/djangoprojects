
from django.shortcuts import render, redirect
from django.views import View

# from authentication.users.forms import SignupForm
from users.forms import SignupForm
from users.forms import LoginForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login,authenticate
from django.contrib import messages
from django.contrib.auth import logout

# Create your views here.

class Home(View):
    def get(self,request):
        return render(request,'home.html')

class Register(View):
    def post(self, request):
        form_instance = SignupForm(request.POST)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('login')
        # if form is not valid, show the form again with errors
        # context = {'form': form_instance}
        # return render(request, 'register.html', context)

        else:
            print("error")
            return render(request, 'register.html', {'form':form_instance})

    def get(self,request):
        form_instance=SignupForm()
        context={'form':form_instance}
        return render(request,'register.html',context)

class Userlogin(View):
    def post(self, request):
        form_instance = LoginForm(request.POST)
        if form_instance.is_valid():
            u = form_instance.cleaned_data['username']
            p = form_instance.cleaned_data['password']
            user = authenticate(username=u, password=p)
            if user:
                login(request, user)
                return redirect('home')  # <-- add this line
            else:
                messages.error(request, "Invalid User Credentials")
                return render(request, 'login.html', {'form': form_instance})

    def get(self, request):
        form_instance = LoginForm()
        context = {'form': form_instance}
        return render(request, 'login.html', context)


class Userlogout(View):
    def get(self, request):
        logout(request)
        return redirect('login')

