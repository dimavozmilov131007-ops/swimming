from django import forms
from .models import Trainer, Team


class TrainerForm(forms.ModelForm):
    class Meta:
        model = Trainer
        fields = [
            "surname",
            "first_name",
            "patronymic",
            "gender",
            "birth_date",
            "experience",
        ]

        widgets = {
            "surname": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Введите фамилию"}
            ),
            "first_name": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Введите имя"}
            ),
            "patronymic": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Введите отчество"}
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
            "experience": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Например, 5.5",
                    "step": "0.1",
                    "min": "0",
                }
            ),
        }


class TeamForm(forms.ModelForm):
    class Meta:
        model = Team
        fields = [
            "trainer",
            "name",
            "region",
            "number_of_people",
        ]

        widgets = {
            "trainer": forms.Select(attrs={"class": "form-control"}),
            "name": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Название команды"}
            ),
            "region": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Регион"}
            ),
            "number_of_people": forms.NumberInput(
                attrs={"class": "form-control", "min": "1"}
            ),
        }
