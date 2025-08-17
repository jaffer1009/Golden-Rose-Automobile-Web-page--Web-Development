from django.urls import path
from . import views

urlpatterns = [
    path("signup/", views.signup, name="signup"),
    path("login/", views.user_login, name="login"),  # updated view name
    path("logout/", views.user_logout, name="logout")  # updated view name
]
