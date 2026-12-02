from django.urls import path

from .import views

urlpatterns = [

    path('profile',views.UserRegistrationView.as_view()),
]