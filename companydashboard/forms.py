from django import forms
from models import company,StudentActivityLog,UserCompanyMapping,InternshipProgram

class companyForm(forms.ModelForm):
    class Meta :
        model = company
        fields = ['name','registration_number','created_at']
        wingets = {
            'name':forms.TextInput(
                attrs= {
                    'class':'form-control'
                }
            ),
            'registration_number':forms.Select(
                attrs= {
                    'class':'company_title',
                    'placeholder':'your reg_no please',
                    'title':'company_title'
                }
            ),
            'created_at':forms.TimeField(
                attrs= {
                    'class':'form-control'
                }
            ),
        }

class StudentActivityLogForm(forms.ModelForm):
    class Meta :
        model = StudentActivityLog
        field = ['company','user','activity_type','timestamp']
        widgets = {
            'company':forms.TextInput(
                attrs={
                    'class':'StudentActivityLog_title',
                    'placeholder':'StudentActivityLog name',
                    'title':'StudentActivityLog_title',
                }
            ),
            'user':forms.Select(
                attrs={
                    'class':'StudentActivityLog_title',
                    'placeholder':'user name',
                    'title':'StudentActivityLog_title',
                }
            ),
            'activity_type':forms.Select(
                attrs={
                    'class':'StudentActivityLog_title',
                    'placeholder':'pick activity',
                    'title':'StudentActivityLog_title',
                }
            ),
            'timestamp':forms.TextInput(
                attrs={
                    'class':'StudentActivityLog_title',
                    'placeholder':'StudentActivityLog name',
                    'title':'StudentActivityLog_title',
                }
            ),
        }

class UserCompanyMapping(forms.ModelForm):
    class Meta :
        model = UserCompanyMapping
        field = ['company','user']
        widgets = {
            'company':forms.TextInput(
                attrs={
                    'class':'UserCompanyMapping_title',
                    'placeholder':'UserCompanyMapping name',
                    'title':'UserCompanyMapping_title',
                }
            ),
            'user':forms.Select(
                attrs={
                    'class':'UserCompanyMapping_title',
                    'placeholder':'user name',
                    'title':'UserCompanyMapping_title',
                }
            ),
        }


class InternshipProgramForm(forms.ModelForm):
    class Meta :
        model = InternshipProgram
        field = ['company','title','state','requirement','available_slots','city','is_open','created_at']
        widgets = {
            'company':forms.TextInput(
                attrs={
                    'class':'InternshipProgram_title',
                    'placeholder':'InternshipProgram name',
                    'title':'InternshipProgram_title',
                }
            ),
            'title':forms.Textarea(
                attrs={
                    'class':'InternshipProgram_title',
                    'placeholder':'InternshipProgram name',
                    'title':'InternshipProgram_title',
                }
            ),
            'state':forms.TextInput(
                 attrs={
                    'class':'InternshipProgram_title',
                    'placeholder':'InternshipProgram name',
                    'title':'InternshipProgram_title',
                }
            ),
            'requirement':forms.Textarea(
                attrs={
                    'class':'InternshipProgram_title',
                    'placeholder':'InternshipProgram name',
                    'title':'InternshipProgram_title',
                }
            ),
             'available_slots':forms.TextInput(
                    attrs={
                        'class':'InternshipProgram_title',
                        'placeholder':'InternshipProgram name',
                        'title':'InternshipProgram_title',
                    }
                ),
                'city':forms.TextInput(
                    attrs={
                        'class':'InternshipProgram_title',
                        'placeholder':'InternshipProgram name',
                        'title':'InternshipProgram_title',
                    }
                ),
                'is_open':forms.Select(
                    attrs={
                        'class':'InternshipProgram_title',
                        'placeholder':'InternshipProgram name',
                        'title':'InternshipProgram_title',
                    }
                ),
                'created_at':forms.TimeField(
                    attrs={
                        'class':'InternshipProgram_title',
                        'placeholder':'InternshipProgram name',
                        'title':'InternshipProgram_title',
                    }
                ),
        }