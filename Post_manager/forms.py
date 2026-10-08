from django import forms
from django.core.exceptions import ValidationError

from .models import Article, Categories, Comment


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
                "id": "arc__articleImage--input",
                'class': 'arc__articleInput arc--img',
                'accept': 'image/*',
                'maxfilesize': 4194304
            }),
            'title': forms.TextInput(attrs={
                'class': 'arc__articleInput arc--title body-1__titlePost',
                'placeholder': 'Titulo',
                'maxlength': 150
            }),
            'content': forms.Textarea(attrs={
                'class': 'arc__articleInput arc--content',
                'placeholder': 'Contenido',
                'maxlength': 4000
            })
        }

    def __init__(self, *args, **kwargs):
        category_slug = kwargs.pop("category_slug", None)
        super().__init__(*args, **kwargs)

        if category_slug:
            self.fields["category"].initial = Categories.objects.get(
                slug=category_slug
            )

class CommentForm (forms.ModelForm):
    
    class Meta:
        model = Comment
        fields = ("content", "comment_image")

        widgets = {  # noqa: RUF012
            "content": forms.Textarea(
                attrs={
                    "id": "modal--content",
                    "name": "modal--content",
                    "placeholder": "Escribe un comentario",
                    'maxlength': 4000
                }
            ),
            "comment_image": forms.FileInput(
                attrs={
                    "id": "modal--image",
                    "name": "modal--image",
                    "type": "file",
                    "accept": "image/jpeg,image/png,image/webp",
                    'maxfilesize': 4194304
                }
            )
        }

    def clean_references(self):
        references = self.cleaned_data["references"]

        if any(ref.article_id != self.instance.article_id for ref in references):
            raise ValidationError(
                "A comment can only reference comments from the same article."
            )

        return references