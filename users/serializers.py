from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from .models import User

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)
    class Meta:
        model = User
        fields = ("id","username","email","password","first_name","last_name","role","phone", "birthday", "dui", "gender")
    def create(self, validated):
        pwd = validated.pop("password")
        user = User(**validated)
        user.set_password(pwd)
        user.is_active=True
        user.save()
        return user

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ("id","username","email","first_name","last_name","role","phone","is_active", "birthday", "dui", "gender")

class EmailTokenObtainPairSerializer(TokenObtainPairSerializer):
    username_field = 'email'

