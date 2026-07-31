from django.shortcuts import render


from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated, AllowAny
from .models import Employee, Department
from rest_framework.decorators import permission_classes

from .serializers import EmployeeSerializer, DepartmentSerializer

@permission_classes([IsAuthenticated])
class DepartmentViewSet(viewsets.ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    permission_classes = [IsAuthenticated]
    #permission_classes = [AllowAny]

@permission_classes([IsAuthenticated])
class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    permission_classes = [IsAuthenticated]
    #permission_classes = [AllowAny]

