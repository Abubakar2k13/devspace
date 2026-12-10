from django.contrib import admin
from .models import Project


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'category',
        'status',
        'priority',
        'created_at',
    )

    list_filter = (
        'status',
        'priority',
        'category',
    )

    search_fields = (
        'name',
        'description',
    )