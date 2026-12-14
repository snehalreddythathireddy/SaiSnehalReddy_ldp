from django.http import HttpResponse, JsonResponse
from django.shortcuts import render

from .constants import (
    FACULTY_HOME,
    FACULTY_ABOUT,
    FACULTY_DETAILS,
    FACULTY_CONTACT
)

def faculty_home(request):
    return HttpResponse(FACULTY_HOME)


def faculty_about(request):
    return HttpResponse(FACULTY_ABOUT)


def faculty_contact(request):
    return JsonResponse(FACULTY_CONTACT)


# Template views

def faculty_template_home(request):
    return render(request, 'faculty/home.html', {
        'content': FACULTY_HOME
    })


def faculty_template_about(request):
    return render(request, 'faculty/about.html', {
        'content': FACULTY_ABOUT
    })


def faculty_template_details(request):
    return render(request, 'faculty/details.html', {
        'faculty': FACULTY_DETAILS
    })


def faculty_template_contact(request):
    return render(request, 'faculty/contact.html', {
        'contact': FACULTY_CONTACT
    })