from django.db import models
from datetime import date
# Create your models here.


class users(models.Model):
    name = models.CharField(max_length=250)
    dob = models.DateField()

    @property
    def age(self):
        today = date.today()
        return (
            today.year
            - self.dob.year
            - ((today.month, today.day) < (self.dob.month, self.dob.day))
        )

    def __str__(self):
        return self.name