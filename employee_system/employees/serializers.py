from rest_framework import serializers
from .models import DynamicField, Employee, EmployeeData


class DynamicFieldSerializer(serializers.ModelSerializer):

    class Meta:
        model = DynamicField
        fields = "__all__"


class EmployeeSerializer(serializers.ModelSerializer):

    class Meta:
        model = Employee
        fields = "__all__"


class EmployeeDataSerializer(serializers.ModelSerializer):

    class Meta:
        model = EmployeeData
        fields = "__all__"