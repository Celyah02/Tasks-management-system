from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add-contributor/', views.add_contributor, name='add_contributor'),
    path('add-task/', views.add_task, name='add_task'),
    path('attendance/', views.mark_attendance, name='mark_attendance'),
    path('attendance/<str:date>/', views.attendance_details, name='attendance_details'),
]
