
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import Shuttle
from .serializers import ShuttleSerializer


class ShuttleStatusView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        shuttle = Shuttle.objects.all().first()

        if shuttle is None:
            return Response(
                {"error": "No shuttle found."},
                status=404
            )

        serializer = ShuttleSerializer(shuttle)
        return Response(serializer.data)