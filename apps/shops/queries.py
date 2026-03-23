from apps.shops.models import Shop

def get_shop_by_id(shop_id:str):
    return Shop.objects.filter(id=shop_id).first()