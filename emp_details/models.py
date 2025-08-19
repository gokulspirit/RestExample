from django.db import models

# Create your models here.
class Employee(models.Model):
    emp_name = models.CharField(max_length=20)
    emp_id = models.IntegerField()
    emp_salary = models.IntegerField()
    
    def __str__(self):
        return self.emp_name+" "+self.emp_id+" "+self.emp_salary
        
