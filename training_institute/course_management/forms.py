from django import forms
from .models import Subjects
from .models import Courses
from .models import Teachers,Batches,Students

class subjectform(forms.ModelForm):
    class Meta:
        model=Subjects
        # fields='__all__'
        exclude = ['is_archive']



class courseform(forms.ModelForm):
    class Meta:
        model=Courses
        exclude = ['is_archived']
        # widgets = {
        #     'subjects': forms.SelectMultiple(
        #         attrs={'class': 'form-select'}
        #     )
        # }

class teacherform(forms.ModelForm):
    class Meta:
        model=Teachers
        exclude = ['is_archived']


class batchform(forms.ModelForm):
    class Meta:
        model=Batches
        fields=["batch_name","course"]

class studentform(forms.ModelForm):
    class meta:
        model=Students
        exclude=['is_archived']

