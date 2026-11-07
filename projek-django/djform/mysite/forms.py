from django import forms

ALAMAT_KOTA = (
    ('bekasi', 'Kota Bekasi'),
    ('jaktim', 'Jakarta Timur'),
    ('jaksel', 'Jakarta Selatan')
)

TAHUN = range(1990, 2028, 1)

class formFields(forms.Form):
    # tipe numerik
    integer_field = forms.IntegerField(required=False)
    decimal_field = forms.DecimalField(required=False)
    float_field = forms.FloatField(required=False)

    # tipe string
    char_field = forms.CharField(required=False)
    email_field = forms.EmailField(required=False)
    alamat_field = forms.ChoiceField(choices=ALAMAT_KOTA)

    # tipe date
    tglLahir_field = forms.DateField(widget= forms.SelectDateWidget(years=TAHUN))

