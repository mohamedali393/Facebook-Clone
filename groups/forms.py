from .models import Group, GroupPost, CommentGroup
from django import forms


class GroupForm(forms.ModelForm):
    class Meta:
        model = Group
        fields = '__all__'
        exclude = ['owner','members']

    def __init__(self,*args,**kwargs):
        super(GroupForm,self).__init__(*args,**kwargs)
        for name, field in self.fields.items():
            field.widget.attrs.update({'class': 'input'})




class GroupPostForm(forms.ModelForm):
    class Meta:
        model = GroupPost
        fields = ['content','image']
        widgets = {
            'content': forms.Textarea(
                attrs={
                    'rows': 3,
                    'placeholder': 'Say Something...'
                }
            )
        }

    def __init__(self,*args,**kwargs):
        super(GroupPostForm,self).__init__(*args,**kwargs)
        for name, field in self.fields.items():
            field.widget.attrs.update({'class': 'input'})



class CommentGroupForm(forms.ModelForm):
    class Meta:
        model = CommentGroup
        fields = ['content']
        widgets = {
            'content': forms.Textarea(
                attrs={
                    'rows': 3,
                    'placeholder': 'Say Something ...'
                }
            )
        }

    def __init__(self,*args,**kwargs):
        super(CommentGroupForm,self).__init__(*args,**kwargs)
        for name, field in self.fields.items():
            field.widget.attrs.update({'class': 'input'})