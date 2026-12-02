from django import forms
from .models import Corpus, Swim, Results


class CorpusForm(forms.ModelForm):
    class Meta:
        model = Corpus
        fields = [
            "address",
            "pool_length",
            "corpus_number",
            "working_hours",
        ]

        widgets = {
            "address": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Адрес корпуса"}
            ),
            "pool_length": forms.NumberInput(
                attrs={"class": "form-control", "min": "1"}
            ),
            "corpus_number": forms.NumberInput(
                attrs={"class": "form-control", "min": "1"}
            ),
            "working_hours": forms.TimeInput(
                attrs={"class": "form-control", "type": "time"}
            ),
        }


class SwimForm(forms.ModelForm):
    class Meta:
        model = Swim
        fields = [
            "corpus",
            "start_time",
            "distance",
            "style",
        ]

        widgets = {
            "corpus": forms.Select(attrs={"class": "form-control"}),
            "start_time": forms.DateTimeInput(
                attrs={"class": "form-control", "type": "datetime-local"}
            ),
            "distance": forms.NumberInput(attrs={"class": "form-control", "min": "1"}),
            "style": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Например, вольный стиль",
                }
            ),
        }


class ResultsForm(forms.Form):
    sportsman = forms.ModelChoiceField(
        queryset=None,
        label="Спортсмен",
        widget=forms.Select(attrs={"class": "form-control"}),
    )

    swim = forms.ModelChoiceField(
        queryset=None,
        label="Заплыв",
        widget=forms.Select(attrs={"class": "form-control"}),
    )

    ordinal_number = forms.IntegerField(
        label="Порядковый номер",
        min_value=1,
        widget=forms.NumberInput(attrs={"class": "form-control"}),
    )

    final_time = forms.DurationField(
        label="Итоговое время",
        widget=forms.TextInput(
            attrs={"class": "form-control", "placeholder": "00:01:25.500000"}
        ),
    )

    split = forms.DurationField(
        label="Сплит",
        widget=forms.TextInput(
            attrs={"class": "form-control", "placeholder": "00:00:42.500000"}
        ),
    )

    def __init__(self, *args, **kwargs):
        from sportsman.models import Sportsman

        super().__init__(*args, **kwargs)

        self.fields["sportsman"].queryset = Sportsman.objects.all()
        self.fields["swim"].queryset = Swim.objects.all()

    def save(self):
        if not self.is_valid():
            raise ValueError("Нельзя сохранить некорректную форму")

        return Results.objects.create(
            sportsman=self.cleaned_data["sportsman"],
            swim=self.cleaned_data["swim"],
            ordinal_number=self.cleaned_data["ordinal_number"],
            final_time=self.cleaned_data["final_time"],
            split=self.cleaned_data["split"],
        )
