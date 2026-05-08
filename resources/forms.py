from django import forms
from .models import Material, Category


class MaterialForm(forms.ModelForm):
    class Meta:
        model = Material
        fields = ['title', 'description', 'category', 'file']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control form-control-lg',
                'placeholder': 'Enter material title'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control form-control-lg',
                'rows': 5,
                'placeholder': 'Enter material description'
            }),
            'category': forms.Select(attrs={
                'class': 'form-control form-control-lg'
            }),
            'file': forms.FileInput(attrs={
                'class': 'form-control form-control-lg',
                'accept': 'image/*,.pdf'
            })
        }


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'icon']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control form-control-lg',
                'placeholder': 'Enter category name'
            }),
            'icon': forms.TextInput(attrs={
                'class': 'form-control form-control-lg',
                'placeholder': 'e.g., fa-book, fa-flask, fa-laptop'
            })
        }
        help_texts = {
            'icon': 'Use FontAwesome icon classes (e.g., fa-book, fa-flask, fa-laptop)'
        }
