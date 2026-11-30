from django import forms
from .models import Student,InternshipApplication,SavedOpportunity,StudentNotification

class StudentForm(forms.ModelForm):
    class Meta :
        model = Student
        fields = ['user','profile_picture','student_id','enrollment_date']
        wingets = {
            'user':forms.Select(
                attrs= {
                    'class':'form-control'
                }
            ),
            'profile_picture':forms.ImageField(
                attrs= {
                    'class':'StudentForm_title',
                    'placeholder':'insert your picture',
                    'title':'StudentForm_title'
                }
            ),
            'student_id':forms.IntegerField(
                attrs = {
                    'class':'StudentForm_title',
                    'placeholder':'id please',
                    'title':'StudentForm_title'
                }
            ),
            'enrollment_date':forms.DateTimeField(
                attrs = {
                    'class':'StudentForm_title',
                    'placeholder':'date please',
                    'title':'StudentForm_title'
                }
            ),
        }

class InternshipApplicationForm(forms.ModelForm):
    class Meta:
        model = InternshipApplication
        fields = ['student', 'program','status','applied_at']
        wingets = {
            'students':forms.Textarea(
                attrs= {
                    'class':'InternshipApplicationForm_title',
                    'placeholder':'date please',
                    'title':'InternshipApplicationForm_title'
                }
            ),
            'program':forms.Textarea(
                attrs= {
                    'class':'InternshipApplicationForm_title',
                    'placeholder':'date please',
                    'title':'InternshipApplicationForm_title'
                }
            ),
            'status':forms.Textarea(
                attrs= {
                    'class':'InternshipApplicationForm_title',
                    'placeholder':'date please',
                    'title':'InternshipApplicationForm_title'
                }
            ),
             'applied_at':forms.Textarea(
                attrs= {
                    'class':'InternshipApplicationForm_title',
                    'placeholder':'date please',
                    'title':'InternshipApplicationForm_title'
                }
            ),
        }

class SavedOpportunityForm(forms.ModelForm):
    class Meta: 
        model = SavedOpportunity
        fields = ['student','program','saved_at']
        wingets = {
            'students':forms.Textarea(
                attrs= {
                    'class':'InternshipApplicationForm_title',
                    'placeholder':'name please',
                    'title':'InternshipApplicationForm_title'
                }
            ),
            'program':forms.TextInput(
                attrs= {
                    'class':'InternshipApplicationForm_title',
                    'placeholder':'program please',
                    'title':'InternshipApplicationForm_title'
                }
            ),
            'saved_at':forms.IntegerField(
                attrs= {
                    'class':'InternshipApplicationForm_title',
                    'placeholder':'date please',
                    'title':'InternshipApplicationForm_title'
                }
            ),
        }

class StudentNotficationForm(forms.ModelForm):
    class Meta:
        model = StudentNotification
        fields = ['student', 'message', 'is_read', 'created_at']
        wingets = {
         'student':forms.Textarea(
                attrs= {
                    'class':'StudentNotificationForm_title',
                    'placeholder':'name please',
                    'title':'StudentNotificationForm_title'
                }
            ),   
            'message':forms.Textarea(
                attrs= {
                    'class':'StudentNotificationForm_title',
                    'placeholder':'message please',
                    'title':'StudentNotificationForm_title'
                }
            ),
            'is_read':forms.Textarea(
                attrs= {
                    'class':'form-control',
                }
            ),
            'created_at':forms.Textarea(
                attrs= {
                    'class':'form-control',
                }
            ),
        }