from django.db import models


class Department(models.Model):
    name = models.CharField(max_length=200, unique=True, verbose_name="Название отдела")

    def __str__(self):
        return self.name


class EvacuationData(models.Model):
    department = models.ForeignKey(Department, on_delete=models.CASCADE, verbose_name="Отдел")
    on_list = models.PositiveIntegerField(verbose_name="По списку")
    evacuated = models.PositiveIntegerField(verbose_name="Эвакуировано")
    unknown = models.PositiveIntegerField(verbose_name="Местоположение неизвестно")
    last_updated = models.DateTimeField(auto_now=True, verbose_name="Последнее обновление")

    class Meta:
        verbose_name = "Данные эвакуации"
        verbose_name_plural = "Данные эвакуации"

    def __str__(self):
        return f"{self.department.name} - {self.last_updated}"


class AppState(models.Model):
    """Хранит глобальные параметры приложения.

    Используется для хранения даты последнего ежедневного сброса статистики
    в локальной временной зоне (Азия/Иркутск).
    """
    last_reset_date = models.DateField(null=True, blank=True, verbose_name="Дата последнего сброса")

    class Meta:
        verbose_name = "Состояние приложения"
        verbose_name_plural = "Состояние приложения"

    def __str__(self):
        return f"Сброс: {self.last_reset_date or 'не выполнялся'}"