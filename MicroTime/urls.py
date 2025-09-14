from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MicroEventViewSet, ShareLinkViewSet, day_view
from .views import day_view


router = DefaultRouter()
router.register("events", MicroEventViewSet, basename="events")
router.register("share", ShareLinkViewSet, basename="share")

urlpatterns = [
    path("api/", include(router.urls)),
    path("day/", day_view, name="day-view"),
]