from django.shortcuts import render, redirect

from .models import Corpus, Swim, Results
from sportsman.models import Sportsman

from .forms import CorpusForm, SwimForm, ResultsForm


def venues(request):
    """Страница корпусов и расписания."""

    corpora = Corpus.objects.all()
    corpus_form = CorpusForm()
    swim_form = SwimForm()

    return render(
        request,
        "building/venues.html",
        {
            "corpora": corpora,
            "corpus_form": corpus_form,
            "swim_form": swim_form,
        },
    )


def create_corpus(request):
    """Создание нового корпуса."""

    if request.method == "POST":
        form = CorpusForm(request.POST)

        if form.is_valid():
            form.save()

    return redirect("building:venues")


def create_swim(request):
    """Создание нового заплыва."""

    if request.method == "POST":
        form = SwimForm(request.POST)

        if form.is_valid():
            form.save()

    return redirect("building:venues")


def protocol(request):
    """Внесение результатов заплывов."""

    open_swims = Swim.objects.filter(is_closed=False).select_related("corpus")

    if request.method == "POST":
        form = ResultsForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("building:protocol")
    else:
        form = ResultsForm()

    return render(
        request,
        "building/protocol.html",
        {
            "form": form,
            "open_swims": open_swims,
        },
    )
