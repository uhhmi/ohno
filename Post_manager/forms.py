from django import forms
from .models import Article, Categories
from django.core.exceptions import ValidationError

class ArticleCreationForm(forms.ModelForm):
    categories = forms.ModelMultipleChoiceField(
        queryset=Categories.objects.all(),
        widget=forms.SelectMultiple(attrs={'class': 'arc__articleInput arc--categories select2'}))

    class Meta:
        model = Article
        fields = ['article_image', 'categories', 'title', 'content']

        widgets = {
            'article_image': forms.FileInput(attrs={
                'class': 'arc__articleInput arc--img',
                'accept': 'image/*', 'maxfilesize': 1097152
                }),
            'title': forms.TextInput(attrs={
                'class': 'arc__articleInput arc--title body-1__titlePost',
                'placeholder': 'Titulo', 'maxlength': 150
                }),
            'content': forms.Textarea(attrs={
                'class': 'arc__articleInput arc--content ',
                'placeholder': 'Contenido', 'maxlength': 4000
                })
        }

    def save(self):
        article_image = self.cleaned_data['article_image']
        MAX_SIZE_IMAGE = 1 * 1024 * 1024
        if article_image.size > MAX_SIZE_IMAGE:
            raise ValidationError(F'Article image size is over the limit, {MAX_SIZE_IMAGE}')
        return article_image
