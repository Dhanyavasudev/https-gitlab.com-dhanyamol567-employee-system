from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import RegisterSerializer
from .models import User
from django.shortcuts import render


class RegisterView(APIView):

    def get(self, request):
        return render(request, "register.html")

    def post(self, request):

        response_dict = {"status": False}

        serializer = RegisterSerializer(data=request.data)

        if serializer.is_valid():
            user = serializer.save()

            refresh = RefreshToken.for_user(user)

            response_dict["status"] = True
            response_dict["message"] = "Signup successful"
            response_dict["access_token"] = str(refresh.access_token)
            response_dict["refresh_token"] = str(refresh)
            response_dict["user"] = serializer.data

        else:
            response_dict["reason"] = serializer.errors

        return Response(response_dict, status=status.HTTP_200_OK)


class LoginView(APIView):

    def get(self, request):
        return render(request, "login.html")

    def post(self, request):

        response_dict = {"status": False}

        username = request.data.get("username")
        password = request.data.get("password")

        user = authenticate(username=username, password=password)

        if user:
            refresh = RefreshToken.for_user(user)

            response_dict["status"] = True
            response_dict["message"] = "Login successful"
            response_dict["access_token"] = str(refresh.access_token)
            response_dict["refresh_token"] = str(refresh)

            response_dict["user"] = {
                "id": user.id,
                "username": user.username,
                "email": user.email,
                "phone": user.phone
            }

        else:
            response_dict["reason"] = "Invalid credentials"

        return Response(response_dict, status=status.HTTP_200_OK)


class ChangePasswordView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        response_dict = {"status": False}

        old_password = request.data.get("old_password")
        new_password = request.data.get("new_password")

        user = request.user

        if not user.check_password(old_password):
            response_dict["reason"] = "Old password incorrect"
            return Response(response_dict)

        user.set_password(new_password)
        user.save()

        response_dict["status"] = True
        response_dict["message"] = "Password changed successfully"

        return Response(response_dict)


class ProfileView(APIView):

    def get(self, request):

        if request.headers.get("Accept") == "application/json":

            response_dict = {"status": True}

            user = request.user

            response_dict["user"] = {
                "id": user.id,
                "username": user.username,
                "email": user.email,
                "phone": user.phone
            }

            return Response(response_dict)

        return render(request, "profile.html")


    def put(self, request):

        response_dict = {"status": False}

        user = request.user

        user.username = request.data.get("username", user.username)
        user.email = request.data.get("email", user.email)
        user.phone = request.data.get("phone", user.phone)

        user.save()

        response_dict["status"] = True
        response_dict["message"] = "Profile updated successfully"

        return Response(response_dict)