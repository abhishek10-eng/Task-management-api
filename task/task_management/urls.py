from django.urls import path

from .import views

urlpatterns = [

    path('task/',views.TaskCreateView.as_view()),
    path('task/<int:pk>',views.TaskDetailsView.as_view()),
]