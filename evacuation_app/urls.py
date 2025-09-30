from django.urls import path
from . import views

app_name = 'evacuation_app'  # Пространство имён приложения

urlpatterns = [
    path('', views.index, name='index'),
    path('management/', views.management, name='management'),
    path('departments/', views.department_list, name='department_list'),
    path('input/', views.quick_entry, name='input'),
    path('quick-entry/<int:department_id>/', views.quick_entry, name='quick_entry'),
    path('clear-data/', views.clear_data, name='clear_data'),
    path('search-departments/', views.search_departments, name='search_departments'),
]