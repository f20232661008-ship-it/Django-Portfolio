from django.db import models

# Create your models here.
from django.db import models

class Skill(models.Model):
    name = models.CharField(max_length=100)
    proficiency = models.IntegerField(help_text="Value out of 100")

    def __str__(self):
        return self.name