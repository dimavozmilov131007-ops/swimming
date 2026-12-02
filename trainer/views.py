from django.shortcuts import render, redirect

from .models import Team
from building.models import Results
from .forms import TeamForm


def teams(request):
    """Список команд тренера."""

    # Пока показываем все команды.
    # Позже добавим фильтрацию по авторизованному тренеру.
    teams_list = Team.objects.prefetch_related("sportsmen").all()

    if request.method == "POST":
        form = TeamForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("trainer:teams")
    else:
        form = TeamForm()

    return render(
        request,
        "trainer/teams.html",
        {
            "teams": teams_list,
            "form": form,
        },
    )


def results(request):
    """Результаты спортсменов."""

    results_list = Results.objects.select_related(
        "sportsman",
        "sportsman__team",
        "swim",
    ).all()

    return render(
        request,
        "trainer/results.html",
        {
            "results": results_list,
        },
    )
