from django import forms
from .models import Studentprofile, companyprofile


class companyprofileForm(forms.ModelForm):
    class Meta :
        model = companyprofile
        fields = ['user','company_name','website']
        wingets = {
            'user':forms.Select(
                attrs= {
                    'class':'form-control'
                }
            ),
            'company_name':forms.Textarea(
                attrs= {
                    'class':'companyprofie_name',
                    'placeholder':'insert your companies name',
                    'title':'companyprofile_name',
                }
            ),
            'website':forms.Textarea(
                attrs= {
                    'class':'companyprofie_name',
                    'placeholder':'insert the name of your website',
                    'title':'companyprofile_name',
                }
            ),
        }

class studentprofileForm(forms.ModelForm):
    class Meta :
        model = Studentprofile
        fields = ['user','major','end_date']
        wingets = {
            'user':forms.Select(
                attrs= {
                    'class':'form-control'
                }
            ),
            'major':forms.Textarea(
                attrs= {
                    'class':'studentprofile_name',
                    'placeholder':'your level please',
                    'title':'Studentprofile_name',
                }
            ),
        }