from .models import User
from django import forms
from django.contrib.auth.hashers import make_password
from django.core.exceptions import ValidationError
from django.utils.text import slugify
from django.contrib.auth.forms import AuthenticationForm
from django.utils.translation import gettext_lazy as _

class RegisterForm(forms.ModelForm):
    
    password2 = forms.CharField(widget=forms.PasswordInput(attrs={
                'class': 'main-bg__input pass2Hand',
                'placeholder': 'Confirm Password'
                }))
    
    class Meta:
        model = User
        fields = ['profile_image', 'username', 'first_name', 'last_name', 'email','password', 'slug']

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
            'slug': forms.TextInput(attrs={
                'class': 'main-bg__input userHand hidden',
                }
            )
            
        }

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if username and User.objects.filter(username=username).exists():
            raise ValidationError(f'{username} is not available')
        return username
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if email and User.objects.filter(email=email).exists():
            raise ValidationError(f'{email} adress is already in use.')
        return email
    
    def clean_password2(self):
        password = self.cleaned_data.get('password')
        password2 = self.cleaned_data.get('password2')
        if password and password2 and password != password2:
            raise ValidationError("Passwords Don't Match")
        return password
    
    def clean_slug(self):
        username = self.cleaned_data.get('username')
        slug = slugify(username, allow_unicode=True)
        return slug
        
            
    def save(self, commit=True):
        instance = super().save(commit=False)
        instance.password = make_password(self.cleaned_data['password'])
        if commit:
            instance.save()
        return instance

class UpdateForm(forms.ModelForm):

    class Meta:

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
   
    def clean_slug(self):
        username = self.cleaned_data['username']
        # Check for slug existence when username changes
        if username != self.instance.username:
            potential_slug = slugify(username)
            count = 1
            while User.objects.filter(slug=potential_slug).exists():
                potential_slug = f'{slugify(username)}-{count}'
                count += 1
            return potential_slug
        return self.cleaned_data['slug']
   
  
