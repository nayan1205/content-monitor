from rest_framework.viewsets import ModelViewSet
from rest_framework.views import APIView
from rest_framework.response import Response
from django.utils import timezone

from .models import Keyword, Flag
from .serializers import KeywordSerializer, FlagSerializer
from .services.scanner import run_scan


# ✅ Keyword CRUD
class KeywordViewSet(ModelViewSet):
    queryset = Keyword.objects.all()
    serializer_class = KeywordSerializer


# ✅ Flag list + basic CRUD
class FlagViewSet(ModelViewSet):
    queryset = Flag.objects.all()
    serializer_class = FlagSerializer


# ✅ Scan API (Triggers matching logic)
class ScanView(APIView):
    def post(self, request):
        mock_data = [
            {
                "title": "Learn Django Fast",
                "body": "Django is a powerful Python framework",
                "source": "Blog A",
                "last_updated": "2026-03-20T10:00:00Z"
            },
            {
                "title": "Python Automation Guide",
                "body": "Learn automation using Python",
                "source": "Tech Blog",
                "last_updated": "2026-03-21T09:00:00Z"
            },
            {
                "title": "Cooking Tips",
                "body": "Best recipes for beginners",
                "source": "Blog B",
                "last_updated": "2026-03-20T10:00:00Z"
            }
        ]

        run_scan(mock_data)
        return Response({
            "message": "Scan completed successfully"
        })


# ✅ Update flag status (Review workflow)
class UpdateFlagStatus(APIView):
    def patch(self, request, pk):
        try:
            flag = Flag.objects.get(pk=pk)
        except Flag.DoesNotExist:
            return Response({"error": "Flag not found"}, status=404)

        status_value = request.data.get('status')

        if status_value not in ['pending', 'relevant', 'irrelevant']:
            return Response({"error": "Invalid status"}, status=400)

        flag.status = status_value
        flag.last_reviewed_at = timezone.now()  # 🔥 critical for suppression
        flag.save()

        return Response({
            "message": "Flag updated successfully",
            "status": flag.status
        })