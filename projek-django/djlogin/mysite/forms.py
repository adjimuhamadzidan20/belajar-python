from django import forms
from django.contrib.auth.forms import UserCreationForm, PasswordChangeForm
from django.contrib.auth.models import User

# form change password
class ChangePasswordUsersForm(PasswordChangeForm):
    class Meta:
        model = User
        fields = ['old_password', 'new_password1', 'new_password2']
        labels = {
            'old_password': 'Old Password',
            'new_password1': 'New Password 1',
            'new_password2': 'New Password 2',
        }
        widgets = {
            'old_password': forms.PasswordInput(
                attrs={
                    'class': 'form-control',
                    'id': 'old_password',
                    'name': 'old_password'
                }
            ),
            'new_password1': forms.PasswordInput(
                attrs={
                    'class': 'form-control',
                    'id': 'new_password1',
                    'name': 'new_password1'
                }
            ),
            'new_password2': forms.PasswordInput(
                attrs={
                    'class': 'form-control',
                    'id': 'new_password2',
                    'name': 'new_password2'
                }
            ),
        }

# form register user
class RegisterUserForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'password1', 'password2']
        labels = {
            'username': 'Username',
            'email': 'Email',
            'first_name': 'First Name',
            'last_name': 'Last Name',
            'password1': 'Password',
            'password2': 'Password Confirm',
        }
        widgets = {
            'username': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'id': 'username',
                    'name': 'username'
                }
            ),
            'email': forms.EmailInput(
                attrs={
                    'class': 'form-control',
                    'id': 'email',
                    'name': 'email'
                }
            ),
            'first_name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'id': 'firstname',
                    'name': 'first_name'
                }
            ),
            'last_name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'id': 'lastname',
                    'name': 'last_name'
                }
            ),
            'password1': forms.PasswordInput(
                attrs={
                    'class': 'form-control',
                    'id': 'password',
                    'name': 'password1'
                }
            ),
            'password2': forms.PasswordInput(
                attrs={
                    'class': 'form-control',
                    'id': 'password_confirm',
                    'name': 'password2'
                }
            )
        }