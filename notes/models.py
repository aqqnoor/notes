from django.db import models
from django.conf import settings

# Create your models here.
class Note(models.Model):
    title = models.CharField(max_length=200)
    text = models.TextField(blank=True)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True)

