from django.urls import path
from . import views
from rest_framework.authtoken.views import obtain_auth_token

urlpatterns = [
    path("registration/", views.RegistrationView.as_view(), name="registration"),
    path("login/", obtain_auth_token, name="login")
]
