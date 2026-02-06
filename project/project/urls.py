from django.contrib import admin
from django.urls import path
from app import views

urlpatterns = [
    
    #############  ADMIN   ##############
    
    path('admin/', admin.site.urls),
    
    ###########  DEPARTMENT  ############
    
    path('create_department/', views.create_department, name='create_department'),
    path('department_list/', views.department_list, name='department_list'),
    path('department_delete/<id>/',views.department_delete,name='department_delete'),
    path('department_update/<id>/',views.department_update,name='department_update'),
    
    ###########   EMPLOYEES   ###########
    
    path('employee_list/',views.employee_list, name='employee_list'),
    path('create_employee/',views.create_employee,name='create_employee'),
    path('employee_delete/<int:id>/',views.employee_delete,name='employee_delete'),
    path('employee_update/<int:id>/',views.employee_update,name='employee_update'),
    
    
]
