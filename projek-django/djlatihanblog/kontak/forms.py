from django import forms

class KontakForm(forms.Form):
    # input nama
    nama = forms.CharField(
        label='Nama Lengkap',
        max_length=30,
        required=True,
        widget=forms.TextInput(
            attrs={
                'class': 'form-control',
                'id': 'nama-lengkap',
                'placeholder': 'Masukan Nama Anda',
                'name': 'nama'
            }
        )
    )

    # input email
    email = forms.EmailField(
        label='Email',
        max_length=25,
        required=True,
        widget=forms.TextInput(
            attrs={
                'class': 'form-control',
                'id': 'email',
                'placeholder': 'Masukan Email Anda',
                'name': 'email'
            }
        )
    )

    # input pesan
    pesan = forms.CharField(
        label='Pesan',
        max_length=25,
        required=True,
        widget=forms.TextInput(
            attrs={
                'class': 'form-control',
                'id': 'pesan',
                'placeholder': 'Masukan Pesan Anda',
                'name': 'pesan'
            }
        )
    )

