from django.db import models


class Quote(models.Model):
    quote = models.CharField(max_length=500)
    source = models.CharField(max_length=150)
    likes = models.IntegerField(default=0)
    dislikes = models.IntegerField(default=0)
    weight = models.FloatField(default=0.0)
    views = models.IntegerField(default=0)