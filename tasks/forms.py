from django import forms
from .models import Project, Task


class AddProject(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['title', 'desc']


class AddTask(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'status', 'priority', 'deadline']
