from django.contrib import admin
from .models import Item, ClaimRequest

@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'item_type', 'category', 'location', 'status', 'date_reported')
    list_filter = ('item_type', 'status', 'category')
    search_fields = ('title', 'description', 'location')

@admin.register(ClaimRequest)
class ClaimRequestAdmin(admin.ModelAdmin):
    list_display = ('item', 'claimant_name', 'claimant_email', 'request_date', 'is_approved')
    list_filter = ('is_approved',)
    search_fields = ('claimant_name', 'claimant_email', 'item__title')
