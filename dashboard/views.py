
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from warehouse.models import WarehouseLocation, Pallet
from .models import OccupancyHistory
from .serializers import OccupancyHistorySerializer
from accounts.permissions import IsAdminOrAuditor


class DashboardSummaryView(APIView):
    permission_classes = [IsAuthenticated, IsAdminOrAuditor]

    def get(self, request):
        total_locations = 24

        occupied_count = Pallet.objects.filter(
            location__isnull=False,
            location__location_code__gt='A1'
        ).count()

        free_count = total_locations - occupied_count

        return Response({
            "total_locations": total_locations,
            "occupied_locations": occupied_count,
            "free_locations": free_count,
            "occupancy_percentage": round(
                (occupied_count / total_locations) * 100, 2
            )
        })


class OccupancyHistoryView(APIView):
    permission_classes = [IsAuthenticated, IsAdminOrAuditor]

    def get(self, request):
        history = OccupancyHistory.objects.order_by('-date')[:7]
        history = reversed(list(history))

        serializer = OccupancyHistorySerializer(
            history,
            many=True
        )

        return Response(serializer.data)