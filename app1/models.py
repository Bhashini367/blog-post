from django.db import models
class post(models.Model):
    title=models.CharField(max_length=30)
    content=models.TextField()
    author=models.CharField(max_length=30)
    created_date=models.DateTimeField(auto_now_add=True)
# Create your models here.
