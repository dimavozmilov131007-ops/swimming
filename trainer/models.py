from django.db import models


class Trainer(models.Model):
    id_trainer = models.AutoField(primary_key=True, verbose_name="ID тренера")
    surname = models.CharField(max_length=100, verbose_name="Фамилия")
    first_name = models.CharField(max_length=100, verbose_name="Имя")
    patronymic = models.CharField(max_length=100, blank=True, verbose_name="Отчество")
    gender = models.CharField(max_length=20, verbose_name="Пол")
    birth_date = models.DateField(verbose_name="Дата рождения")
    experience = models.DecimalField(
        max_digits=2, decimal_places=1, verbose_name="Стаж"
    )

    class Meta:
        db_table = "trainer"
        verbose_name = "Тренер"
        verbose_name_plural = "Тренеры"

    def __str__(self):
        return f"{self.surname} {self.first_name}"


class Team(models.Model):
    id_team = models.AutoField(primary_key=True, verbose_name="ID команды")
    trainer = models.ForeignKey(
        Trainer,
        on_delete=models.PROTECT,
        related_name="teams",
        db_column="id_trainer",
        verbose_name="Тренер",
    )
    name = models.CharField(max_length=150, verbose_name="Название")
    region = models.CharField(max_length=100, verbose_name="Регион")
    number_of_people = models.IntegerField(verbose_name="Количество человек")

    class Meta:
        db_table = "team"
        verbose_name = "Команда"
        verbose_name_plural = "Команды"

    def __str__(self):
        return self.name
