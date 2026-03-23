from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import serializers
from rest_framework_simplejwt.authentication import JWTAuthentication

from apps.repairs.models import Customer
from apps.repairs.serializers import CustomerSerializer
from apps.shops.models import Shop
from exceptions.restapi import CustomAPIException  # adjust if different
from apps.shops.queries import get_shop_by_id
from apps.repairs.services import create_customer


class AddCustomer(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    class InputSerializer(serializers.Serializer):
        shop_id = serializers.IntegerField()
        name = serializers.CharField(max_length=255)
        phone = serializers.CharField(max_length=15)
        email = serializers.EmailField(required=False, allow_blank=True)
        address = serializers.CharField(required=False, allow_blank=True)

    def post(self, request, *args, **kwargs):
        serializer = self.InputSerializer(data=request.data)
        try:
            serializer.is_valid(raise_exception=True)
        except Exception as e:
            raise CustomAPIException(detail=str(e), error_code="MissingFieldError")

        validated = serializer.validated_data

        # Ensure shop exists and belongs to the logged-in user
        shop = get_shop_by_id(validated['shop_id'])
        if not shop:
            raise CustomAPIException(detail="Shop not found...")
        
        # Create customer
        customer = create_customer(shop, **validated)

        return Response({"data": CustomerSerializer(customer, context={"request": request}).data})
