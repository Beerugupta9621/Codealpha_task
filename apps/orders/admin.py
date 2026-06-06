from django.contrib import admin
from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ['price', 'quantity', 'product']


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'status', 'paid', 'total_price', 'created_at']
    list_filter = ['status', 'paid']
    list_editable = ['status', 'paid']
    search_fields = ['user__username', 'email']
    inlines = [OrderItemInline]
