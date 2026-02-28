from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class SignupForm(UserCreationForm):
    class meta:
        model = User
        fields = ("username", "email", "password1", "password2", "HighSchool", "department")

    username = forms.CharField(widget=forms.TextInput(attrs={
            'style': 'width: 30vw; margin-bottom: 10px;height: 60px;border-radius: 10px;font-size: large;background-color: aliceblue;border: none;padding-right: 5px;padding-left: 30px;outline: none;',
            'placeholder': 'Username'
        }))

    email = forms.CharField(widget=forms.EmailInput(attrs={
        'style': 'width: 30vw; margin-bottom: 10px;height: 50px;border-radius: 10px;font-size: large;background-color: aliceblue;border: none;padding-right: 5px;padding-left: 30px;outline: none;',
        'placeholder': 'Email'
    }))

    password1 = forms.CharField(widget=forms.PasswordInput(attrs={
        'style': 'width: 30vw; margin-bottom: 10px;height: 60px;border-radius: 10px;font-size: large;background-color: aliceblue;border: none;padding-right: 5px;padding-left: 30px;outline: none;',
        'placeholder': 'Password'
    }))

    password2 = forms.CharField(widget=forms.PasswordInput(attrs={
        'style': 'width: 30vw; margin-bottom: 10px;height: 60px;border-radius: 10px;font-size: large;background-color: aliceblue;border: none;padding-right: 5px;padding-left: 30px;outline: none;',
        'placeholder': 'Configure Password'
    }))

    department = forms.Select()
    HighSchool = forms.CharField()


