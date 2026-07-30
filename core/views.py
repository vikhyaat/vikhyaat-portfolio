from django.contrib import messages
from django.shortcuts import redirect, render

from .models import Certification, EducationEntry, Profile, Project, SkillCategory


def home(request):
    context = {
        'profile': Profile.objects.first(),
        'skill_categories': SkillCategory.objects.prefetch_related('skills').all(),
        'projects': Project.objects.filter(featured=True),
        'certifications': Certification.objects.all(),
        'education': EducationEntry.objects.all(),
    }
    return render(request, 'core/home.html', context)


def contact_submit(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        message_text = request.POST.get('message', '').strip()

        if name and email and message_text:
            from .models import ContactMessage
            ContactMessage.objects.create(name=name, email=email, message=message_text)
            messages.success(request, "Thanks! Your message has been sent — I'll get back to you soon.")
        else:
            messages.error(request, 'Please fill in every field before sending.')

    return redirect('/#contact')
