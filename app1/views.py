from django.shortcuts import render,redirect

from app1.models import Employee
from app1.forms import employee_forms

def details(request):
    data = Employee.objects.all()
    context={
        'data':data
    }
    return render(request,'home.html',context)

def add_employee(request):
    form = employee_forms()
    
    if request.method =='POST':
        form = employee_forms(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home_page')
    else:
        form = employee_forms()
    context ={
        'form':form
    }
    return render(request,'emp_form.html',context)
            
