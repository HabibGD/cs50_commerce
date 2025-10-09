from django import forms
from .models import Post, Bid, Comment



class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'description', 'image', 'price', 'category']

        widgets = {
            
            'title' : forms.TextInput(attrs={'class': 'form-control w-100', 'placeholder':'title' }),
            'description' : forms.Textarea(attrs={'class': 'form-control w-100', 'placeholder':'description' }),
            'image' : forms.FileInput(attrs={'class': 'form-control w-100', 'placeholder':'image' }),
            'price' : forms.NumberInput(attrs={'class': 'form-control w-100', 'placeholder':'price' }),
            'category' : forms.Select(attrs={'class': 'form-control w-100', 'placeholder':'category' }) 
        }

class BidForm(forms.ModelForm):
    class Meta:
        model = Bid
        fields = ['bid']
        widgets = {'bid': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'bid'})}

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['content']
        widgets = {'content': forms.TextInput(attrs={'class': 'form-control'})}