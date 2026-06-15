from django.db import models
from django.contrib.auth.models import User

class Post(models.Model):
  
  title = models.CharField(max_length=200)
  content = models.TextField(blank=True)
  def __str__(self):
    return self.title 
  
class post2(models.Model):
  title = models.CharField(max_length=200)
  def __str__(self):
    return self.title


