from django.shortcuts import render,redirect
from django.views import View
from user.forms import SignupForm
from user.forms import LoginForm
from django.contrib.auth import login,authenticate,logout
from django.contrib import messages

# Create your views here.
class Home(View):
    def get(self,request):
        return render(request,'home.html')

class AdminHome(View):
    def get(self,request):
        return render(request,'adminhome.html')

class StudentHome(View):
    def get(self,request):
        return render(request,'studenthome.html')

class TeacherHome(View):
    def get(self,request):
        return render(request,'teacherhome.html')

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
            return render(request, 'register.html', {'form': form_instance})

    def get(self, request):
        form_instance = SignupForm()
        context = {'form': form_instance}
        return render(request, 'register.html', context)

class UserLogin(View):
        def post(self, request):
            form_instance = LoginForm(request.POST)
            if form_instance.is_valid():
                u = form_instance.cleaned_data['username']
                p = form_instance.cleaned_data['password']
                user = authenticate(username=u, password=p)
                if user and user.is_superuser==True:
                    login(request, user)
                    return redirect('adminhome')
                elif user and user.role=='student':
                    return redirect('studenthome')
                elif user and user.role=='teacher':
                    return redirect('teacherhome')
                else:
                    messages.error(request, "Invalid User Credentials")
                    return render(request, 'login.html', {'form': form_instance})

        def get(self, request):
            form_instance = LoginForm()
            context = {'form': form_instance}
            return render(request, 'login.html', context)

class UserLogout(View):
    def get(self, request):
        logout(request)
        return redirect('home')