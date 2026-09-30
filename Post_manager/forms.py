from django import forms

from .models import Article, Categories


class ArticleCreationForm(forms.ModelForm):
    category = forms.ModelChoiceField(
        queryset=Categories.objects.all(),
        widget=forms.Select(attrs={
            'class': 'arc__articleInput arc--categories'
        })
    )

    class Meta:
        model = Article
        fields = ('article_image', 'category', 'title', 'content')

        widgets = {  # noqa: RUF012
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
