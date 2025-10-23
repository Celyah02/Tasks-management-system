from django import forms
from .models import Contributor, Task

class ContributorForm(forms.ModelForm):
    class Meta:
        model = Contributor
        fields = ['name', 'email']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Enter contributor name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Enter email address'}),
        }

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'contributor', 'start_date', 'due_date', 'is_completed']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Enter task title'}),
            'start_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'due_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }