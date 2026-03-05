

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from .models import DynamicField, Employee, EmployeeData
from .serializers import DynamicFieldSerializer



class CreateFieldView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):
        return render(request, "form_builder.html")

    # API to create fields
    def post(self, request):

        response_dict = {"status": False}

        serializer = DynamicFieldSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            response_dict["status"] = True
            response_dict["message"] = "Field created successfully"
            response_dict["data"] = serializer.data

        else:
            response_dict["reason"] = serializer.errors

        return Response(response_dict, status=status.HTTP_200_OK)


class EmployeeCreateView(APIView):

    permission_classes = [IsAuthenticated]

    # Load HTML page
    def get(self, request):

        fields = DynamicField.objects.all().order_by("order")

        serializer = DynamicFieldSerializer(fields, many=True)

        return render(request, "employee_create.html", {
            "fields": serializer.data
        })


    def post(self, request):

        response_dict = {"status": False}

        employee = Employee.objects.create()

        fields = request.data.get("fields", [])

        for field in fields:

            field_obj = DynamicField.objects.get(id=field["field_id"])

            EmployeeData.objects.create(
                employee=employee,
                field=field_obj,
                value=field["value"]
            )

        response_dict["status"] = True
        response_dict["message"] = "Employee created successfully"

        return Response(response_dict, status=status.HTTP_200_OK)


class EmployeeListView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        if request.headers.get("Accept") == "text/html":
            return render(request, "employee_list.html")

        response_dict = {"status": False}

        employees = Employee.objects.all()

        data = []

        for emp in employees:

            fields = EmployeeData.objects.filter(employee=emp)

            field_data = {}

            for f in fields:
                field_data[f.field.label] = f.value

            data.append({
                "employee_id": emp.id,
                "data": field_data
            })

        response_dict["status"] = True
        response_dict["employees"] = data

        return Response(response_dict, status=status.HTTP_200_OK)