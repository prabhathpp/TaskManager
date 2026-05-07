from django.db import models

from django.contrib.auth.models import User

# Create your models here.


class Task(models.Model):

    title = models.CharField(max_length=100)

    description = models.TextField()

    STATUS_OPTIONS = (
        ('To-Do','To-Do'),
        ('In-Progress','In-Progress'),
        ('Completed','Completed'),
        ('Archived','Archived')
    )

    status = models.CharField(max_length=100,choices=STATUS_OPTIONS,default='To-Do')

    PRIORITY_OPTIONS = (
        ('Low','Low'),
        ('High','High'),
        ('Medium','Medium')
    )

    priority = models.CharField(max_length=100,choices=PRIORITY_OPTIONS,default='Low')

    date = models.DateField(auto_now_add=True)

    owner = models.ForeignKey(User,on_delete=models.CASCADE)
