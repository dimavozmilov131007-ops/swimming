from django.db import models


class Sportsman(models.Model):
    id_sportsman = models.AutoField(primary_key=True, verbose_name="ID спортсмена")
    team = models.ForeignKey(
        "trainer.Team",
        on_delete=models.PROTECT,
        related_name="sportsmen",
        db_column="id_team",
        verbose_name="Команда",
    )
    surname = models.CharField(max_length=100, verbose_name="Фамилия")
    first_name = models.CharField(max_length=100, verbose_name="Имя")
    patronymic = models.CharField(max_length=100, blank=True, verbose_name="Отчество")
    gender = models.CharField(max_length=20, verbose_name="Пол")
    birth_date = models.DateField(verbose_name="Дата рождения")
    rank = models.CharField(max_length=100, verbose_name="Разряд")

    class Meta:
        db_table = "sportsman"
        verbose_name = "Спортсмен"
        verbose_name_plural = "Спортсмены"

    def __str__(self):
        return f"{self.surname} {self.first_name}"
