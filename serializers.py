from django.contrib.auth import get_user_model
from rest_framework import serializers
from .models import Job

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    class Meta:
        model = User
        fields = ("id", "username", "email", "password")
    def create(self, validated_data):
        return User.objects.create_user(**validated_data)

class JobSerializer(serializers.ModelSerializer):
    employer_username = serializers.ReadOnlyField(source="employer.username")
    class Meta:
        model = Job
        fields = ("id", "employer_username", "title", "description", "company",
                  "location", "salary", "contact_email", "created_at")
        read_only_fields = ("id", "employer_username", "created_at")
