from django.contrib import admin
from .models import Department, EvacuationData, AppState

admin.site.register(Department)
admin.site.register(EvacuationData)
admin.site.register(AppState)