from django.contrib import admin
from .models import Item, Artist, Genre


@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_filter = ('price',)


admin.site.register(Artist)
admin.site.register(Genre)
