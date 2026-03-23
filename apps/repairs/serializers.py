from rest_framework import serializers
from .models import Customer, Device, RepairTicket, RepairImage, DeviceCategory


class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = "__all__"
        read_only_fields = ("created_on", "updated_on")

class DeviceCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = DeviceCategory
        fields = "__all__"
        
class DeviceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Device
        fields = "__all__"


class RepairImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = RepairImage
        fields = "__all__"
        read_only_fields = ("uploaded_on",)


class RepairTicketSerializer(serializers.ModelSerializer):
    device = DeviceSerializer(read_only=True)
    images = RepairImageSerializer(many=True, read_only=True)

    class Meta:
        model = RepairTicket
        fields = "__all__"
        read_only_fields = ("created_on", "updated_on")
