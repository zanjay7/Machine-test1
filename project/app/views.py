from django.shortcuts import render,redirect,get_list_or_404,get_object_or_404
from .models import Department, Employee

################ DEPARTMENT #################

######### CREATE ###########

def create_department(request):
    if request.method=='POST':
        name=request.POST.get('name')
        status=request.POST.get('status')
        Department.objects.create(name=name,status=status)
        return redirect('department_list')
    return render(request,'create_department.html')
 
######## READ ##########
  
def department_list(request):
    departments=Department.objects.all()
    return render(request,'department_list.html',{'departments':departments})  

######### UPDATE ###########

def department_update(request, id):
    department = get_object_or_404(Department, id=id)
    if request.method=='POST':
        name=request.POST.get('name')
        status=request.POST.get('status')
        department.save()
        return redirect('department_list')
    return render(request, 'create_department.html', {'department': department})

######### DELETE #########

def department_delete(request, id):
    department = get_object_or_404(Department, id=id)
    department.delete()
    return redirect('employee_list')


############### EMPLOYEE ################


######### CREATE ###########

def create_employee(request):
    departments=Department.objects.all()
    if request.method=='POST':
        name=request.POST.get('name')
        employee_id=request.POST.get('employee_id')
        salary=request.POST.get('salary')
        department=request.POST.get('department')
        status=request.POST.get('status')
        Employee.objects.create(departments=departments,name=name,department=department,status=status,employee_id=employee_id,salary=salary)
        return redirect('empployee_list')
    return render(request,'create_employee.html')

######### READ ###########


def employee_list(request):
    employee=Employee.objects.all()
    return render(request,'employee_list.html',{'employee':employee})

######### UPDATE ###########
        
def employee_update(request, id):
    employee = get_object_or_404(Employee, id=id)
    if request.method=='POST':
        name=request.POST.get('name')
        status=request.POST.get('status')
        salary=request.POST.get('salary')
        employee_id=request.POST.get('employee_id')
        employee.save()
        return redirect('employee_list')
    return render(request, 'create_employee.html', {'employee': employee})

######### DELETE ###########

def employee_delete(request, id):
    employee = get_object_or_404(Employee, id=id)
    employee.delete()
    return redirect('employee_list')

