from django import forms
from .models import Task
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class TaskForm(forms.ModelForm):
    class Meta:
        fields = ['title','description','completed']
        model = Task
class EditForm(forms.ModelForm):
    class Meta:
        fields = ['title','description']
        model = Task 
class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ["username", "password"]              