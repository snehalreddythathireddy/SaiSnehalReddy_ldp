from django.urls import path
from . import views

urlpatterns = [
    path('', views.faculty_home, name='faculty_home'),
    path('about/', views.faculty_about, name='faculty_about'),
    path('contact/', views.faculty_contact, name='faculty_contact'),
    path('website/', views.faculty_template_home, name='faculty_template_home'),
    path('website/about/', views.faculty_template_about, name='faculty_template_about'),
    path('website/details/', views.faculty_template_details, name='faculty_template_details'),
    path('website/contact/', views.faculty_template_contact, name='faculty_template_contact'),
]