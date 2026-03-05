from django.urls import path
from .views import CreateFieldView, EmployeeCreateView, EmployeeListView

urlpatterns = [

    path('create-field/', CreateFieldView.as_view(), name='create_field'),
    path('fields/', EmployeeCreateView.as_view(), name='field_list'),
    path('employees/', EmployeeListView.as_view(), name='employee_list'),

]