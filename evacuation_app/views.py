from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_GET
from .models import Department, EvacuationData, AppState
from .forms import DepartmentForm, EvacuationDataForm, QuickEntryForm
from django.db.models import Subquery, OuterRef, Max
from django.utils import timezone
from datetime import datetime


def index(request):
    # Получаем последние записи для каждого отдела
    latest_ids = EvacuationData.objects.values('department').annotate(
        latest_id=Max('id')
    ).values_list('latest_id', flat=True)

    data = EvacuationData.objects.filter(id__in=latest_ids)
    departments = Department.objects.all()  # Добавлено получение всех отделов

    # Получаем отделы, которые не предоставили данные
    departments_with_data = set([d.department.id for d in data])
    missing_departments = Department.objects.exclude(id__in=departments_with_data)

    # Суммарные данные (с защитой от None)
    total_on_list = sum(d.on_list for d in data if d.on_list)
    total_evacuated = sum(d.evacuated for d in data if d.evacuated)
    total_unknown = sum(d.unknown for d in data if d.unknown)

    if request.method == 'POST':
        form = EvacuationDataForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = EvacuationDataForm()

    context = {
        'departments': departments,
        'data': data,
        'missing_departments': missing_departments,
        'total_on_list': total_on_list,
        'total_evacuated': total_evacuated,
        'total_unknown': total_unknown,
        'form': form,
    }
    return render(request, 'evacuation_app/index.html', context)


def department_list(request):
    if request.method == 'POST':
        if 'delete' in request.POST:
            department_id = request.POST.get('delete')
            Department.objects.filter(id=department_id).delete()
            return redirect('evacuation_app:department_list')
        else:
            form = DepartmentForm(request.POST)
            if form.is_valid():
                form.save()
                return redirect('evacuation_app:department_list')
    else:
        form = DepartmentForm()

    departments = Department.objects.all()
    return render(request, 'evacuation_app/department_list.html', {
        'departments': departments,
        'form': form
    })


def quick_entry(request, department_id=None):
    departments = Department.objects.all()

    if request.method == 'POST':
        form = EvacuationDataForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('evacuation_app:index')
    else:
        form = EvacuationDataForm()
        if department_id:
            form.fields['department'].initial = department_id

    context = {
        'departments': departments,
        'form': form,
        'selected_dept': department_id,
    }
    return render(request, 'evacuation_app/quick_entry.html', context)


def clear_data(request):
    if request.method == 'POST':
        EvacuationData.objects.all().delete()
        # Обновляем дату последнего сброса
        state, _ = AppState.objects.get_or_create(id=1)
        state.last_reset_date = timezone.localdate()
        state.save()
        return redirect('evacuation_app:index')  # Используйте полное имя
    return redirect('evacuation_app:index')


def management(request):
    """Страница управления: ссылки на отделы и сброс данных."""
    return render(request, 'evacuation_app/management.html')

@require_GET
def search_departments(request):
    search_term = request.GET.get('term', '')
    departments = Department.objects.filter(name__icontains=search_term)[:10]
    results = [{'id': dept.id, 'text': dept.name} for dept in departments]
    return JsonResponse({'results': results}, safe=False)