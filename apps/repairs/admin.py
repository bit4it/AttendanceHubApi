from django.contrib import admin
from .models import Customer, Device, RepairTicket, RepairImage, DeviceCategory


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ("name", "phone", "email", "shop", "created_on")
    search_fields = ("name", "phone", "email")
    list_filter = ("shop", "created_on")



@admin.register(DeviceCategory)
class DeviceCategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)
    

@admin.register(Device)
class DeviceAdmin(admin.ModelAdmin):
    list_display = ("device_type", "brand", "model", "customer")
    search_fields = ("brand", "model", "serial_number")
    list_filter = ("device_type",)


@admin.register(RepairTicket)
class RepairTicketAdmin(admin.ModelAdmin):
    list_display = ("id", "shop", "device", "status", "estimated_cost", "final_cost", "created_on")
    search_fields = ("id", "device__brand", "device__model")
    list_filter = ("status", "shop", "created_on")


@admin.register(RepairImage)
class RepairImageAdmin(admin.ModelAdmin):
    list_display = ("repair_ticket", "is_before_repair", "uploaded_on")
    list_filter = ("is_before_repair", "uploaded_on")
