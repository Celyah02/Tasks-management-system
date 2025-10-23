from django.db import models
from django.utils import timezone
# Create your models here.
class Contributor(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField(unique=True)
    class Meta:
        db_table = 'contributors'

class Attendance(models.Model):
    contributor = models.ForeignKey(Contributor, on_delete=models.CASCADE)
    date = models.DateField(default=timezone.now)
    is_present = models.BooleanField(default=False)
    class Meta:
        db_table = 'attendances'
        
class Task(models.Model):
    contributor = models.ForeignKey(Contributor, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    start_date = models.DateTimeField(default=timezone.now)
    due_date = models.DateTimeField()
    is_completed = models.BooleanField(default=False)
    class Meta:
        db_table = 'tasks'# Create your models here.
