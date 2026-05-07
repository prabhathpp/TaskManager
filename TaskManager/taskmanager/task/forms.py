from django import forms
from task.models import Task
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class AddtaskForm(forms.ModelForm):

    class Meta:

        model = Task

        fields = ['title','description','status','priority']

        widgets = {
            'title':forms.TextInput(attrs={'class':'form-control'}),
            'description':forms.TextInput(attrs={'class':'form-control'}),
            'status':forms.Select(attrs={'class':'form-control form-select'}),
            'priority':forms.Select(attrs={'class':'form-control form-select'})
        }

class SignUpForm(UserCreationForm):


    password1 = forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control placeholder:Enter password'}))

    password2 = forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control placeholder:Confirm Password'}))

    class Meta:

        model = User

        fields = ['username','email','password1','password2']

        widgets = {

            'username':forms.TextInput(attrs={'class':'form-control'}),

            'email':forms.EmailInput(attrs={'class':'form-control'})
        }


class LoginForm(forms.Form):

    username = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control'}))

    password = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control'}))
