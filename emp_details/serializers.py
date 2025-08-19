from rest_framework import serializers
from .models import Employee

class EmployeeSerializer(serializers.ModelSerializer):
    emp_name = serializers.CharField(max_length=20)
    emp_id = serializers.IntegerField()
    emp_salary = serializers.IntegerField()
    
    class Meta:
        model = Employee
        fields = ("__all__")
    
    def create(self, validated_data):
        return Employee.objects.create(**validated_data)
    
    