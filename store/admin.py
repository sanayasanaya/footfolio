from django.contrib import admin
from .models import *

# Register each model to make it visible in the admin panel
admin.site.register(Category)
# admin.site.register(Product)
admin.site.register(Cart)
admin.site.register(Order)
admin.site.register(OrderItem)


# Customized Product admin for better UX
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'stock', 'category')
    search_fields = ('name', 'description')
    list_filter = ('category',)