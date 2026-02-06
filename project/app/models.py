from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=100)
    status = models.CharField(max_length=50)
    
class Employee(models.Model):
    name = models.CharField(max_length=100)
    employee_id=models.IntegerField()
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    salary = models.IntegerField()
    status = models.CharField(max_length=50)

    


