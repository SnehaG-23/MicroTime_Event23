from django.shortcuts import render, redirect
from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils.timezone import now
from django.utils import timezone 
from .models import MicroEvent, ShareLink
from datetime import date
from .serializers import MicroEventSerializer, ShareLinkSerializer
# Create your views here.


class MicroEventViewSet(viewsets.ModelViewSet):
    serializer_class = MicroEventSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        date = self.request.query_params.get("date")
        qs = MicroEvent.objects.filter(user=self.request.user)
        if date:
            qs = qs.filter(start_time__date=date)
        return qs.order_by("start_time")

class ShareLinkViewSet(viewsets.ModelViewSet):
    serializer_class = ShareLinkSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return ShareLink.objects.filter(user=self.request.user)

    @action(detail=False, methods=["post"])
    def create_day_link(self, request):
        date = request.data.get("date")
        link = ShareLink.objects.create(user=request.user, date=date)
        return Response({"token": str(link.token)})
    

def day_view(request):
    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")
        mood = request.POST.get("mood")
        start_time = timezone.now()
        end_time = timezone.now()

        MicroEvent.objects.create(
            title=title,
            description=description,
            mood=mood,
            start_time=start_time,
            end_time=end_time,
            user_id=1   
        )
        return redirect("day-view")
    
    events = MicroEvent.objects.filter(start_time__date=date.today())

    total = events.count()
    for e in events:
        e.duration_percent = 100 / total if total else 0

    return render(request, "Day.html", {"events": events})