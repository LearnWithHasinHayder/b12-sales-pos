from django import forms
from .models import MediaFile

class MediaFileForm(forms.ModelForm):
    class Meta:
        model = MediaFile
        fields = ['title','file']
        widgets = {
            # 'title': forms.Textarea(attrs={'class': 'form-control'}),
            'file': forms.FileInput(attrs={
                'class': 'form-control',
                # 'accept': 'application/pdf,image/*'   # UI hint
                'accept': 'image/*'   # UI hint
            }),
        }