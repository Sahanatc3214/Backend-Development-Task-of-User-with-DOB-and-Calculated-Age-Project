
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from .models import users
from .serializers import detailserialize
from django.http import Http404
from django.shortcuts import render,get_object_or_404


@api_view(['GET','POST'])
def student_view(request):
    if request.method == "GET":

        student = users.objects.all()
        serializer = detailserialize(student, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif request.method == 'POST':
        serializer = detailserialize(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors)


@api_view(['GET',"PUT","DELETE"])
def StudentDetails(request, pk):
    try:
       student = users.objects.get(pk=pk) 
    except:
        return Response(status=status.HTTP_404_NOT_FOUND)
    if  request.method == "GET":
        serializer = detailserialize(student)
        return Response(serializer.data, status=status.HTTP_200_OK)
    elif  request.method == "PUT":
       
        serializer = detailserialize(student,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            
            return Response(status=status.HTTP_404_NOT_FOUND)
        

    elif request.method == "DELETE":
        student = users.objects.get(pk=pk) 
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)