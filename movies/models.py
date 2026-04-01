from django.db import models

class Movie(models.Model):
    title = models.CharField(max_length=150)
    release_date = models.DateField()
    score = models.IntegerField()
    
    def __str__(self):
        return self.title