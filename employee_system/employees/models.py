from django.db import models

class DynamicField(models.Model):

    FIELD_TYPES = (
        ('text','Text'),
        ('number','Number'),
        ('date','Date'),
        ('password','Password')
    )

    label = models.CharField(max_length=200)
    field_type = models.CharField(max_length=50,choices=FIELD_TYPES)
    order = models.IntegerField()

    def __str__(self):
        return self.label


class Employee(models.Model):

    form = models.ForeignKey('DynamicField', on_delete=models.CASCADE)

    data = models.JSONField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Employee {self.id}"


class EmployeeData(models.Model):

    employee = models.ForeignKey(Employee,on_delete=models.CASCADE)
    field = models.ForeignKey(DynamicField,on_delete=models.CASCADE)
    value = models.TextField()




