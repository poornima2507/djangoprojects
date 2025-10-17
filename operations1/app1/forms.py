from django import forms

#form structure
class AdditionForm(forms.Form):
    num1=forms.IntegerField()
    num2=forms.IntegerField()

class BmiForm(forms.Form):
    weight=forms.FloatField()
    height=forms.FloatField()

class SignupForm(forms.Form):
    gender_choice=(('male','Male'),('female','Female'))
    role_choices=(('admin','Admin'),('student','Student'))
    username=forms.CharField()
    password=forms.CharField(widget=forms.PasswordInput)
    email=forms.EmailField()
    place=forms.CharField()
    gender=forms.ChoiceField(choices=gender_choice,widget=forms.RadioSelect)
    role=forms.ChoiceField(choices=role_choices)

class CalorieForm(forms.Form):
    gender_choices=(('male','Male'),('female','Female'))
    activity_choices=(('1.2','Sedentary'),('1.375','Lightly active'),('1.55','Moderately Active'),('1.725','Very Active'),('1.9','Extra Active'))
    Gender=forms.ChoiceField(choices=gender_choices,widget=forms.RadioSelect)
    Weight=forms.FloatField()
    Height=forms.FloatField()
    Age=forms.IntegerField()
    ActivityLevel=forms.ChoiceField(choices=activity_choices)

