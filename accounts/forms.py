from django import forms
from .models import Account, Profile, Photo


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = '__all__'
        exclude = ['user']

    def __init__(self,*args,**kwargs):
        super(ProfileForm,self).__init__(*args,**kwargs)
        for name, field in self.fields.items():
            field.widget.attrs.update({'class': 'input'})




class PhotoForm(forms.ModelForm):
    class Meta:
        model = Photo
        fields = ['image']

    def __init__(self,*args,**kwargs):
        super(PhotoForm,self).__init__(*args,**kwargs)
        for name, field in self.fields.items():
            field.widget.attrs.update({'class': 'input'})