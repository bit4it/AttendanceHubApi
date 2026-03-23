from apps.repairs.models import Customer
from apps.shops.models import Shop


def create_customer(shop: Shop, name:str, email:str, phone:str, address:str, **kwargs):
    customer = Customer.objects.create(
        shop=shop,
        name=name,
        email=email,
        phone=phone,
        address=address
    )
    return customer