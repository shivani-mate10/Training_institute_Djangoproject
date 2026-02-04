from django.db import models
from django.db.models.functions import Lower
from django.db.models import UniqueConstraint

# Create your models here.
class Subjects(models.Model):
    
    subject_name=models.CharField(max_length=100 , unique=True)
    is_archive=models.BooleanField(default=False)

    class Meta:
        db_table = 'subjects'


    def __str__(self):
        return self.subject_name


class Courses(models.Model):
    course_name=models.CharField(max_length=100,unique=True)
    is_archived=models.BooleanField(default=False)
    subjects = models.ManyToManyField(Subjects, blank=True)
    
    class Meta:
        db_table='courses'
    
    def __str__(self):
        return self.course_name
    
class Teachers(models.Model):
    teacher_name=models.CharField(max_length=100)
    is_archived=models.BooleanField(default=False)
    subjects=models.ManyToManyField(Subjects,blank=True)

    class Meta:
        db_table='teachers'

    def __str__(self):
        return self.teacher_name