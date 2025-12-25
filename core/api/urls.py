from django.urls import path

from . import views

urlpatterns = [
    path('auth/register/', views.RegiserAPIView.as_view()),
    path("auth/login/", views.LoginAPIView.as_view()),
    path("auth/profile/", views.ProfileRetrieveAPIView.as_view()),
]
