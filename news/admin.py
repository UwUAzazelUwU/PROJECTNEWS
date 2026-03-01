from django.contrib import admin
from django.utils.html import format_html
from .models import News, Category, Advertisement

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at']

@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'created_at', 'updated_at', 'image_tag']
    list_filter = ['category', 'created_at']
    search_fields = ['title', 'content']
    readonly_fields = ['image_tag']

    def image_tag(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="75" height="75" style="object-fit:cover;border-radius:4px;" />', obj.image.url)
        return '(no image)'
    image_tag.short_description = 'Thumbnail'


@admin.register(Advertisement)
class AdvertisementAdmin(admin.ModelAdmin):
    list_display = ['__str__', 'created_at', 'image_preview']
    readonly_fields = ['image_preview']

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="100" />', obj.image.url)
        return '(no image)'
    image_preview.short_description = 'Image'
