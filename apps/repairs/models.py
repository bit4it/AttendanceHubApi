from django.db import models
from django.conf import settings
from apps.shops.models import Shop

class BaseModel(models.Model):
    created_on = models.DateTimeField(auto_now_add=True)
    updated_on = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class Customer(BaseModel):
    shop = models.ForeignKey(Shop, on_delete=models.CASCADE, related_name="customers")
    name = models.CharField(max_length=255)
    phone = models.CharField(max_length=15)
    email = models.EmailField(blank=True, null=True)
    address = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.phone})"

class DeviceCategory(BaseModel):
    name = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.name}"

class Device(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name="devices")
    device_type = models.ForeignKey(DeviceCategory, on_delete=models.CASCADE, related_name="devices")
    brand = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    serial_number = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"{self.device_type} - {self.brand} {self.model}"


class RepairTicket(BaseModel):
    STATUS_CHOICES = (
        ("received", "Received"),
        ("in_progress", "In Progress"),
        ("on_hold", "On Hold"),
        ("completed", "Completed"),
        ("ready_for_pickup", "Ready for Pickup"),
        ("delivered", "Delivered"),
    )

    shop = models.ForeignKey(Shop, on_delete=models.CASCADE, related_name="repair_tickets")
    device = models.ForeignKey(Device, on_delete=models.CASCADE, related_name="repair_tickets")
    issue_description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="received")
    estimated_cost = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    final_cost = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)

    def __str__(self):
        return f"Ticket #{self.id} - {self.device} - {self.status}"


class RepairImage(BaseModel):
    repair_ticket = models.ForeignKey(
        RepairTicket, on_delete=models.CASCADE, related_name="images"
    )
    image = models.ImageField(upload_to="repair_images/")
    is_before_repair = models.BooleanField(default=True)
    uploaded_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Image for Ticket #{self.repair_ticket.id}"
