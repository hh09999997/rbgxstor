from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib import messages
from .models import User

# 🧾 إنشاء حساب جديد
def register_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "تم إنشاء الحساب بنجاح 🎉")
            return redirect("dashboard_home")  # عدّل لاحقًا حسب صفحتك الرئيسية
        else:
            messages.error(request, "حدث خطأ أثناء إنشاء الحساب ⚠️")
    else:
        form = UserCreationForm()

    return render(request, "accounts/register.html", {"form": form})


# 🔑 تسجيل الدخول
def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"مرحبًا بك {username} 👋")
                return redirect("dashboard_home")  # عدّل لاحقًا حسب صفحتك الرئيسية
            else:
                messages.error(request, "بيانات الدخول غير صحيحة ❌")
        else:
            messages.error(request, "تحقق من صحة البيانات المدخلة ⚠️")
    else:
        form = AuthenticationForm()

    return render(request, "accounts/login.html", {"form": form})


# 🚪 تسجيل الخروج
def logout_view(request):
    logout(request)
    messages.info(request, "تم تسجيل الخروج بنجاح 👋")
    return redirect("login")
