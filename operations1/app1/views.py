from django.shortcuts import render
from app1.forms import AdditionForm

from app1.forms import BmiForm
from app1.forms import SignupForm
from app1.forms import CalorieForm

# Create your views here.
def addition(request):
    if(request.method=="POST"):
        print(request.POST)
        form_instance=AdditionForm(request.POST)
        if form_instance.is_valid():
            data=form_instance.cleaned_data
            print(data)

            n1=data['num1']
            n2=data['num2']
            s=int(n1)+int(n2)
            context={'result':s,'form':form_instance}
        return render(request,'addition.html',context)

    if(request.method=="GET"):
        form_instance=AdditionForm()
        context={'form':form_instance}
        return render(request,'addition.html',context)


def bmi(request):
    if(request.method=="POST"):
        print(request.POST)
        form_instance=BmiForm(request.POST)
        if form_instance.is_valid():
            data=form_instance.cleaned_data
            print(data)

            w1=data['weight']
            h1=data['height']
            s = (w1 / (h1 * h1))
            context={'result':s,'form':form_instance}
        return render(request,'bmi.html',context)

    if(request.method=="GET"):
        form_instance=BmiForm()
        context={'form':form_instance}
        return render(request,'bmi.html',context)

def signup(request):
    if (request.method == "POST"):
        print(request.POST)
        form_instance = SignupForm(request.POST)
        if form_instance.is_valid():
            data = form_instance.cleaned_data
            print(data)
        return render(request, 'signup.html')

    if(request.method == "GET"):
        form_instance = SignupForm()
        context = {'form': form_instance}
        return render(request, 'signup.html', context)

def calorie(request):
    if (request.method == "POST"):
        print(request.POST)
        form_instance = CalorieForm(request.POST)
        if form_instance.is_valid():
            data = form_instance.cleaned_data
            print(data)
            gender = data['Gender']
            weight = int(data['Weight'])
            height = int(data['Height'])
            age = int(data['Age'])
            activity_level = float(data['ActivityLevel'])
            if gender=="male":
                bmr = 10 * weight + 6.25 * height - 5 * age + 5
            else:
                bmr = 10 * weight + 6.25 * height - 5 * age - 161
            print(bmr)
            calories = bmr * activity_level
            context={'result':calories,'form':form_instance}
        return render(request, 'calorie.html',context)

    if(request.method == "GET"):
        form_instance = CalorieForm()
        context = {'form': form_instance}
        return render(request, 'calorie.html', context)