from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class notes(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title=models.CharField(max_length=200)
    description=models.TextField()


    def __str__(self):
        return self.title
    

    class Meta:
        verbose_name='notes'
        verbose_name_plural = 'notes'


class homework(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    subject=models.CharField(max_length=40,null=True)
    title=models.CharField(max_length=100,null=True)
    description=models.TextField()
    due=models.DateTimeField()
    is_finished=models.BooleanField(default=False)

    def __str__(self):
        return self.title
        
class todo(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    title=models.CharField(max_length=100)
    is_finished=models.BooleanField(default=False)

    def __str__(self):
        return self.title