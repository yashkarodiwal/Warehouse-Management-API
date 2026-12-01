
from rest_framework import serializers
from .models import WarehouseLocation, Pallet


class PalletSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pallet
        fields = [
            'id',
            'pallet_number',
            'barcode',
            'product_name',
            'quantity',
            'created_at'
        ]


class WarehouseLocationSerializer(serializers.ModelSerializer):
    pallet = PalletSerializer(read_only=True)

    class Meta:
        model = WarehouseLocation
        fields = [
            'id',
            'location_code',
            'is_occupied',
            'pallet'
        ]


class LoadPalletSerializer(serializers.Serializer):
    pallet_number = serializers.CharField(max_length=50)
    barcode = serializers.CharField(max_length=100)
    product_name = serializers.CharField(max_length=255)
    quantity = serializers.IntegerField(min_value=1)
    destination = serializers.CharField(max_length=2)

    def validate_destination(self, value):
        value = value.upper()

        if value == 'A1':
            raise serializers.ValidationError(
                "A1 is a transfer point, not a storage location."
            )

        if not WarehouseLocation.objects.filter(
            location_code=value
        ).exists():
            raise serializers.ValidationError(
                "Invalid warehouse location."
            )

        return value