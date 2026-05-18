"""
  Forms for the User model.
"""

from django.core.exceptions import ValidationError
from .models import User
from django import forms
from django.contrib.auth.hashers import make_password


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
                'invalid': 'El nombre de usuario solo puede contener letras, numeros y _.',
                'unique': 'Este nombre de usuario no está disponible.'

            },
            'slug': {
                'unique': 'Nombre de usuario no disponible.',
            },
            'email': {
                'unique': 'Este correo ya esta en uso.'
            }

        }

    def clean_password2(self):
        password = self.cleaned_data.get('password')
        password2 = self.cleaned_data.get('password2')
        if password and password2 and password != password2:
            raise ValidationError("Las contraseñas no coinciden.")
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
                'invalid': 'El nombre de usuario solo puede contener letras, numeros y _.',
            },
            'slug': {
                'unique': 'Este nombre de usuario no está disponible.',
            }
        }
