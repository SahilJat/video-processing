from django.contrib import admin
from .models import Video

@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    # The columns that will show up in the main table
    list_display = ('title', 'uploader', 'status', 'created_at')
    
    # Adds a filter sidebar on the right
    list_filter = ('status', 'created_at')
    
    # Adds a search bar at the top
    search_fields = ('title', 'uploader__username', 'id')
    
    # Prevents us from accidentally editing timestamps or IDs manually
    readonly_fields = ('id', 'created_at', 'updated_at')

