from django import forms
from django.forms import ModelForm

from .models import ProductReview






class ProductReviewForm(ModelForm):
    class Meta:
        model = ProductReview
        fields = ['title','review_text','rating','product_image']
        widgets = {
            'rating':forms.NumberInput(attrs={
                    'class': 'form-control',
                'min':1 , 'max': 5
            }),
             'title': forms.TextInput(attrs={
                'class': 'form-control'
            }),
            'review_text': forms.Textarea(attrs={
                'class': 'form-control'
            }),
            'product_image' :forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),
        }
    def clean_title(self):
        title = self.cleaned_data.get('title')
        if not title.strip():
            raise forms.ValidationError("Title cannot be empty.")
        return title

    def clean_review_text(self):
        review_text = self.cleaned_data.get('review_text')
        if not review_text.strip():
            raise forms.ValidationError("Review text cannot be empty.")
        return review_text