from django.contrib import admin
from .models import Order, Item


class ItemInline(admin.TabularInline):
    model = Item
    extra = 0
    fields = ("movie", "price", "quantity")
    readonly_fields = ()
    show_change_link = True


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "total", "date")
    list_filter = ("date", "user")
    search_fields = ("id", "user__username")
    date_hierarchy = "date"
    inlines = [ItemInline]


@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ("id", "order", "movie", "price", "quantity")
    list_filter = ("movie",)
    search_fields = ("order__id", "movie__name")
