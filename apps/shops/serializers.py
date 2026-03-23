from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Shop, ShopStaff, SubscriptionPlan, ShopSubscription

User = get_user_model()


class ShopSerializer(serializers.ModelSerializer):
    owner = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Shop
        fields = "__all__"
        read_only_fields = ("created_on", "updated_on")


class ShopStaffSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)
    shop = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = ShopStaff
        fields = "__all__"
        read_only_fields = ("joined_on",)


class SubscriptionPlanSerializer(serializers.ModelSerializer):
    class Meta:
        model = SubscriptionPlan
        fields = "__all__"


class ShopSubscriptionSerializer(serializers.ModelSerializer):
    shop = serializers.StringRelatedField(read_only=True)
    plan = SubscriptionPlanSerializer(read_only=True)

    class Meta:
        model = ShopSubscription
        fields = "__all__"
