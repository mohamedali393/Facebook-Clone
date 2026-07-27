from .models import Post, Comment
from django import forms


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = '__all__'
        exclude = ['user','image','likes']
        widgets = {
            'content': forms.Textarea(
                attrs={
                    'rows': 3,
                    'placeholder': 'What\'s on your mind ...'
                }
            )
        }

    def __init__(self,*args,**kwargs):
        super(PostForm,self).__init__(*args,**kwargs)
        for name, field in self.fields.items():
            field.widget.attrs.update({'class': 'input'})



class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['content']
        widgets = {
             'content': forms.Textarea(attrs={
                  'rows': 3,
                  'placeholder': 'Say Something...'
             })
        }

    def __init__(self,*args,**kwargs):
            super(CommentForm,self).__init__(*args,**kwargs)
            for name, field in self.fields.items():
                field.widget.attrs.update({'class': 'input'})



class SharePostForm(forms.Form):
     content = forms.CharField(widget=forms.Textarea(attrs={
          'rows': 3,
          'placeholder': 'Say Something...',
          'class': 'input'
     }))