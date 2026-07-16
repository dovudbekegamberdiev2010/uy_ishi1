from django import forms
from .models import CustomUser

class CustomUserForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput())
    password_confirm = forms.CharField(widget=forms.PasswordInput())

    class Meta:
        model = CustomUser
        fields = [
            'username', 'email', 'first_name', 'last_name', 'phone_number', 'birth_date', 'profile_image', 'bio' , 'password'
        ]
    
    def clean_password(self):
        data = self.cleaned_data.get("password")  
        if data and len(data) < 8:
            raise forms.ValidationError('Parol kamida 8 ta belgidan iborat bo\'lishi shart')
        return data
    
    def clean(self):
        cleaned_data = super().clean()
        data = self.cleaned_data.get("password")
        data2 = self.cleaned_data.get("password_confirm")
        if data and data2:
            if data != data2:
                raise forms.ValidationError('tasdiqlash paroli parol bilan birhil bulishi kerak')

        return cleaned_data


class CustomUserEditForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = [
            'email', 'first_name', 'last_name', 'phone_number', 'birth_date', 'profile_image', 'bio'
        ]


class CustomUserLoginForm(forms.Form):
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput())