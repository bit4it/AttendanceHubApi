from django.contrib import admin
from apps.shops.models import Shop, ShopStaff, SubscriptionPlan, ShopSubscription


@admin.register(Shop)
class ShopAdmin(admin.ModelAdmin):
    list_display = ("name", "owner", "phone", "city", "state", "created_on")
    search_fields = ("name", "phone", "email", "city", "state")
    list_filter = ("city", "state", "created_on")


@admin.register(ShopStaff)
class ShopStaffAdmin(admin.ModelAdmin):
    list_display = ("user", "shop", "role", "is_active", "joined_on")
    search_fields = ("user__username", "shop__name", "role")
    list_filter = ("role", "is_active")


@admin.register(SubscriptionPlan)
class SubscriptionPlanAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "duration_days")
    search_fields = ("name",)
    list_filter = ("price",)


@admin.register(ShopSubscription)
class ShopSubscriptionAdmin(admin.ModelAdmin):
    list_display = ("shop", "plan", "start_date", "end_date", "is_active")
    search_fields = ("shop__name", "plan__name")
    list_filter = ("is_active", "start_date", "end_date")
