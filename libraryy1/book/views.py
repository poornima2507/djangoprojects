from django.shortcuts import render, redirect

# from libraryy.book.forms import BookForm
from book.forms import BookForm
from django.template.defaultfilters import title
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

class Viewbooks(View):
    def get(self, request):
        books = Book.objects.all()
        context = {'book': books}
        return render(request, 'viewbooks.html', context)

class Bookdetail(View):
    def get(self, request, i):
        b=Book.objects.get(id=i)
        context={'book':b}
        return render(request,'bookdetail.html',context)


class Editbook(View):
    def post(self, request, i):
        b = Book.objects.get(id=i)
        form_instance = BookForm(request.POST,request.FILES,instance=b)
        if form_instance.is_valid():
            form_instance.save()
        return redirect('book:viewbooks')

    def get(self, request, i):
        b = Book.objects.get(id=i)
        form_instance=BookForm(instance=b)
        context={'form':form_instance}
        return render(request,'editbook.html',context)

class Deletebook(View):
    def get(self, request, i):
        b=Book.objects.get(id=i)
        b.delete()
        return redirect('book:viewbooks')

class SearchView(View):
    def get(self,request):
        query=request.GET['q']
        # print(query)
        if query:
            b=Book.objects.filter(Q(author__icontains=query)|Q(title__icontains=query)|Q(language__icontains=query))

            #Q object ==syntax used to add logical or/logical and in ORM queries
            #field lookups -->fieldname__lookup eg:age__gt=30/age__lt=30/title__contains="abc"
            context={'book':b}
        return render(request,'search.html',context)