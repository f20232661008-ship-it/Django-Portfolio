from django.shortcuts import render
from .models import Bio
from education.models import Education
from skills.models import Skill
from experience_projects.models import ExperienceProject

def home_portfolio(request):
    context = {
        'bio': Bio.objects.first(),
        'educations': Education.objects.all(),
        'skills': Skill.objects.all(),
        'items': ExperienceProject.objects.all(),
    }
    return render(request, 'index.html', context)