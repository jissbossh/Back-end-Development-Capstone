from django.db import models
from datetime import datetime

class Concert(models.Model):
    concert_name = models.CharField(max_length=255)
    duration = models.IntegerField()
    city = models.CharField(max_length=255)
    date = models.DateField(default=datetime.now)

    def __str__(self):
        return self.concert_name