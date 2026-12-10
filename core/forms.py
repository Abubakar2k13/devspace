
from django import forms
from .models import Project


class ProjectForm(forms.ModelForm):

    class Meta:
        model = Project

        fields = [
            'name',
            'description',
            'category',
            'status',
            'priority',
            'deadline',
            'repository_url',
            'demo_url',
        ]

        widgets = {
            'deadline': forms.DateInput(
                attrs={'type': 'date'}
            ),
            'description': forms.Textarea(
                attrs={'rows': 4}
            ),
        }
