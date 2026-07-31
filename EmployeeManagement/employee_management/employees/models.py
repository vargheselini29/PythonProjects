from django.db import models

# Create your models here.
class Department(models.Model):
    name=models.CharField(max_length=100,unique=True)
    description=models.TextField(max_length=500,blank=True)
    def __str__(self):
        return self.name
class Employee(models.Model):
    first_name=models.CharField(max_length=100)
    last_name=models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    designation = models.CharField(max_length=100)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    joining_date = models.DateField()
    #creates a foreign key relationship between employee table and deparment table
    # if a department is deleted,employees belonging to that table are deleted.CASCADE
    department = models.ForeignKey(Department,on_delete=models.CASCADE,related_name = 'employees'
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name}"





