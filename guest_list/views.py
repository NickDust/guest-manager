from rest_framework.views import APIView
from rest_framework.generics import ListAPIView
from .serializers import GuestSerializer, ReviewSerializer
from .models import GuestModel, GuestReviewModel
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from rest_framework.permissions import AllowAny

class GuestView(APIView):

    def post(self, request):
        serializer = GuestSerializer(data=request.data)
        if serializer.is_valid():
            new_guest = serializer.save()
            return Response(f"New Guest added({new_guest})", status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    

class GuestListView(ListAPIView):
    queryset = GuestModel.objects.all()
    serializer_class = GuestSerializer

class GuestReview(APIView):
    permission_classes = [AllowAny]

    def get(self, request, pk):
        guest = get_object_or_404(GuestModel, pk=pk)
        reviews = GuestReviewModel.objects.filter(guest=guest)
        serializer = ReviewSerializer(reviews, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request, pk):
        guest = get_object_or_404(GuestModel, pk=pk)
        serializer = ReviewSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(guest=guest)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.error_messages, status=status.HTTP_400_BAD_REQUEST)