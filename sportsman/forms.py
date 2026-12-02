from django import forms
from .models import Sportsman


class SportsmanForm(forms.ModelForm):
    class Meta:
        model = Sportsman
        fields = [
            "team",
            "surname",
            "first_name",
            "patronymic",
            "gender",
            "birth_date",
            "rank",
        ]

        widgets = {
            "team": forms.Select(attrs={"class": "form-control"}),
            "surname": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Фамилия"}
            ),
            "first_name": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Имя"}
            ),
            "patronymic": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Отчество"}
            ),
            "gender": forms.Select(
                choices=[
                    ("Мужской", "Мужской"),
                    ("Женский", "Женский"),
                ],
                attrs={"class": "form-control"},
            ),
            "birth_date": forms.DateInput(
                attrs={"class": "form-control", "type": "date"}
            ),
            "rank": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Спортивный разряд"}
            ),
        }
