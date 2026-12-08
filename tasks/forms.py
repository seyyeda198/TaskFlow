
from django import forms


class TaskForm(forms.Form):

    title = forms.CharField(
        max_length=100,
        label="Task Title",
        widget=forms.TextInput(
            attrs={'placeholder': 'Enter task title'}
        )
    )

    description = forms.CharField(
        max_length=500,
        label="Description",
        widget=forms.Textarea(
            attrs={'placeholder': 'Enter task description'}
        )
    )

    priority = forms.ChoiceField(
        choices=[
            ('', 'Select Priority'),
            ('Low', 'Low'),
            ('Medium', 'Medium'),
            ('High', 'High')
        ],
        label="Priority"
    )
