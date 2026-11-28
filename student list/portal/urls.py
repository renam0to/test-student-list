from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('students/', views.student_list, name='student_list'),
]