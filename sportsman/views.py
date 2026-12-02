from django.shortcuts import render, redirect

from .models import Sportsman
from building.models import Swim, Results
from .forms import SportsmanForm


def schedule(request):
    """Расписание всех заплывов."""

    heats = Swim.objects.select_related("corpus").order_by("start_time")

    return render(
        request,
        "sportsman/schedule.html",
        {
            "heats": heats,
        },
    )


def results(request):
    """Результаты соревнований."""

    results_list = Results.objects.select_related(
        "sportsman",
        "sportsman__team",
        "swim",
    ).all()

    return render(
        request,
        "sportsman/results.html",
        {
            "results": results_list,
        },
    )


def register(request):
    """Регистрация нового спортсмена."""

    if request.method == "POST":
        form = SportsmanForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("sportsman:register")
    else:
        form = SportsmanForm()

    return render(
        request,
        "sportsman/register.html",
        {
            "form": form,
        },
    )
