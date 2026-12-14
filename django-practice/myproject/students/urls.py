from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('address/', views.address, name='address'),
    path('details/', views.student_details, name='details'),
    path('go_to_about/', views.go_to_about, name='go_to_about'),
    path('<int:student_id>/', views.student_detail, name='student_detail'),
    path('website/', views.template_home, name='template_home'),
    path('website/about/', views.template_about, name='template_about'),
    path('website/details/', views.template_details, name='template_details'),
    path('website/contact/', views.template_contact, name='template_contact'),
]