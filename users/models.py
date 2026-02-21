from django.db import models

from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    university = models.CharField(max_length=255, blank=True)
    study_year = models.IntegerField(null=True, blank=True)
