from django import forms
from .models import Post


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["title", "slug", "category", "content", "image", "status"]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control", "placeholder": "Sarlavha"}),
            "slug": forms.TextInput(attrs={"class": "form-control", "placeholder": "post-slug"}),
            "category": forms.Select(attrs={"class": "form-control"}),
            "content": forms.Textarea(
                attrs={"class": "form-control", "rows": 8, "placeholder": "Matn"}
            ),
            "status": forms.Select(attrs={"class": "form-control"}),
        }