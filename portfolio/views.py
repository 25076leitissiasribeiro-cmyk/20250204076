from django.contrib import messages
from django.shortcuts import redirect, render
from .forms import ContactForm
from .models import Profile, Education, Skill, Project, Experience


def home(request):
    context = {
        "profile": Profile.objects.first(),
        "educations": Education.objects.all(),
        "skills": Skill.objects.all(),
        "projects": Project.objects.all(),
        "experiences": Experience.objects.all(),
        "contact_form": ContactForm(),
    }
    return render(request, "portfolio/home.html", context)


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Obrigadu! Ita-nia mensajen haruka ona.")
        else:
            messages.error(request, "Favor verifika dadus formu nian.")
    return redirect("home")
