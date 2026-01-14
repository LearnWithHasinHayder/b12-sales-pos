from django.contrib import admin
from .models import MediaFile

# Register your models here.
@admin.register(MediaFile)
class MediaFileAdmin(admin.ModelAdmin):
    list_display = ('title', 'uploaded_at')
    search_fields = ('title',)
    readonly_fields = ('uploaded_at',)