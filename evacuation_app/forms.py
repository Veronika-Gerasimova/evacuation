from django import forms
from .models import Department, EvacuationData

class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ['name']
        labels = {
            'name': 'Название отдела'
        }

class EvacuationDataForm(forms.ModelForm):
    class Meta:
        model = EvacuationData
        fields = ['department', 'on_list', 'evacuated', 'unknown']
        labels = {
            'department': 'Отдел',
            'on_list': 'По списку',
            'evacuated': 'Эвакуировано',
            'unknown': 'Местоположение неизвестно'
        }
        widgets = {
            'department': forms.Select(attrs={'class': 'form-control'}),
            'on_list': forms.NumberInput(attrs={'class': 'form-control'}),
            'evacuated': forms.NumberInput(attrs={'class': 'form-control'}),
            'unknown': forms.NumberInput(attrs={'class': 'form-control'}),
        }

class QuickEntryForm(forms.ModelForm):
    class Meta:
        model = EvacuationData
        fields = ['on_list', 'evacuated', 'unknown']
        labels = {
            'on_list': 'По списку',
            'evacuated': 'Эвакуировано',
            'unknown': 'Местоположение неизвестно'
        }

