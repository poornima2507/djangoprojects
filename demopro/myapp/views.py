from django.shortcuts import render
from django.http import HttpResponse

# def First(request):
#     return HttpResponse("First Page")
#
#
# def Second(request):
#     return HttpResponse("Second Page")

def First(request):
    context={'name':'arun','age':23}
    return render(request,'first.html',context)


def Second(request):
    context={'name':'amal','age':25}
    return render(request,'second.html',context)