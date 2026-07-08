from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Doctor
from .serializers import DoctorSerializer


@api_view(['POST'])
def add_doctor(request):
    serializer = DoctorSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def get_doctors(request):
    doctors = Doctor.objects.all()
    serializer = DoctorSerializer(doctors,many=True)
    return Response(serializer.data)


@api_view(['PUT'])
def update_doctor(request,id):
    doctor = Doctor.objects.get(id=id)
    serializer = DoctorSerializer(doctor,data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)


@api_view(['DELETE'])
def delete_doctor(request,id):
    doctor = Doctor.objects.get(id=id)
    doctor.delete()
    return Response({"message":"Doctor Deleted"})