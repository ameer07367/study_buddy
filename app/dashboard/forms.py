from django import forms
from . models import *
from django.forms import widgets
class NotesForm(forms.ModelForm):
    class Meta:
        model=notes
        fields=['title','description']
        widgets={
            'title':forms.TextInput(attrs={'class':'form-control','placeholder':'Enter your title'}),
            'description':forms.Textarea(attrs={'class':'form-control','placeholder':'Enter your description'}),
        }

class DateInput(forms.DateInput):
    input_type = 'date'

class homeworkform(forms.ModelForm):
    class Meta:
        model=homework
        # widgets = {'due':DateInput()}
        fields=['subject','title','description','due','is_finished']

        widgets={
            'subject':forms.TextInput(attrs={'class':'form-control','placeholder':'Enter your subject'}),
            'title':forms.TextInput(attrs={'class':'form-control','placeholder':'Enter your title'}),
            'description':forms.Textarea(attrs={'class':'form-control','placeholder':'Enter your description'}),
            'due':DateInput(),
        }


class dashboardform(forms.Form):
    text = forms.CharField(max_length=100,label="Enter Your Search:")

class todoform(forms.ModelForm):
    class Meta:
        model=todo
        fields=['title','is_finished']

class ConversionForm(forms.Form):
    choices = [('length', 'Length'), ('mass', 'Mass')]
    measurement = forms.ChoiceField(choices=choices, widget=forms.RadioSelect)

class conversionlengthform(forms.Form):
    choices = [('yard', 'Yard'), ('foot', 'Foot')]
    input = forms.CharField(required=False,label=False,widget=forms.TextInput(
        attrs={'type':'number','placeholder':'Enter The Number'}
    ))
    measure1 = forms.CharField(
        label='',widget=forms.Select(choices = choices)
    )
    measure2 = forms.CharField(
        label='',widget=forms.Select(choices = choices)
    )

class conversionmassform(forms.Form):
    choices = [('pound', 'Pound'), ('kilogram', 'Kilogram')]
    input = forms.CharField(required=False,label=False,widget=forms.TextInput(
        attrs={'type':'number','placeholder':'Enter The Number'}
    ))
    measure1 = forms.CharField(
        label='',widget=forms.Select(choices = choices)
    )
    measure2 = forms.CharField(
        label='',widget=forms.Select(choices = choices)
    )