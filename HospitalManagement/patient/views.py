from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Patient
from .serializers import PatientSerializer


@api_view(['POST'])
def add_patient(request):
    serializer = PatientSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def get_patients(request):
    patients = Patient.objects.all()
    serializer = PatientSerializer(patients,many=True)
    return Response(serializer.data)


@api_view(['PUT'])
def update_patient(request,id):
    patient = Patient.objects.get(id=id)
    serializer = PatientSerializer(patient,data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)


@api_view(['DELETE'])
def delete_patient(request,id):
    patient = Patient.objects.get(id=id)
    patient.delete()
    return Response({"message":"Patient Deleted"})