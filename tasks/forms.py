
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

    def clean_title(self):
        title = self.cleaned_data['title']

        if len(title.strip()) < 3:
            raise forms.ValidationError(
                "Task title must contain at least 3 characters."
            )

        return title

    def clean_description(self):
        description = self.cleaned_data['description']

        if len(description.strip()) < 10:
            raise forms.ValidationError(
                "Description must contain at least 10 characters."
            )

        return description

    def clean(self):
        cleaned_data = super().clean()

        title = cleaned_data.get('title')
        description = cleaned_data.get('description')

        if title and description and title.strip() == description.strip():
            raise forms.ValidationError(
                "Title and description should be different."
            )

        return cleaned_data
