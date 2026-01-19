from django.urls import path
from . import views

app_name = 'sinf'

urlpatterns = [
    path('', views.home, name='home'),
    path('students/', views.students_list, name='students_list'),
    path('students/<int:pk>/', views.student_detail, name='student_detail'),
    path('subjects/', views.subjects_list, name='subjects_list'),
    path('rasmlar/', views.rasmlar, name='rasmlar'),
    path('rasmlar/<int:pk>/', views.rasm_detail, name='rasm_detail'),
    path('blog/', views.blog_list, name='blog_list'),
    path('blog/<int:pk>/', views.blog_detail, name='blog_detail'),
]