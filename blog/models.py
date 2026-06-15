from django.db import models
from django.contrib.auth.models import User

class Post(models.Model):
  
  title = models.CharField(max_length=200)
  content = models.TextField(blank=True)
  def __str__(self):
    return self.title 
  

class comment(models.Model):
  post = models.ForeignKey(
    Post,
    on_delete=models.CASCADE
  )
  author = models.ForeignKey(
    User,
    on_delete=models.CASCADE
  )

  content = models.TextField()

  def __str__(self):
    return self.content[:30]

  



