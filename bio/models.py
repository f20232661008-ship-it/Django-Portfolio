from django.db import models

# Create your models here.
from django.db import models

class Bio(models.Model):
    name = models.CharField(max_length=100)
    job_title = models.CharField(max_length=100)
    profile_picture = models.URLField(max_length=500, help_text="Direct URL to your image")
    description = models.TextField()

    def __str__(self):
        return self.name