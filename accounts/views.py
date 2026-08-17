from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib import messages
from django.contrib.auth.forms import PasswordResetForm
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.contrib import messages

def login(request):
    if request.method == "POST":

        email = request.POST.get("email").strip().lower()
        password = request.POST.get("password")

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            user = None

        if user:
            auth_user = authenticate(
                request,
                username=user.username,
                password=password
            )

            if auth_user:
                auth_login(request, auth_user)
                return redirect("index2")

        messages.error(request, "Invalid email or password.")

    return render(request, "accounts/login.html")




def register(request):

    if request.method == "POST":

        name = request.POST.get("name")
        email = request.POST.get("email").strip().lower()
        password = request.POST.get("password")
        confirm = request.POST.get("confirm_password")

        if password != confirm:
            messages.error(request, "Passwords do not match.")
            return redirect("register")

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists.")
            return redirect("register")

        User.objects.create_user(
            username=email,
            first_name=name,
            email=email,
            password=password
        )

        messages.success(request, "Account created successfully!")

        return redirect("login")

    return render(request, "accounts/register.html")


def logout(request):
    auth_logout(request)
    return redirect("index")
