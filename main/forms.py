"""
  Forms for the User model.
"""

from django.utils.translation import gettext_lazy as _
from django.core.exceptions import ValidationError
from .models import User
from django import forms
from django.contrib.auth.hashers import make_password
from django.utils.text import slugify


class RegisterForm(forms.ModelForm):

    password2 = forms.CharField(widget=forms.PasswordInput(attrs={
                'class': 'main-bg__input pass2Hand',
                'placeholder': 'Confirm Password'
                }))

    class Meta:
        model = User
        fields = ['profile_image', 'username', 'first_name', 'last_name', 'email','password']

        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'main-bg__input userHand',
                'placeholder': 'Username'
                }),
            'email': forms.EmailInput(attrs={
                'class': 'main-bg__input emailHand',
                'placeholder': 'Email'
                }),
            'password': forms.PasswordInput(attrs={
                'class': 'main-bg__input pass1Hand',
                'placeholder': 'Password'
                }),
        }

        error_messages = {
            'username': {
                'invalid': 'Your username must contain only letters, numbers, and underscores.',
                'unique': 'This username is not availableeee.'

            },
            'slug': {
                'unique': 'Username too similar to another user. Please choose another',
            },
            'email': {
                'unique': 'Email not available'
            }

        }


    def clean_password2(self):
        password = self.cleaned_data.get('password')
        password2 = self.cleaned_data.get('password2')
        if password and password2 and password != password2:
            raise ValidationError("Passwords Don't Match")
        return password

    def save(self, commit=True):
        instance = super().save(commit=False)
        instance.password = make_password(self.cleaned_data['password'])
        if commit:
            instance.save()
        return instance

class UpdateForm(forms.ModelForm):
    """UpdateFrom for User model"""

    class Meta:
        """
          Meta class for RegisterForm
        """

        model = User
        fields = ('profile_image','username', 'first_name', 'last_name', 'slug')
        widgets = {

            'first_name': forms.TextInput(attrs={
                'class': 'section88__inputs'
                }),
            'last_name': forms.TextInput(attrs={
                'class': 'section88__inputs'}),
            'username': forms.TextInput(attrs={
                'class': 'main-bg__input userHand',
                }),
             'slug': forms.TextInput(attrs={
                'class': 'main-bg__input userHand hidden',
                }
            ),
            'profile_image': forms.ClearableFileInput(attrs={
                'class': 'section88__inputs--img', 'maxfilesize': 1097152}),  
        }

        error_messages = {
            'username': {
                'invalid': 'Your username must contain only letters, numbers, and underscores.',
            },
            'slug': {
                'unique': 'Username too similar to another user. Please choose another',
            }
        }
