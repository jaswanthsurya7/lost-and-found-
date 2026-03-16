from django.forms import ModelForm
from .models import Item, ClaimRequest

class ReportItemForm(ModelForm):
    class Meta:
        model = Item
        fields = ['title', 'description', 'category', 'location', 'contact_name', 'contact_email', 'image_url']

    def __init__(self, *args, **kwargs):
        super(ReportItemForm, self).__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if field_name != 'image_url':
                 field.required = True
            field.widget.attrs['class'] = 'form-input'

class ClaimRequestForm(ModelForm):
    class Meta:
        model = ClaimRequest
        fields = ['claimant_name', 'claimant_email', 'message']

    def __init__(self, *args, **kwargs):
        super(ClaimRequestForm, self).__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'form-input'
