from django import forms
from . models import Tujuan

class TujuanForm(forms.ModelForm):
    class Meta:
        model = Tujuan
        fields = ['namaPengemudi', 'namaPenumpang', 'tujuan', 'profil']
        labels = {
            'namaPengemudi': 'Nama Pengemudi',
            'namaPenumpang': 'Nama Penumpang',
            'tujuan': 'Tujuan',
            'profil': 'Profil',
        }
        widgets = {
            'namaPengemudi': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'id': 'nama-pengemudi',
                    'placeholder': 'Masukan Nama Pengemudi',
                    'name': 'pengemudi'
                }
            ),
            'namaPenumpang': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'id': 'nama-penumpang',
                    'placeholder': 'Masukan Nama Penumpang',
                    'name': 'penumpang'
                }
            ),
            'tujuan': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'id': 'tujuan',
                    'placeholder': 'Masukan Tujuannya',
                    'name': 'tujuan'
                }
            ),
            'profil': forms.FileInput(
                attrs={
                    'class': 'form-control',
                    'id': 'profil',
                    'name': 'profil'
                }
            )
        }

