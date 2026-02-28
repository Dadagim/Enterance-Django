from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError
from django.http import HttpResponse
from .models import *
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages

# Create your views here.

def index(request):
    return render(request, "main/home.html")





def signup(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")
        grade = request.POST.get("grade")
        school = request.POST.get("school")
        department = request.POST.get("department")
        profile_pic = request.FILES.get("profile_pic")

        if not username or not password1 or not password2 or not grade or not school or not department:
            messages.error(request, "Please fill all fields")
            return redirect('/')
        elif password1 != password2:
            messages.error(request, "Passwords don't match")
            return redirect('/')
        elif not username.isalnum():
            messages.error(request, "Username must be alphanumeric")
            return redirect('/')
        else:
            try:
                user = User.objects.create_user(username, email, password2)
                user.save()

                user_info = UserInfo.objects.create(user_id = user.pk, full_name = user.first_name,
                                                    department=department,school = school, grade = grade,
                                                    user_profile = profile_pic)
                user_info.save()

                messages.success(request, "User created successfully")
                return redirect("log_in")
            except IntegrityError as e:
                return HttpResponse(f"User already exists {e}")
    return render(request, "auth/signup.html")



def log_in(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(username=username, password=password)
        if user is not None:
            try:
                login(request, user)
                messages.success(request, f"User logged in as {user.grade}")
                return redirect("/")

            except Exception as e:
                messages.error(request, f"Invalid credentials {e}")
                return redirect("/")
        else:
            messages.error(request, "Invalid credentials")
            return redirect("/")

    return render(request, "auth/login.html")



def log_out(request):
    logout(request)
    return redirect("/login")


# profile page route
@login_required
def profile(request, usrname):
    id  = User.objects.get(username=usrname).pk
    user = UserInfo.objects.get(id=id)
    profile = user.user_profile.url
    return render(request, "main/profile.html", {"userInfo": user, "profile": profile})

@login_required
def edit_profile(request, usrname):
    if request.method == "POST":
        profile_pic = request.FILES.get("profile_pic")
        username = request.POST.get("username")
        fullname = request.POST.get("fullname")
        email = request.POST.get("email")
        current_password = request.POST.get("current_password")
        new_password = request.POST.get("new_password")

        user = User.objects.get(username=usrname)
    return render(request, "main/edit_profile.html", )

