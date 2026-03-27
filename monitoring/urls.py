from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import KeywordViewSet, FlagViewSet, ScanView, UpdateFlagStatus

router = DefaultRouter()
router.register(r'keywords', KeywordViewSet)
router.register(r'flags', FlagViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('scan/', ScanView.as_view()),
    path('flags/<int:pk>/', UpdateFlagStatus.as_view()),
]