from __future__ import annotations

from django.utils import timezone
from django.utils.deprecation import MiddlewareMixin
from .models import AppState, EvacuationData


class DailyResetMiddleware(MiddlewareMixin):
    """Сбрасывает статистику ежедневно в 00:00 по Иркутску.

    Реализация через middleware: при первом запросе после смены даты в локальной
    зоне Asia/Irkutsk выполняется удаление записей EvacuationData и фиксация
    last_reset_date. Это избавляет от необходимости внешнего планировщика.
    """

    def process_request(self, request):
        # Текущая локальная дата согласно настройке TIME_ZONE
        current_local_date = timezone.localdate()

        # Получаем или создаем запись состояния (фиксированный id=1, чтобы была одна запись)
        state, _ = AppState.objects.get_or_create(id=1)

        if state.last_reset_date != current_local_date:
            # Новый день — очищаем статистику
            EvacuationData.objects.all().delete()
            state.last_reset_date = current_local_date
            state.save()

        # Продолжаем обычную обработку
        return None


