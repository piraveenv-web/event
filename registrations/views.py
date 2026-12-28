from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import RegistrationForm
from .models import Registration

def home(request):
    form = RegistrationForm(request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            form.save()
            return redirect("success")
        messages.error(request, "Please correct the errors below.")
    return render(request, "registrations/home.html", {"form": form, "count": Registration.objects.count()})

def success(request):
    return render(request, "registrations/success.html")

def registrations_list(request):
    registrations = Registration.objects.all()
    return render(request, "registrations/list.html", {"registrations": registrations})
