from django.db import models

# Create your models here.
from django.db import models

class Education(models.Model):
    qualification = models.CharField(max_length=200)
    institute = models.CharField(max_length=200)
    passing_year = models.CharField(max_length=50)

    def __str__(self):
        return self.qualification