from django.contrib import admin

from .models import History


@admin.register(History)
class HistoryAdmin(admin.ModelAdmin):
    list_display = ('created_at', 'user', 'action', 'file_name', 'detail', 'lines')
    list_filter = ('kind', 'created_at')
    search_fields = ('file_name', 'detail', 'user__username')
    readonly_fields = ('user', 'kind', 'file_name', 'detail', 'lines', 'created_at')

    def has_add_permission(self, request):
        return False

    @admin.display(description='action')
    def action(self, entry):
        return 'Import' if entry.kind == History.IMPORT else 'Export'
