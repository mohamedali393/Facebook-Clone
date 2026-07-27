from .models import MarketplaceItem, MarketplaceImage
from django import forms


class MarketplaceItemForm(forms.ModelForm):
    class Meta:
        model = MarketplaceItem
        fields = '__all__'
        exclude = ['seller']
        widgets = {
            'description': forms.Textarea(
                attrs={
                    'rows': 3
                }
            )
        }

    def __init__(self,*args,**kwargs):
        super(MarketplaceItemForm,self).__init__(*args,**kwargs)
        for name, field in self.fields.items():
            field.widget.attrs.update({'class': 'input'})