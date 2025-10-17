from django.shortcuts import render

# Create your views here.
def addition(request):
    if(request.method=="POST"):
        print(request.POST)
        n1=int(request.POST['n1'])
        n2=int(request.POST['n2'])
        s=n1+n2
        context={'result':s}
        return render(request,'addition.html',context)
    if(request.method=="GET"):
        return render(request,'addition.html')

def factorial(request):
    if(request.method=="POST"):
        print(request.POST)
        f1=int(request.POST['f1'])
        s = 1
        for i in range(1, f1 + 1):
            s *= i
        context={'result':s}
        return render(request,'factorial.html',context)
    if(request.method=="GET"):
        return render(request,'factorial.html')


def bmi(request):
    if request.method == "POST":
        print(request.POST)
        w1 = float(request.POST['w1'])
        h1 = float(request.POST['h1'])
        s = (w1 / (h1 * h1))
        context = {'result': s}
        return render(request, 'bmi.html', context)

    if request.method == "GET":
        return render(request, 'bmi.html')