from django.urls import path
from . import views

urlpatterns = [

    path(
        "register/",
        views.register,
        name="register",
    ),

    path(
        "logout/",
        views.logout_view,
        name="logout",
    ),
    path(
    "login/",
    views.UserLoginView.as_view(),
    name="login",
    ),

]
