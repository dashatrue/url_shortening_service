from django.db import models
from django.conf import settings

class ShortURL(models.Model):
    original_url = models.URLField()
    short_code = models.CharField(max_length=10, unique=True, db_index=True)
    clicks = models.IntegerField(default=0)
