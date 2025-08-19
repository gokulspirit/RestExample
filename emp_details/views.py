from django.shortcuts import render,get_object_or_404, redirect
from rest_framework.views import APIView
from rest_framework.decorators import api_view
from rest_framework.views import Response
from rest_framework.renderers import TemplateHTMLRenderer
from rest_framework import status
from .models import Employee
from .serializers import EmployeeSerializer

# Create your views here.

class EmployeeView(APIView):
    '''
    renderer_classes = [TemplateHTMLRenderer]
    template_name = 'usersignup.html' 
    
    def post(self,request):
        serializer = EmployeeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"status":"success","data":serializer.data},status=status.HTTP_200_OK)
        else:
            return Response({"status":"Failure","data":serializer.errors},status=status.HTTP_400_BAD_REQUEST)
    
    def get(self,request,*args,**kwargs):
        result = Employee.objects.all()
        serializer = EmployeeSerializer(result,many=True)
        return Response({"status":"success","employees":serializer.data},status=200)
    
    def get(self,request,id):
        result = Employee.objects.get(id=id)
        if id:
            serializer = EmployeeSerializer(result)
            return Response({"status":"success","employees":serializer.data},status=200)
        result = Employee.objects.all()
        serializer = EmployeeSerializer(result,many=True)
        return Response({"status":"success","employees":serializer.data},status=200)
'''


@api_view(['GET'])
def get_data(request):
    result = Employee.objects.all()
    serializer = EmployeeSerializer(result,many=True)
    return Response({"status":"success","employees":serializer.data},status=200)

@api_view(['GET'])
def get_data_id(request,id):
    result = Employee.objects.get(id=id)
    if id:
        serializer = EmployeeSerializer(result)
        return Response({"status":"success","employees":serializer.data},status=200)

@api_view(['GET'])
def get_data_name(request,emp_name):
    result = Employee.objects.get(emp_name=emp_name)
    if id:
        serializer = EmployeeSerializer(result)
        return Response({"status":"success","employees":serializer.data},status=200)

@api_view(['GET'])
def get_data_emp_id(request,emp_id):
    result = Employee.objects.get(emp_id=emp_id)
    if id:
        serializer = EmployeeSerializer(result)
        return Response({"status":"success","employees":serializer.data},status=200)    
    
@api_view(['GET'])
def get_data_emp_salary(request,emp_salary):
    result = Employee.objects.get(emp_salary=emp_salary)
    if id:
        serializer = EmployeeSerializer(result)
        return Response({"status":"success","employees":serializer.data},status=200)
    
@api_view(['POST'])
def save_data(request):
    serializer = EmployeeSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        #return redirect("/api/open/")
        return Response({"status":"success","data":serializer.data},content_type='application/json',status=status.HTTP_200_OK)
    else:
        return Response({"status":"Failure","data":serializer.errors},status=status.HTTP_400_BAD_REQUEST)
       
@api_view(['PATCH'])
def update_data(request,id):
    result = Employee.objects.get(id=id)
    serializer = EmployeeSerializer(result, data=request.data,partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response({"status":"success","data":serializer.data},status=status.HTTP_200_OK)
    else:
        return Response({"status":"Failure","data":serializer.errors},status=status.HTTP_400_BAD_REQUEST)
    
@api_view(['DELETE'])
def delete_data(request,id):
    result = get_object_or_404(Employee,id=id)
    result.delete()
    return redirect("/api/open")
    #return Response({"status":"success","data":"Record deleted"})