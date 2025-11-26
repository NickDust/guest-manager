from rest_framework import serializers
from .models import GuestModel, GuestReviewModel

class GuestSerializer(serializers.ModelSerializer):
    class Meta:
        model = GuestModel
        fields = "__all__"

class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = GuestReviewModel
        fields = "__all__"
        read_only_fields = ("guest",)