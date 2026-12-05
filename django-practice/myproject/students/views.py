from django.shortcuts import redirect, render
from django.http import HttpResponse, JsonResponse

from .constants import (
    STUDENT_HOME,
    STUDENT_ABOUT,
    STUDENT_CONTACT,
    STUDENT_ADDRESS,
    STUDENT_DETAILS
)

def home(request):
    return render(request, 'students/home.html', {
        'student': STUDENT_HOME
    })


def about(request):
    return HttpResponse(STUDENT_ABOUT)


def contact(request):
    return HttpResponse(STUDENT_CONTACT)


def address(request):
    return HttpResponse(STUDENT_ADDRESS)


def student_details(request):
    return JsonResponse({
        'id': 1,
        **STUDENT_DETAILS
    })


def go_to_about(request):
    return redirect('about')


def student_detail(request, student_id):
    return HttpResponse(f"Student ID: {student_id}")


# Template views

def template_home(request):
    return render(request, 'students/home.html', {
        'student': STUDENT_HOME
    })


def template_about(request):
    return render(request, 'students/about.html', {
        'content': STUDENT_ABOUT
    })


def template_details(request):
    return render(request, 'students/details.html', {
        'student': STUDENT_DETAILS
    })


def template_contact(request):
    return render(request, 'students/contact.html', {
        'content': STUDENT_CONTACT
    })