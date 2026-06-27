from django.db import models

# Create your models here.
from django.db import models

class ExperienceProject(models.Model):
    TYPE_CHOICES = [
        ('Experience', 'Experience'),
        ('Project', 'Project'),
    ]
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=50, choices=TYPE_CHOICES)
    description = models.TextField()

    def __str__(self):
        return f"[{self.category}] {self.title}"