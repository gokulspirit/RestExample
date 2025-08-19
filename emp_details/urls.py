from django.urls import path
#from .views import EmployeeView
from . import views

urlpatterns = [
   # path('basic/create/',EmployeeView.as_view()),
   # path('basic/<int:id>/',EmployeeView.as_view()),
    path('save/',views.save_data),
    path('open/',views.get_data),
    path('openbyid/<int:id>',views.get_data_id),
    path('update/<int:id>', views.update_data),
    path('delete/<int:id>',views.delete_data),
    path('openbyname/<str:emp_name>',views.get_data_name),
    path('openbyemp_id/<int:emp_id>',views.get_data_emp_id),
    path('openbysalary/<int:emp_salary>',views.get_data_emp_salary),
]
