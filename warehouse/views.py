
from django.db import transaction
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from .models import WarehouseLocation, Pallet
from .serializers import (
    WarehouseLocationSerializer,
    LoadPalletSerializer
)
from accounts.permissions import (
    IsWarehouseViewer,
    IsTechnicianOrAdmin
)


class WarehouseLocationListView(APIView):
    permission_classes = [IsAuthenticated, IsWarehouseViewer]

    def get(self, request):
        locations = WarehouseLocation.objects.all().order_by(
            'location_code'
        )

        serializer = WarehouseLocationSerializer(
            locations,
            many=True
        )

        return Response(serializer.data)


class LoadPalletView(APIView):
    permission_classes = [IsAuthenticated, IsTechnicianOrAdmin]

    @transaction.atomic
    def post(self, request):
        serializer = LoadPalletSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        data = serializer.validated_data

        # Lock the selected location during this operation.
        location = WarehouseLocation.objects.select_for_update().get(
            location_code=data['destination']
        )

        if location.is_occupied:
            return Response(
                {"error": "This location is already occupied."},
                status=status.HTTP_400_BAD_REQUEST
            )

        if Pallet.objects.filter(
            pallet_number=data['pallet_number']
        ).exists():
            return Response(
                {"error": "Pallet number already exists."},
                status=status.HTTP_400_BAD_REQUEST
            )

        if Pallet.objects.filter(barcode=data['barcode']).exists():
            return Response(
                {"error": "Barcode already exists."},
                status=status.HTTP_400_BAD_REQUEST
            )

        pallet = Pallet.objects.create(
            pallet_number=data['pallet_number'],
            barcode=data['barcode'],
            product_name=data['product_name'],
            quantity=data['quantity'],
            location=location
        )

        location.is_occupied = True
        location.save(update_fields=['is_occupied'])

        return Response(
            {
                "message": "Pallet loaded successfully.",
                "pallet": {
                    "pallet_number": pallet.pallet_number,
                    "location": location.location_code
                }
            },
            status=status.HTTP_201_CREATED
        )


class UnloadPalletView(APIView):
    permission_classes = [IsAuthenticated, IsTechnicianOrAdmin]

    @transaction.atomic
    def post(self, request):
        location_code = request.data.get('location', '').upper()

        if location_code == 'A1':
            return Response(
                {"error": "A1 is not a storage location."},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            location = WarehouseLocation.objects.select_for_update().get(
                location_code=location_code
            )
        except WarehouseLocation.DoesNotExist:
            return Response(
                {"error": "Invalid warehouse location."},
                status=status.HTTP_404_NOT_FOUND
            )

        if not location.is_occupied:
            return Response(
                {"error": "This location is already empty."},
                status=status.HTTP_400_BAD_REQUEST
            )

        pallet = Pallet.objects.filter(location=location).first()

        if pallet is None:
            return Response(
                {"error": "No pallet found at this location."},
                status=status.HTTP_400_BAD_REQUEST
            )

        pallet_number = pallet.pallet_number

        # Unloading removes the pallet from warehouse stock.
        pallet.delete()

        location.is_occupied = False
        location.save(update_fields=['is_occupied'])

        return Response(
            {
                "message": "Pallet unloaded successfully.",
                "pallet_number": pallet_number,
                "location": location.location_code
            },
            status=status.HTTP_200_OK
        )