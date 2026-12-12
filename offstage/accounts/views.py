from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import RegisterForm
from django.contrib.auth.views import LoginView
from django.contrib.auth import logout
from django.contrib.auth.forms import AuthenticationForm


def register(request):

    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Account created successfully. Please login."
            )
            return redirect("home")
    else:
        form = RegisterForm()
    return render(
        request,
        "public/home.html",   # أو اسم الصفحة الرئيسية عندك
        {
            "register_form": form,
            "login_form": AuthenticationForm(),
            "open_register": True,
        }
    )

class UserLoginView(LoginView):
    template_name = "accounts/login.html"



def logout_view(request):
    logout(request)
    return redirect("home")

# Create your views here.
