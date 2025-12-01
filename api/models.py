from django.db import models

# Create your models here.
class MyImage(models.Model):
    name = models.CharField(max_length=200)
    image = models.URLField(max_length=500, blank=True, null=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    