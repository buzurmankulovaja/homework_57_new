from django.contrib import admin
from .models import Task, Status, Type, TaskType

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('id', 'summary', 'description', 'created_at', 'updated_at')
    search_fields = ('summary', 'description')
    list_filter = ('types',)
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Status)
class StatusAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'task', 'created_at', 'updated_at')
    search_fields = ('name',)
    list_filter = ('task',)
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Type)
class TypeAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'created_at', 'updated_at')
    search_fields = ('name',)
    readonly_fields = ('created_at', 'updated_at')


@admin.register(TaskType)
class TaskTypeAdmin(admin.ModelAdmin):
    list_display = ('id', 'task', 'type', 'created_at', 'updated_at')
    list_filter = ('task', 'type')
    readonly_fields = ('created_at', 'updated_at')


