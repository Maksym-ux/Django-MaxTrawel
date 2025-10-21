
from django.contrib.auth.models import User
from django import forms
from django.contrib.auth.forms import UserCreationForm

class CalculatorForm(forms.Form):
    country_from = forms.CharField(label="Kraj wysyłki")
    country_to = forms.CharField(label="Kraj dostawy")
    weight = forms.FloatField(label="Waga (kg)")
    length = forms.FloatField(label="Długość (cm)")
    width = forms.FloatField(label="Szerokość (cm)")
    height = forms.FloatField(label="Wysokość (cm)")


class OrderForm(forms.Form):
    name = forms.CharField(label="Imię i nazwisko")
    email = forms.EmailField(label="Adres e-mail")
    phone = forms.CharField(label="Telefon")
    address_from = forms.CharField(label="Adres nadawcy")
    address_to = forms.CharField(label="Adres odbiorcy")
    weight = forms.FloatField(label="Waga (kg)")
    length = forms.FloatField(label="Długość (cm)")
    width = forms.FloatField(label="Szerokość (cm)")
    height = forms.FloatField(label="Wysokość (cm)")
    additional_service = forms.BooleanField(label="Usługi dodatkowe", required=False)


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, label="Adres e-mail")

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]