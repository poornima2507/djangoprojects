from django.shortcuts import render, redirect
from app1.forms import MovieForm
from app1.models import Moviedetail


# Create your views here.
def movielist(request):
    if(request.method=="GET"):
        movies = Moviedetail.objects.all()
        context = {'movies': movies}
        return render(request,'movielist.html', context)


def addmovie(request):
    if(request.method=='POST'):
        form_instance=MovieForm(request.POST,request.FILES)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('movielist')
    if(request.method=="GET"):
        form_instance=MovieForm()
        context={'form':form_instance}
        return render(request,'addmovie.html',context)
