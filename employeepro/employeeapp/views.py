from django.shortcuts import render,redirect

from employeeapp.forms import EmployeeForm
from employeeapp.models import Employee


# Create your views here.
def addemployee(request):
    if(request.method=='GET'):
        form_instance=EmployeeForm()
        context={'form':form_instance}
        return render(request,'addemployee.html',context)
    if(request.method=='POST'):
        form_instance=EmployeeForm(request.POST,request.FILES)
        if(form_instance.is_valid()):
            form_instance.save()
            # After saving, redirect to another page (recommended)
            return redirect('viewemployee')
        else:
            # Form invalid — re-render the same form with errors
            context = {'form': form_instance}
            return render(request, 'addemployee.html', context)


def viewemployee(request):
    emp=Employee.objects.all()
    context={'data':emp}
    return render(request,'viewemployee.html',context)