from django.shortcuts import render, redirect

# from libraryy.book.forms import BookForm
from book.forms import BookForm
from django.templatetags.i18n import language
from book.models import Book


# Create your views here.
# def home(request):
#     return render(request,'home.html')

from django.views import View
class Home(View):
    def get(self,request):
        return render(request,'home.html')


# def addbooks(request):
#     if (request.method == "POST"):
#         print(request.POST)
#         form_instance = BookForm(request.POST,request.FILES)
#         if form_instance.is_valid():
#             form_instance.save()
#             # data = form_instance.cleaned_data
#             # print(data)
#             # t=data['title']
#             # a=data['author']
#             # p=data['price']
#             # pg=data['pages']
#             # l=data['language']
#             # b=Book.objects.create(title=t,author=a,price=p,pages=pg,language=l)
#             # b.save()
#         return redirect('book:viewbooks')
#
#     if(request.method == "GET"):
#         form_instance = BookForm()
#         context = {'form': form_instance}
#         return render(request, 'addbooks.html', context)

class Addbooks(View):
        def post(self,request):
            print(request.POST)
            print(request.FILES)
            form_instance = BookForm(request.POST, request.FILES)
            if form_instance.is_valid():
                form_instance.save()
                return redirect('book:viewbooks')

        def get(self,request):
                form_instance = BookForm()
                context = {'form': form_instance}
                return render(request, 'addbooks.html', context)

def viewbooks(request):
    b=Book.objects.all()
    content={'book':b}
    return render(request,'viewbooks.html',content)

def bookdetail(request,i):
    if(request.method=="GET"):
        b=Book.objects.get(id=i)
        context={'book':b}
        return render(request,'bookdetail.html',context)

def editbook(request,i):
    if (request.method == "POST"):
        b = Book.objects.get(id=i)
        form_instance = BookForm(request.POST,request.FILES,instance=b)
        if form_instance.is_valid():
            form_instance.save()
        return redirect('book:viewbooks')

    if (request.method == "GET"):
        b = Book.objects.get(id=i)
        form_instance=BookForm(instance=b)
        context={'form':form_instance}
        return render(request,'editbook.html',context)

def deletebook(request,i):
    b=Book.objects.get(id=i)
    b.delete()
    return redirect('book:viewbooks')