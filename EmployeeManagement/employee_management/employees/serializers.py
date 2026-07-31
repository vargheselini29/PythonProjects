from rest_framework import serializers
from .models import Employee, Department
#In Django REST Framework (DRF), serializers are used to convert
# complex data such as Django model instances into JSON format and vice versa.
class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = '__all__'


class EmployeeSerializer(serializers.ModelSerializer):
    department_name = serializers.CharField(
        source='department.name',
        read_only=True
    )

    class Meta:
        model = Employee
        fields = '__all__'