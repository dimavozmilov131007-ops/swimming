from django.db import models


class Corpus(models.Model):
    id_corpus = models.AutoField(primary_key=True, verbose_name="ID корпуса")
    address = models.TextField(verbose_name="Адрес")
    pool_length = models.IntegerField(verbose_name="Длина бассейна")
    corpus_number = models.IntegerField(verbose_name="Номер корпуса")
    working_hours = models.TimeField(verbose_name="Время работы")

    class Meta:
        db_table = "corpus"
        verbose_name = "Корпус"
        verbose_name_plural = "Корпуса"

    def __str__(self):
        return f"Корпус №{self.corpus_number}"


class Swim(models.Model):
    id_swim = models.AutoField(primary_key=True, verbose_name="ID заплыва")
    corpus = models.ForeignKey(
        Corpus,
        on_delete=models.PROTECT,
        related_name="swims",
        db_column="id_corpus",
        verbose_name="Корпус",
    )
    start_time = models.DateTimeField(verbose_name="Время старта")
    distance = models.IntegerField(verbose_name="Дистанция")
    style = models.CharField(max_length=100, verbose_name="Стиль")
    is_closed = models.BooleanField(default=False)

    class Meta:
        db_table = "swim"
        verbose_name = "Заплыв"
        verbose_name_plural = "Заплывы"

    def __str__(self):
        return f"{self.distance} м — {self.style}"


class Results(models.Model):
    # Составной первичный ключ из двух внешних ключей
    pk = models.CompositePrimaryKey("sportsman", "swim")

    sportsman = models.ForeignKey(
        "sportsman.Sportsman",
        on_delete=models.CASCADE,
        related_name="results",
        db_column="id_sportsman",
        verbose_name="Спортсмен",
    )
    swim = models.ForeignKey(
        Swim,
        on_delete=models.CASCADE,
        related_name="results",
        db_column="id_swim",
        verbose_name="Заплыв",
    )
    ordinal_number = models.IntegerField(verbose_name="Порядковый номер")
    final_time = models.DurationField(verbose_name="Итоговое время")
    split = models.DurationField(verbose_name="Сплит")

    class Meta:
        db_table = "results"
        verbose_name = "Результат"
        verbose_name_plural = "Результаты"

    def __str__(self):
        return f"{self.sportsman} — {self.final_time}"
